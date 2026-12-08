"""Generate isolated Gazebo worlds and read the physics system's samples."""

import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[3]


def profile(offset, **parameters):
    return {"offset": offset, **parameters}


def link(name, mass, *, inertia=0.1, pose="0 0 0 0 0 0", geometry="", gravity=True, mu=0.5, bits=65535, damping=0):
    shape = ""
    if geometry:
        shape = f"""
        <collision name="surface"><geometry>{geometry}</geometry><surface>
          <friction><ode><mu>{mu}</mu><mu2>{mu}</mu2></ode></friction>
          <bounce><restitution_coefficient>0</restitution_coefficient></bounce>
          <contact><collide_bitmask>{bits}</collide_bitmask></contact>
        </surface></collision>
        <visual name="appearance"><geometry>{geometry}</geometry></visual>"""
    decay = f"<velocity_decay><linear>{damping}</linear></velocity_decay>" if damping else ""
    return f"""<link name="{name}"><pose>{pose}</pose><gravity>{str(gravity).lower()}</gravity>
      <inertial><mass>{mass}</mass><inertia><ixx>{inertia}</ixx><iyy>{inertia}</iyy>
      <izz>{inertia}</izz></inertia></inertial>{decay}{shape}</link>"""


def box(size):
    return f"<box><size>{size}</size></box>"


def joint(name, parent, child, axis="0 0 1", kind="prismatic", lower=-1e6, upper=1e6,
          effort=1e9, velocity=1e9):
    return f"""<joint name="{name}" type="{kind}"><parent>{parent}</parent><child>{child}</child>
      <axis><xyz>{axis}</xyz><limit><lower>{lower}</lower><upper>{upper}</upper>
      <effort>{effort}</effort><velocity>{velocity}</velocity></limit></axis></joint>"""


class World:
    def __init__(self, dt, duration):
        self.dt = dt
        self.steps = round(duration / dt)
        self.models = []
        self.joints = []
        self.bodies = []
        self.systems = []
        self.real_time_factor = 0
        self.camera_topic = None
        self.inventory_path = None

    def model(self, name, content, pose="0 0 0 0 0 0", static=False):
        self.models.append(f'<model name="{name}"><static>{str(static).lower()}</static>'
                           f"<pose>{pose}</pose>{content}</model>")

    def write(self, directory):
        spec = directory / "spec.json"
        settings = {"joints": self.joints, "bodies": self.bodies,
                    "out": str(directory / "samples"), "dt": self.dt}
        if self.camera_topic:
            settings["camera_topic"] = self.camera_topic
        if self.inventory_path:
            settings["inventory"] = str(self.inventory_path)
        spec.write_text(json.dumps(settings))
        world = directory / "world.sdf"
        world.write_text(f"""<sdf version="1.10"><world name="physics_test">
          <gravity>0 0 -9.81</gravity>
          <physics name="time_step" type="ignored"><max_step_size>{self.dt}</max_step_size>
            <real_time_factor>{self.real_time_factor}</real_time_factor></physics>
          <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
          <plugin filename="gz-sim-contact-system" name="gz::sim::systems::Contact"/>
          <plugin filename="libphysics_probe.so" name="physics_test::Probe"><spec>{spec}</spec></plugin>
          {''.join(self.systems)}{''.join(self.models)}</world></sdf>""")
        return world

    def run(self, *, headless_rendering=False):
        with TemporaryDirectory(prefix="gz-physics-") as name:
            directory = Path(name)
            world = self.write(directory)
            env = dict(os.environ, GZ_PARTITION=f"physics-r1-{uuid4().hex}",
                       GZ_SIM_SYSTEM_PLUGIN_PATH=os.environ.get("PHYSICS_PROBE_BUILD", str(ROOT / "build")))
            command = ["gz", "sim", "-s", "-r", "--iterations", str(self.steps)]
            if headless_rendering:
                command.append("--headless-rendering")
            subprocess.run([*command, str(world)], env=env, check=True, timeout=300)
            with (directory / "samples").open() as samples:
                rows = [json.loads(line) for line in samples]
            if len(rows) != self.steps:
                raise RuntimeError(f"expected {self.steps} probe samples, received {len(rows)}")
            return rows
