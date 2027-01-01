"""Generate isolated Gazebo worlds and read the physics system's samples."""

import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import xml.etree.ElementTree as ET
from tempfile import TemporaryDirectory
from uuid import uuid4

MATCHED_DRIVES = ("native-spring", "explicit-pd")


class UnstableDrive(RuntimeError):
    """A coarse matched run emitted non-finite physics samples."""


ROOT = Path(__file__).resolve().parents[3]


def readback_m(residual):
    return "< 1e-6 m (readback floor)" if residual < 1e-6 else residual


def profile(offset, **parameters):
    return {"offset": offset, **parameters}


def link(name, mass, *, inertia=0.1, pose="0 0 0 0 0 0", geometry="", gravity=True, mu=0.5, bits=65535):
    ixx, iyy, izz = inertia if isinstance(inertia, tuple) else (inertia,) * 3
    shape = ""
    if geometry:
        shape = f"""
        <collision name="surface"><geometry>{geometry}</geometry><surface>
          <friction><ode><mu>{mu}</mu><mu2>{mu}</mu2></ode></friction>
          <bounce><restitution_coefficient>0</restitution_coefficient></bounce>
          <contact><collide_bitmask>{bits}</collide_bitmask></contact>
        </surface></collision>
        <visual name="appearance"><geometry>{geometry}</geometry></visual>"""
    return f"""<link name="{name}"><pose>{pose}</pose><gravity>{str(gravity).lower()}</gravity>
      <inertial><mass>{mass}</mass><inertia><ixx>{ixx}</ixx><iyy>{iyy}</iyy>
      <izz>{izz}</izz></inertia></inertial>{shape}</link>"""


def box(size):
    return f"<box><size>{size}</size></box>"


def joint(name, parent, child, axis="0 0 1", kind="prismatic", lower=-1e6, upper=1e6,
          effort=1e9, velocity=1e9):
    return f"""<joint name="{name}" type="{kind}"><parent>{parent}</parent><child>{child}</child>
      <axis><xyz>{axis}</xyz><limit><lower>{lower}</lower><upper>{upper}</upper>
      <effort>{effort}</effort><velocity>{velocity}</velocity></limit></axis></joint>"""


