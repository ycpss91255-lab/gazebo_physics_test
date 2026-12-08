import argparse
import os
from pathlib import Path
from xml.etree import ElementTree as ET

from common.probe import World, box, joint, link, profile
from common.schema import gazebo_result, write

ITEM = "pallet-insertion"
LANES = ("free_control", "boundingCube", "convexHull", "convexDecomposition")
OFFSETS = (-.15, 0, .15)
ISAAC_PENETRATION_M = {
    "free_control": (2.6284, 2.6284, 2.6284),
    "boundingCube": (-.0001, -.0001, -.0001),
    "convexHull": (.0015, .0015, .0015),
    "convexDecomposition": (2.6284, .005, 2.6284),
}
DT = 1 / 120
FRAME_STEPS = 2
FRAMES = 320
STEPS = FRAMES * FRAME_STEPS
FACE_X = -.605
HALF_LENGTH = .70
GAP = .03
START_X = FACE_X - HALF_LENGTH - GAP
VELOCITY = .5
MASS = 1
ENTRY = .30


def build_world(models):
    world = World(DT, STEPS * DT)
    for index, lane in enumerate(LANES):
        y = 2.2 * index
        if lane != "free_control":
            model_path = models / f"{lane}.sdf"
            pallet = ET.parse(model_path).find("model")
            ET.SubElement(pallet, "pose").text = f"0 {y} 0 0 0 0"
            for uri in pallet.findall(".//mesh/uri"):
                uri.text = (model_path.parent / uri.text).resolve().as_uri()
            world.models.append(ET.tostring(pallet, encoding="unicode"))
        for offset_index, offset in enumerate(OFFSETS):
            name = f"fork_{lane}_{offset_index}"
            prong = link("body", MASS, inertia=.165, gravity=False, geometry=box("1.40 .08 .06"))
            slide = joint("slide", "world", "body", "1 0 0", lower=-1, upper=1000)
            world.model(name, prong + slide, f"{START_X} {y + offset} .05 0 0 0")
            world.bodies.append(dict(model=name))
            world.joints.append(dict(model=name, joint="slide", mode="impulse", target=profile(0),
                                     load=MASS * VELOCITY / DT))
    return world


def summarize(rows):
    histories = list(zip(*([joint[0] - GAP for joint in sample] for _, sample, _ in rows[FRAME_STEPS - 1:-1:FRAME_STEPS]), strict=True))
    lanes = []
    for index, lane in enumerate(LANES):
        forks = []
        for offset, history in zip(OFFSETS, histories[index * 3:(index + 1) * 3], strict=True):
            series = [-GAP, *history]
            maximum = max(series)
            forks.append(dict(lateral_y_m=offset, max_center_x_m=START_X + maximum + GAP,
                              penetration_depth_m=maximum, entered=maximum > ENTRY, trace_penetration_m=series))
        lanes.append(dict(lane=lane, forks=forks, best_penetration_m=max(f["penetration_depth_m"] for f in forks),
                          any_entered=any(f["entered"] for f in forks)))
    return lanes


def run(models):
    world = build_world(models)
    rows = world.run()
    return summarize(rows)


def main():
    parser = argparse.ArgumentParser(description="Run the staged vendor pallet fork-insertion comparison")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    fixture = root / "converted/pallet-insertion"
    if any(not (fixture / f"{name}.sdf").is_file() for name in LANES[1:]):
        print(f"{ITEM}: needs local models (converted/pallet-insertion)")
        return 0
    points = run(fixture)
    free_expected = VELOCITY * (FRAMES - 1) * FRAME_STEPS * DT - GAP
    free_actual = points[0]["best_penetration_m"]
    law = {"id": "free_prong_coasts_at_initial_velocity", "predicted": free_expected,
           "observed": free_actual, "tolerance_m": .005, "pass": abs(free_actual - free_expected) <= .005}
    expected = [True, False, False, True]
    actual = [case["any_entered"] for case in points]
    checks = [{"id": "entry_by_approximation", "expected": expected, "value": actual, "pass": actual == expected}]
    for case in points:
        isaac_depths = ISAAC_PENETRATION_M[case["lane"]]
        for fork, depth in zip(case["forks"], isaac_depths, strict=True):
            fork["isaac_penetration_depth_m"] = depth
    data = gazebo_result(ITEM, Path(__file__).stem,
                         dict(dt_s=DT, steps=STEPS, sample_dt_s=FRAME_STEPS * DT, frames=FRAMES,
                              initial_velocity_mps=VELOCITY, fork_width_m=.08,
                              fork_height_m=.06, fork_length_m=1.4, fork_center_z_m=.05, front_face_x_m=FACE_X,
                              start_gap_m=GAP, lane_spacing_m=2.2, entry_threshold_m=ENTRY, hull_cap=64),
                         dict(lanes=points, isaac_best_penetration_m=[max(ISAAC_PENETRATION_M[lane]) for lane in LANES]),
                         [law], checks=checks,
                         differences=[
                             "At -0.15 m in convexDecomposition, the Gazebo fork stalls inside the tunnel at "
                             "0.5242 m while Isaac reaches 2.6284 m. Different hull geometry from external "
                             "vhacdx cooking and PhysX V-HACD is a likely cause."
                         ])
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
