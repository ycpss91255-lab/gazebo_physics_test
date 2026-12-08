import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from common import visual
from common.drive import critical, drive
from common.probe import World, profile
from common.schema import gazebo_result, write

ITEM = "proto-sag"
DT = 1 / 60
STEPS = 300
TARGET = .3
MASS = 10
STIFFNESS = 100000
DAMPING = critical(STIFFNESS, MASS)
PREDICTED_MM = 1000 * MASS * 9.81 / STIFFNESS
ISAAC_DROOP_MM = .7911503314971813


def local_model():
    return Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser() / "converted/proto-sag.sdf"


def build_world(asset):
    model = ET.parse(asset).find('model[@name="lift"]')
    if model is None or float(model.findtext('link[@name="arm"]/inertial/mass')) != MASS:
        raise ValueError("a converted 10 kg prototype lift is required")
    axis = model.find('joint[@name="drive"]/axis')
    dynamics = axis.find("dynamics")
    if dynamics is not None:
        axis.remove(dynamics)
    world = World(DT, STEPS * DT, matched_drive="native-spring")
    world.models.append(ET.tostring(model, encoding="unicode"))
    world.joints.append(drive("lift", "drive", STIFFNESS, DAMPING, profile(TARGET), effort=100000))
    world.real_time_factor = 1
    world.partition = os.environ.get("GZ_PARTITION")
    world.systems.append('<plugin filename="gz-sim-scene-broadcaster-system" '
                         'name="gz::sim::systems::SceneBroadcaster"/>')
    return world


def summarize(rows):
    if len(rows) != STEPS:
        raise ValueError(f"expected {STEPS} probe samples, received {len(rows)}")
    positions = [joints[0][0] for _, joints, _ in rows]
    tail = positions[-60:]
    return dict(settled_position_m=tail[-1], droop_mm=1000 * (TARGET - tail[-1]),
                drift_mm=1000 * (max(tail) - min(tail)), position_m=positions,
                predicted_mm=PREDICTED_MM, isaac_droop_mm=ISAAC_DROOP_MM)


def record(asset, capture_dir):
    from PIL import Image

    world = build_world(asset)
    visual.camera(world, capture_dir, (0, -1.3, .75), (0, 0, .32), (640, 360), .85, 0, stamped=True)
    world.camera_output = capture_dir
    measurement = summarize(world.run(headless_rendering=True))
    frames = sorted(capture_dir.glob("*.ppm"), key=lambda path: int(path.stem))
    if not frames:
        raise RuntimeError("Gazebo camera produced no evidence frames")
    with Image.open(frames[-1]) as frame:
        image = visual.statistics(frame)
    return dict(measurement, frame_capture=dict(image, count=len(frames)))


def main():
    parser = argparse.ArgumentParser(description="Render the prototype sag settle from a local SDF conversion")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    asset = local_model()
    if not asset.is_file():
        print(f"{ITEM}: needs local models (converted/proto-sag.sdf)")
        return 0
    with TemporaryDirectory(prefix="gz-proto-sag-") as path:
        measurement = record(asset, Path(path))
    observed = measurement["droop_mm"]
    law = {"id": "droop_eq_mg_over_k", "predicted": PREDICTED_MM, "observed": observed,
           "tolerance_mm": .02, "pass": abs(observed - PREDICTED_MM) <= .02}
    nonblank = {"id": "camera_frame_nonblank", "value": measurement["frame_capture"]["lum_span"],
                "threshold": ">20", "pass": measurement["frame_capture"]["lum_span"] > 20}
    result = gazebo_result(ITEM, Path(__file__).stem,
                           dict(dt_s=DT, steps=STEPS, target_m=TARGET, mass_kg=MASS,
                                stiffness_N_per_m=STIFFNESS, damping_N_s_per_m=DAMPING),
                           measurement, [law], checks=[nonblank])
    write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