class World:
    def __init__(self, dt, duration, *, matched_drive=None, sdf_version="1.10"):
        self.dt = dt
        self.sdf_version = sdf_version
        self.matched_drive = matched_drive
        self.steps = round(duration / dt)
        self.models = []
        self.joints = []
        self.bodies = []
        self.systems = []
        self.real_time_factor = 0
        self.camera_topic = None
        self.camera_output = None
        self.inventory_path = None
        self.sim_options = ()
        self.partition = None
        self.direct_server = False
        self.record_clock = False

    def model(self, name, content, pose="0 0 0 0 0 0", static=False):
        self.models.append(f'<model name="{name}"><static>{str(static).lower()}</static>'
                           f"<pose>{pose}</pose>{content}</model>")

    def drive_scene(self):
        if self.matched_drive is None:
            return self.models, self.joints
        commands = [dict(command) for command in self.joints]
        if self.matched_drive == "explicit-pd":
            for command in commands:
                command["implicit_mass"] = 0
            return self.models, commands
        models = [ET.fromstring(model) for model in self.models]
        axes = {(model.attrib["name"], joint.attrib["name"]): joint.find("axis")
                for model in models for joint in model.findall("joint")}
        for command in commands:
            if command["mode"] != "force":
                continue
            reference = command["target"]["offset"]
            axis = axes[command["model"], command["joint"]]
            dynamics = axis.find("dynamics")
            if dynamics is None:
                dynamics = ET.SubElement(axis, "dynamics")
            for key, value in (("spring_reference", reference), ("spring_stiffness", command["k"]),
                               ("damping", command["d"])):
                field = dynamics.find(key)
                if field is None:
                    field = ET.SubElement(dynamics, key)
                field.text = str(value)
            command.update(mode="spring_target", spring_reference=reference, implicit_mass=0)
        return [ET.tostring(model, encoding="unicode") for model in models], commands

    def write(self, directory):
        spec = directory / "spec.json"
        models, joints = self.drive_scene()
        settings = {"joints": joints, "bodies": self.bodies,
                    "out": str(directory / "samples"), "dt": self.dt}
        if self.record_clock:
            settings["record_clock"] = True
        if self.camera_topic:
            settings["camera_topic"] = self.camera_topic
        if self.camera_output:
            settings["camera_output"] = str(self.camera_output)
        if self.inventory_path:
            settings["inventory"] = str(self.inventory_path)
        spec.write_text(json.dumps(settings))
        world = directory / "world.sdf"
        world.write_text(f"""<sdf version="{self.sdf_version}"><world name="physics_test">
          <gravity>0 0 -9.81</gravity>
          <physics name="time_step" type="ignored"><max_step_size>{self.dt}</max_step_size>
            <real_time_factor>{self.real_time_factor}</real_time_factor></physics>
          <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
          <plugin filename="gz-sim-contact-system" name="gz::sim::systems::Contact"/>
          <plugin filename="libphysics_probe.so" name="physics_test::Probe"><spec>{spec}</spec></plugin>
          {''.join(self.systems)}{''.join(models)}</world></sdf>""")
        return world

    def run(self, *, headless_rendering=False, timeout=300, env=None, check_stdout=None, validate_capture=None):
        with TemporaryDirectory(prefix="gz-physics-") as name:
            directory = Path(name)
            world = self.write(directory)
            env = dict(os.environ if env is None else env)
            env.update(GZ_PARTITION=self.partition or f"physics-r1-{uuid4().hex}",
                       GZ_SIM_SYSTEM_PLUGIN_PATH=env.get("PHYSICS_PROBE_BUILD", str(ROOT / "build")))
            command = ["gz", "sim", "-s", "-r", "--iterations", str(self.steps), *self.sim_options]
            if self.direct_server:
                server = Path(env["GZ_SIM_SYSTEM_PLUGIN_PATH"]) / "physics_server"
                command = [str(server), str(self.steps)]
            if headless_rendering:
                command.append("--headless-rendering")
            if self.matched_drive == "explicit-pd":
                process = subprocess.run([*command, str(world)], env=env, check=False, timeout=timeout,
                                         stderr=subprocess.PIPE, text=True)
                if process.returncode and "ODE INTERNAL ERROR" in process.stderr and "aabbBound" in process.stderr:
                    raise UnstableDrive("DART/ODE collision AABB overflow (aabbBound assertion)")
                if process.stderr:
                    print(process.stderr, end="", file=sys.stderr)
                process.check_returncode()
            elif check_stdout or (headless_rendering and validate_capture):
                process = subprocess.run([*command, str(world)], env=env, check=False, timeout=timeout,
                                         stdout=subprocess.PIPE if check_stdout else None, text=True)
                if not (headless_rendering and validate_capture and process.returncode == -signal.SIGSEGV):
                    process.check_returncode()
                if check_stdout:
                    check_stdout(process.stdout)
            else:
                subprocess.run([*command, str(world)], env=env, check=True, timeout=timeout)
            with (directory / "samples").open() as samples:
                rows = []
                for line in samples:
                    try:
                        rows.append(json.loads(line))
                    except json.JSONDecodeError as error:
                        if self.matched_drive and any(token in line.lower() for token in ("nan", "inf")):
                            raise UnstableDrive(f"Non-finite solver sample at step {len(rows)+1}/{self.steps}") from error
                        raise
            if len(rows) != self.steps:
                raise RuntimeError(f"expected {self.steps} probe samples, received {len(rows)}")
            if headless_rendering and validate_capture:
                validate_capture(rows)
                if process.returncode:
                    print("Gazebo SIGSEGV after complete camera capture and probe trace", file=sys.stderr)
            return rows
