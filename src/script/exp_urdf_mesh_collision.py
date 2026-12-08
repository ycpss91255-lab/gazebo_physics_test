import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from common.pallet_rays import OPEN_X, RAY_LENGTH, RAY_X, STEPS, TIME_STEP, YS, ZS, measure
from common.schema import gazebo_result, write

ITEM = "urdf-mesh-collision"


def make_urdf(mesh):
    return f"""<robot name="pallet_mesh"><link name="base_link">
      <inertial><origin xyz="0 0 0" rpy="0 0 0"/><mass value="25.0"/>
        <inertia ixx="1.0" ixy="0" ixz="0" iyy="1.0" iyz="0" izz="1.0"/></inertial>
      <visual><geometry><mesh filename="{mesh.as_uri()}"/></geometry></visual>
      <collision><geometry><mesh filename="{mesh.as_uri()}"/></geometry></collision>
    </link></robot>"""


def read_import(sdf):
    model = ET.fromstring(sdf).find("model")
    static = model.find("static")
    if static is None:
        static = ET.SubElement(model, "static")
    static.text = "true"
    shapes = [dict(geometry=geometry.tag, optimization=geometry.get("optimization"))
              for shape in model.findall("link/collision/geometry") for geometry in shape]
    return model, shapes


def imported_sdf(mesh):
    with TemporaryDirectory(prefix="gz-urdf-mesh-") as directory:
        urdf = Path(directory) / "pallet.urdf"
        urdf.write_text(make_urdf(mesh))
        process = subprocess.run(["gz", "sdf", "-p", str(urdf)], check=True, capture_output=True, text=True)
    return process.stdout


def main():
    parser = argparse.ArgumentParser(description="Measure the native URDF mesh collision path with the vendor pallet")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    local = root / "converted/urdf-pallet/pallet.obj"
    if not local.is_file():
        print(f"{ITEM}: needs local models (converted/urdf-pallet/pallet.obj)")
        return 0
    model, shapes = read_import(imported_sdf(local.resolve()))
    surveyed = measure(model, local.parent)
    data = gazebo_result(ITEM, Path(__file__).stem,
                         dict(y_m=YS, z_m=ZS, ray_origin_x_m=RAY_X, ray_length_m=RAY_LENGTH,
                              open_at_or_beyond_x_m=OPEN_X, time_step_s=TIME_STEP, steps=STEPS,
                              collision_detector="bullet"),
                         dict(surveyed, collision_shapes=shapes, isaac_collision_approximation="convexHull",
                              isaac_open_cells=0, tunnels_survived_import=surveyed["open_cells"] > 8), [],
                         checks=[{"id": "one_collision_mesh", "pass": len(shapes) == 1
                                  and shapes[0]["geometry"] == "mesh"},
                                 {"id": "pallet_intersects_grid", "pass": any(
                                     hit is not None for row in surveyed["grid_hit_x_m"] for hit in row)}])
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
