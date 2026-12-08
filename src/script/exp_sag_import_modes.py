import argparse
from contextlib import contextmanager, nullcontext
import os
from pathlib import Path
import socket
import subprocess
from tempfile import TemporaryDirectory
import time
from uuid import uuid4
from xml.etree import ElementTree as ET

from common.drive import critical, fixture
from common.probe import World, profile
from common.schema import gazebo_result, write

ITEM = "sag-import-modes"
DT = 1 / 60
STEPS = 400
TARGET = .3
MASS = 10
STIFFNESS = 100000
ISAAC_DROOP_MM = .7911503314971813
URDF = f"""<robot name="lift">
  <link name="base">
    <inertial><mass value="1"/><inertia ixx=".01" ixy="0" ixz="0" iyy=".01" iyz="0" izz=".01"/></inertial>
  </link>
  <link name="arm">
    <inertial><mass value="{MASS}"/><inertia ixx=".1" ixy="0" ixz="0" iyy=".1" iyz="0" izz=".1"/></inertial>
  </link>
  <joint name="drive" type="prismatic">
    <origin xyz="0 0 .2" rpy="0 0 0"/>
    <parent link="base"/><child link="arm"/><axis xyz="0 0 1"/>
    <limit lower="-1" upper="1" effort="100000" velocity="10"/>
  </joint>
</robot>"""


def cases():
    return ((scene, live) for live in (False, True) for scene in ("sdf", "urdf"))


def convert_urdf(source):
    with TemporaryDirectory(prefix="gz-sag-urdf-") as name:
        urdf = Path(name) / "lift.urdf"
        urdf.write_text(source)
        converted = subprocess.run(["gz", "sdf", "-p", str(urdf)], check=True,
                                   capture_output=True, text=True)
    return ET.fromstring(converted.stdout).find("model")


def build_world(scene, live, import_urdf=convert_urdf):
    world = World(DT, STEPS * DT, matched_drive="native-spring")
    fixture(world, "lift", STIFFNESS, critical(STIFFNESS, MASS), profile(TARGET), mass=MASS,
            effort=100000, velocity=10)
    model = ET.fromstring(world.models[0])
    if scene == "urdf":
        source = import_urdf(URDF)
        source.append(model.find('joint[@name="mount"]'))
        model = source
    for name in ("base", "arm"):
        body = model.find(f'link[@name="{name}"]')
        body.append(ET.fromstring("""<visual name="box"><geometry><box><size>.1 .1 .1</size></box>
            </geometry><material><diffuse>.12 .58 .84 1</diffuse></material></visual>"""))
    world.models[0] = ET.tostring(model, encoding="unicode")
    if live:
        world.partition = f"sag-import-{uuid4().hex}"
        world.real_time_factor = 1
        world.systems.append('<plugin filename="gz-sim-scene-broadcaster-system" '
                             'name="gz::sim::systems::SceneBroadcaster"/>')
    return world


def summarize(rows):
    if len(rows) != STEPS:
        raise ValueError(f"expected {STEPS} samples, received {len(rows)}")
    positions = [joints[0][0] for _, joints, _ in rows]
    tail = positions[-60:]
    return dict(settled_position_m=tail[-1], droop_mm=1000 * (TARGET - tail[-1]),
                drift_mm=1000 * (max(tail) - min(tail)), predicted_mm=1000 * MASS * 9.81 / STIFFNESS,
                isaac_droop_mm=ISAAC_DROOP_MM, position_m=positions)


@contextmanager
def stream(world):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    with TemporaryDirectory(prefix="gz-sag-launch-") as name:
        launch = Path(name) / "stream.gzlaunch"
        launch.write_text(f"""<gz version="1.0"><plugin name="gz::launch::WebsocketServer"
            filename="gz-launch-websocket-server"><port>{port}</port></plugin></gz>""")
        with subprocess.Popen(["gz", "launch", str(launch)],
                              env=dict(os.environ, GZ_PARTITION=world.partition)) as process:
            try:
                deadline = time.monotonic() + 10
                while True:
                    try:
                        with socket.create_connection(("127.0.0.1", port), timeout=.2):
                            break
                    except OSError as error:
                        if process.poll() is not None or time.monotonic() >= deadline:
                            raise RuntimeError("Gazebo stream listener failed to start") from error
                        time.sleep(.1)
                yield port
            finally:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


def run_case(scene, live):
    world = build_world(scene, live)
    with (stream(world) if live else nullcontext()):
        result = summarize(world.run())
    return dict(scene=scene, livestream=live, **result)


def main():
    parser = argparse.ArgumentParser(description="Compare imported and native Gazebo lift sag with and without streaming")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    points = [run_case(scene, live) for scene, live in cases()]
    predicted = points[0]["predicted_mm"]
    observed = [point["droop_mm"] for point in points]
    verdict = {"id": "droop_eq_mg_over_k", "predicted": predicted, "observed": observed,
               "tolerance_mm": .02, "pass": all(abs(value - predicted) <= .02 for value in observed)}
    result = gazebo_result(ITEM, Path(__file__).stem,
                           dict(dt_s=DT, settle_steps=STEPS, target_m=TARGET, mass_kg=MASS,
                                stiffness_N_per_m=STIFFNESS, damping_N_s_per_m=critical(STIFFNESS, MASS)),
                           dict(cases=points), [verdict])
    write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
