import argparse
import json
import math
import os
from pathlib import Path
import xml.etree.ElementTree as ET

from common.schema import gazebo_version, run_env
from common.probe import World, box, link, profile
from common.visual import camera, solid

FPS = 60
DT = 0.016666667
DURATION = 3
WHEELED_INITIAL_Z = 0.021
TWIST = (0.5, 0.0, 0.0)


def model_paths():
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    return root / "tmp" / "openbase-minimal-fixed-twist.sdf", root / "tmp" / "openbase-fixed-twist.sdf"


def measure(samples, initial_z):
    trace = []
    for step, _, (base,) in samples:
        x, y, z, qw, qx, qy, qz = base[:7]
        yaw = math.atan2(2 * (qw * qz + qx * qy), 1 - 2 * (qy*qy + qz*qz))
        time = step / FPS
        trace.append(dict(
            time_s=time, position_m=[x, y, z], yaw_rad=yaw,
            linear_velocity_mps=[base[9], base[12], base[10]],
            angular_velocity_radps=base[13:16],
            ideal_xy_m=[TWIST[0] * time, TWIST[1] * time],
        ))

    return dict(
        trace=trace,
        max_horizontal_error_m=max(math.dist(row["position_m"][:2], row["ideal_xy_m"]) for row in trace),
        max_vertical_drift_m=max(abs(row["position_m"][2] - initial_z) for row in trace),
        max_yaw_error_rad=max(abs(row["yaw_rad"] - TWIST[2] * row["time_s"]) for row in trace),
        max_abs_vertical_velocity_mps=max(abs(row["linear_velocity_mps"][2]) for row in trace),
    )


def run_case(model, gravity, initial_z, frames=None):
    world = World(DT, DURATION)
    base = model.find("./link[@name='base_link']")
    gravity_tag = base.find("gravity")
    if gravity_tag is None:
        gravity_tag = ET.SubElement(base, "gravity")
    gravity_tag.text = str(gravity).lower()
    ET.SubElement(model, "pose").text = f"0 0 {initial_z} 0 0 0"
    world.models.append(ET.tostring(model, encoding="unicode"))
    world.model("ground", link("body", 1, geometry=box("100 100 0.1")),
                "0 0 -0.05 0 0 0", static=True)
    world.bodies.append(dict(model=model.attrib["name"], link="base_link", mode="velocity_only",
                             motion=[profile(value) for value in TWIST]))
    if frames is not None:
        frames.mkdir(parents=True)
        for tick in range(7):
            solid(world, f"tick_{tick}", (tick / 4, -0.14, 0.001),
                  (0.008, 0.07, 0.002), ".08 .18 .27 1")
        camera(world, frames, (0.73, -1.23, 1.5), (0.75, 0, 0), (1280, 720), 1.0, FPS,
               stamped=True)
        world.camera_output = frames
    return dict(initial_xyz_m=[0, 0, initial_z], base_gravity=gravity,
                **measure(world.run(headless_rendering=frames is not None), initial_z))


def main():
    parser = argparse.ArgumentParser(description="Measure OpenBase world-frame fixed-twist motion")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    minimal, wheeled = model_paths()
    missing = [path.name for path in (minimal, wheeled) if not path.is_file()]
    if missing:
        print(f"openbase-fixed-twist: needs local models: convert the staged OpenBase URDFs to tmp/ under ISAAC_TEST_MODELS ({', '.join(missing)})")
        return

    frames = args.frames.resolve() if args.frames is not None else None
    cases = {}
    for label, path, gravity, initial_z in (
        ("isaac_matched", minimal, False, 0.0),
        ("gravity_off", wheeled, False, WHEELED_INITIAL_Z),
        ("gravity_on", wheeled, True, WHEELED_INITIAL_Z),
    ):
        model = ET.parse(path).getroot().find("model")
        if label == "isaac_matched" and (
            model is None
            or [link.get("name") for link in model.findall(".//link")] != ["base_link"]
            or model.findall(".//joint")
            or model.findall(".//collision")
        ):
            parser.error("Isaac-matched OpenBase requires one base_link without joints or collisions")
        cases[label] = dict(
            converted_model=path.name, isaac_matched=(label == "isaac_matched"),
            **run_case(model, gravity, initial_z, frames / label if frames is not None else None),
        )
    versions = gazebo_version()
    result = dict(
        engine_version=versions, run_env=run_env(versions),
        physics_step_s=DT, duration_s=DURATION,
        commanded_world_linear_mps=[*TWIST[:2], 0],
        commanded_world_angular_radps=[0, 0, TWIST[2]],
        cases=cases,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
