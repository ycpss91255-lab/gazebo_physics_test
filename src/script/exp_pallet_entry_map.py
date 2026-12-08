import argparse
import os
from pathlib import Path
from xml.etree import ElementTree as ET

from common.pallet_rays import OPEN_X, RAY_LENGTH, RAY_X, YS, ZS, measure
from common.schema import gazebo_result, write

ITEM = "pallet-entry-map"
ISAAC_OPEN = {"boundingCube": 0, "convexHull": 13, "convexDecomposition": 68}


def main():
    parser = argparse.ArgumentParser(description="Raycast the archived vendor pallet entry face through Gazebo physics")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    source = root / "converted/pallet-entry-map"
    entries = {name: source / f"{name}.sdf" for name in ISAAC_OPEN}
    if any(not path.is_file() for path in entries.values()):
        print(f"{ITEM}: needs local models (converted/pallet-entry-map)")
        return 0
    points = []
    for name, path in entries.items():
        surveyed = measure(ET.parse(path).find("model"), path.parent)
        points.append(dict(approximation=name, isaac_open_cells=ISAAC_OPEN[name], **surveyed))
    counts = [point["open_cells"] for point in points]
    laws = [{"id": "solid_box_occludes_grid", "prediction": 0, "value": counts[0],
             "pass": counts[0] == 0}]
    checks = [{"id": "decomposition_opens_more_cells_than_a_solid_box", "value": counts,
               "pass": counts[2] > counts[0]}]
    result = gazebo_result(ITEM, Path(__file__).stem,
                           dict(y_m=YS, z_m=ZS, ray_origin_x_m=RAY_X, ray_length_m=RAY_LENGTH,
                                open_at_or_beyond_x_m=OPEN_X, physics_step_s=1 / 60,
                                steps_before_query=3, collision_detector="bullet",
                                decomposition=dict(algorithm="V-HACD", max_hulls=128,
                                                   max_vertices_per_hull=64, voxel_resolution=500000,
                                                   volume_error_percent=0.0, shrink_wrap=True)),
                           dict(maps=points), laws, checks=checks,
                           differences=["Gazebo uses DART with the Bullet collision detector and external collider cooking."])
    write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
