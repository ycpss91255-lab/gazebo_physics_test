import argparse
import json
import os
from pathlib import Path
from xml.etree import ElementTree as ET

from common.probe import World, box, joint, link, profile
from common.schema import gazebo_result, write

ITEM = "pallet-insertion"
LANES = ("free_control", "boundingCube", "convexHull", "convexDecomposition", "rawMesh")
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


def differences(points):
    reports = []
    for case in points:
        if case["lane"] == "rawMesh":
            continue
        depths = ", ".join(
            f"y={fork['lateral_y_m']:+.2f} m: {fork['penetration_depth_m']:.5f} / "
            f"{fork['isaac_penetration_depth_m']:.5f}" for fork in case["forks"]
        )
        reports.append(f"{case['lane']} peak penetration (Gazebo / Isaac, m): {depths}.")
    reports.append("External V-HACD and PhysX cooking can produce different collision hulls.")
    return reports


def record_camera(world, frames):
    from common.visual import camera, material

    frames.mkdir(parents=True)
    for index, text in enumerate(world.models):
        model = ET.fromstring(text)
        if model.get("name").startswith("fork_"):
            world.models[index] = material(text, "1 .34 .04 1")
            continue
        body = model.find("link")
        for collision in body.findall("collision"):
            visual = ET.SubElement(body, "visual", name=collision.get("name"))
            for child in collision:
                if child.tag in ("geometry", "pose"):
                    visual.append(child)
        world.models[index] = material(ET.tostring(model, encoding="unicode"), ".2 .6 .85 1")
    camera(world, frames, (-4, 4.4, 9), (0, 4.4, 0), (1280, 720), 1.05, 0, stamped=True)
    world.camera_output = frames
    world.real_time_factor = .06


def run_capture(world):
    def validate(rows):
        if [row[0] for row in rows] != list(range(1, STEPS + 1)):
            raise RuntimeError("Incomplete probe iteration sequence")
        expected_size = len(b"P6\n1280 720\n255\n") + 1280 * 720 * 3
        ticks = sorted(round(int(path.stem) * 1e-9 / DT) for path in world.camera_output.glob("*.ppm")
                       if path.stat().st_size == expected_size)
        if [tick for tick in ticks if tick % FRAME_STEPS == 0] != list(range(FRAME_STEPS, STEPS + 1, FRAME_STEPS)):
            raise RuntimeError(f"Expected {FRAMES} complete even-tick camera frames")

    return world.run(headless_rendering=True, validate_capture=validate)


def main():
    parser = argparse.ArgumentParser(description="Run the staged vendor pallet fork-insertion comparison")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    fixture = root / "converted/pallet-insertion"
    manifest = fixture / "conversion.json"
    if not manifest.is_file() or any(not (fixture / f"{name}.sdf").is_file() for name in LANES[1:]):
        print(f"{ITEM}: needs local models (converted/pallet-insertion)")
        return 0
    conversion = json.loads(manifest.read_text())
    world = build_world(fixture)
    if args.frames:
        record_camera(world, args.frames.resolve())
    points = summarize(run_capture(world) if args.frames else world.run())
    free_expected = VELOCITY * (FRAMES - 1) * FRAME_STEPS * DT - GAP
    free_actual = points[0]["best_penetration_m"]
    law = {"id": "free_prong_coasts_at_initial_velocity", "predicted": free_expected,
           "observed": free_actual, "tolerance_m": .005, "pass": abs(free_actual - free_expected) <= .005}
    checks = []
    for case in points:
        lane = case["lane"]
        if lane == "rawMesh":
            case["isaac"] = "Isaac data pending (paused)"
            continue
        for fork, depth in zip(case["forks"], ISAAC_PENETRATION_M[lane], strict=True):
            fork["isaac_penetration_depth_m"] = depth
        actual = [fork["entered"] for fork in case["forks"]]
        expected = [depth > ENTRY for depth in ISAAC_PENETRATION_M[lane]]
        case["matches_isaac_entry"] = actual == expected
        checks.append({"id": f"{lane}_entry", "expected": expected, "value": actual,
                       "pass": actual == expected})
    renderer = os.getenv("GZ_RENDERER", "no camera")
    if args.frames:
        renderer = next(line.split("=", 1)[1].strip()
                        for log in (Path.home() / ".gz").rglob("ogre2.log")
                        for line in log.read_text().splitlines() if "GL_RENDERER" in line and "=" in line)
    data = gazebo_result(ITEM, Path(__file__).stem,
                         dict(dt_s=DT, steps=STEPS, sample_dt_s=FRAME_STEPS * DT, frames=FRAMES,
                              initial_velocity_mps=VELOCITY, fork_width_m=.08,
                              fork_height_m=.06, fork_length_m=1.4, fork_center_z_m=.05, front_face_x_m=FACE_X,
                              start_gap_m=GAP, lane_spacing_m=2.2, entry_threshold_m=ENTRY,
                              decomposition=conversion),
                         dict(lanes=points, isaac_best_penetration_m=[max(v) for v in ISAAC_PENETRATION_M.values()]
                              + ["Isaac data pending (paused)"]),
                         [law], checks=checks, differences=differences(points))
    data["run_env"]["renderer"] = renderer
    for key, variable in (("host", "EXPERIMENT_HOST"), ("gpu", "HOST_GPU")):
        if os.getenv(variable):
            data["run_env"][key] = os.environ[variable]
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
