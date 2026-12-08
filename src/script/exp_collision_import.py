import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from common.schema import gazebo_result, write
from common.probe import ROOT

ITEM = "analytic-collision-import"
ISAAC_REFERENCE = Path("test/isaac_ref") / f"{ITEM}.json"
BOXES = (
    ("cb_a", (.2, .2, .2), (.3, 0, 0)),
    ("cb_b", (.1, .4, .1), (-.3, 0, 0)),
    ("cb_c", (.15, .15, .3), (0, 0, .3)),
)


def vector(values):
    return " ".join(map(str, values))


def fixture():
    collisions = "".join(
        f'<collision><origin xyz="{vector(origin)}" rpy="0 0 0"/>'
        f'<geometry><box size="{vector(dimensions)}"/></geometry></collision>'
        for _, dimensions, origin in BOXES)
    return f"""<robot name="multibox"><link name="base_link">
        <inertial><mass value="1"/><inertia ixx=".01" ixy="0" ixz="0" iyy=".01" iyz="0" izz=".01"/></inertial>
        <visual><geometry><box size=".05 .05 .05"/></geometry></visual>
        {collisions}</link></robot>"""


def imported_sdf():
    with TemporaryDirectory(prefix="gz-analytic-import-") as directory:
        urdf = Path(directory) / "multibox.urdf"
        urdf.write_text(fixture())
        result = subprocess.run(["gz", "sdf", "-p", str(urdf)], check=True,
                                capture_output=True, text=True)
        return result.stdout


def inspect(sdf):
    colliders = []
    for link in ET.fromstring(sdf).findall("model/link"):
        for collision in link.findall("collision"):
            geometry, = collision.find("geometry")
            size = geometry.findtext("size")
            position = collision.findtext("pose", "0 0 0 0 0 0").split()[:3]
            colliders.append(dict(name=collision.attrib["name"], parent_link=link.attrib["name"],
                                  geometry=geometry.tag, size_m=tuple(map(float, size.split())) if size else None,
                                  local_xyz_m=tuple(map(float, position))))
    return colliders


def compare_isaac(colliders, reference):
    gazebo_boxes = Counter((entry["parent_link"], entry["local_xyz_m"])
                           for entry in colliders if entry["geometry"] == "box")
    isaac_boxes = Counter((entry["parent_path"].removeprefix("/multibox/Geometry/"),
                          tuple(entry["world_translate"]))
                          for entry in reference["colliders"]
                          if entry["type"] == "Cube" and entry["is_analytic_cube"]
                          and not entry["has_mesh_collision_api"]
                          and entry["approximation"] is None)
    passed = (len(colliders) == reference["n_colliders"] == gazebo_boxes.total() == isaac_boxes.total()
              and len(reference["colliders"]) == reference["n_colliders"]
              and not reference["colliders_grouped_under_scope"]
              and gazebo_boxes == isaac_boxes)
    return {"id": "matches_isaac_analytic_colliders", "reference": ISAAC_REFERENCE.as_posix(),
            "pass": passed}


def main():
    parser = argparse.ArgumentParser(description="Measure Gazebo analytic box preservation during URDF import")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    colliders = inspect(imported_sdf())
    actual = {(entry["size_m"], entry["local_xyz_m"]) for entry in colliders}
    expected = {(dimensions, origin) for _, dimensions, origin in BOXES}
    isaac = json.loads((ROOT / ISAAC_REFERENCE).read_text())
    checks = [
        {"id": "three_colliders_retained", "value": len(colliders), "expected": 3,
         "pass": len(colliders) == 3},
        {"id": "all_analytic_link_boxes", "value": [entry["geometry"] for entry in colliders],
         "pass": bool(colliders) and all(entry["geometry"] == "box" and entry["parent_link"] == "base_link"
                                         for entry in colliders)},
        {"id": "dimensions_and_offsets_retained", "pass": actual == expected},
        compare_isaac(colliders, isaac),
    ]
    data = gazebo_result(ITEM, Path(__file__).stem,
                         dict(authored_boxes=[dict(name=name, size_m=size, local_xyz_m=origin)
                                              for name, size, origin in BOXES]),
                         dict(colliders=colliders, collider_count=len(colliders)), [], checks=checks)
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
