import argparse
from collections import Counter
import json
import math
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from uuid import uuid4
from xml.etree import ElementTree as ET

from common.probe import ROOT, World
from common.schema import gazebo_result, write

ITEM = "vendor-collision-inventory"
BOUNDS_TOLERANCE_M = 0.00005
LOAD_STEPS = 200
REFERENCES = {
    "pallet": (1, 304, [1.2132, .8023, .1425], [("Mesh", "boundingCube")]),
    "o3dyn_pallet": (19, 126590, [1.203, .8028, .5869],
                     [("Plane", None), ("Mesh", "convexDecomposition"), ("Cube", None)]),
    "pallet_holder": (3, 75104, [1.177, 1.8355, 1.3196], []),
    "small_KLT": (3, 2884, [.1978, .2966, .1464],
                  [("Cube", "none")] * 3 + [("Cube", "boundingCube")] + [("Cube", "none")] * 5),
    "small_KLT_visual_collision": (3, 2884, [.1978, .2966, .1464], [("Mesh", "boundingCube")]),
}
GAZEBO_COLLIDER_KINDS = {
    ("Mesh", "boundingCube"): "box",
    ("Mesh", "convexDecomposition"): "mesh",
    ("Cube", None): "box",
    ("Cube", "none"): "box",
    ("Cube", "boundingCube"): "box",
    ("Plane", None): "plane",
}


def inspect(path):
    model = ET.parse(path).find("model")
    meshes = [(link.get("name"), uri) for link in model.findall("link")
              for uri in link.findall("visual/geometry/mesh/uri")]
    colliders = model.findall("link/collision/geometry")
    vertices = []
    triangles = 0
    for link_name, mesh in meshes:
        with (path.parent / mesh.text).open() as obj:
            for line in obj:
                if link_name == "body" and line.startswith("v "):
                    vertices.append(tuple(map(float, line.split()[1:4])))
                elif line.startswith("f "):
                    triangles += len(line.split()) - 3
    size = [max(values) - min(values) for values in zip(*vertices, strict=True)]
    return dict(asset=model.attrib["name"], mesh_count=len(meshes), total_triangles=triangles,
                collider_count=len(colliders), collider_types=[geometry[0].tag for geometry in colliders],
                world_size_m=size)


def bounds_match(measured, reference):
    return all(math.isclose(actual, expected, rel_tol=0, abs_tol=BOUNDS_TOLERANCE_M)
               for actual, expected in zip(measured, reference, strict=True))


def collider_kinds_match(isaac_colliders, collision_entities):
    if collision_entities is None:
        return False
    expected = Counter(GAZEBO_COLLIDER_KINDS.get((collider["type"], collider["approximation"]))
                       for collider in isaac_colliders)
    return expected == Counter(kind for _, _, kind in collision_entities)


def load_in_gazebo(path):
    model = ET.parse(path).find("model")
    declared = sorted([link.get("name"), collision.get("name"), collision.find("geometry")[0].tag]
                      for link in model.findall("link") for collision in link.findall("collision"))
    for uri in model.findall(".//mesh/uri"):
        uri.text = str((path.parent / uri.text).resolve())

    with TemporaryDirectory(prefix="vendor-collision-") as name:
        directory = Path(name)
        inventory = directory / "collisions.json"
        world = World(.001, LOAD_STEPS * .001)
        world.models.append(ET.tostring(model, encoding="unicode"))
        world_path = world.write(directory)
        spec_path = directory / "spec.json"
        spec = json.loads(spec_path.read_text())
        spec.update(collision_inventory=str(inventory), collision_inventory_step=LOAD_STEPS)
        spec_path.write_text(json.dumps(spec))
        env = dict(os.environ, GZ_PARTITION=f"vendor-collision-{uuid4().hex}",
                   GZ_SIM_SYSTEM_PLUGIN_PATH=os.environ.get("PHYSICS_PROBE_BUILD", str(ROOT / "build")))
        command = ["gz", "sim", "-s", "-r", "--iterations", str(LOAD_STEPS), "-v", "4",
                   "--physics-engine", "gz-physics-dartsim-plugin", str(world_path)]
        try:
            run = subprocess.run(command, env=env, cwd=directory, check=False, timeout=60,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        except subprocess.TimeoutExpired:
            return {"pass": False, "returncode": None, "collision_entities": None,
                    "errors": ["gz sim timed out"]}

        log = re.sub(r"\x1b\[[0-9;]*m", "", run.stdout)
        errors = [line[line.index("[Err]"):].replace(str(path.parent), "<fixture>")
                  .replace(name, "<world>") for line in log.splitlines() if "[Err]" in line]
        collisions = sorted(json.loads(inventory.read_text())) if inventory.is_file() else None
        passed = run.returncode == 0 and not errors and collisions == declared
        return {"pass": passed, "returncode": run.returncode, "collision_entities": collisions, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description="Inspect NUC-local vendor SDF models and OBJ mesh measurements")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser() / "converted/vendor-collision"
    paths = {name: root / name / "model.sdf" for name in REFERENCES}
    missing = [name for name, path in paths.items() if not path.is_file()]
    if missing:
        print(f"{ITEM}: needs local models ({', '.join(missing)})")
        return 0
    results = []
    for name, path in paths.items():
        subprocess.run(["gz", "sdf", "-k", str(path)], check=True, capture_output=True, text=True)
        point = inspect(path)
        count, triangles, size, colliders = REFERENCES[name]
        point["isaac"] = dict(mesh_count=count, total_triangles=triangles,
                              collider_count=len(colliders), world_size_m=size,
                              colliders=[dict(type=kind, approximation=approximation)
                                         for kind, approximation in colliders])
        point["gazebo_load"] = load_in_gazebo(path)
        results.append(point)
    checks = [{"id": f"{point['asset']}_preserves_region_and_mesh_counts",
               "pass": all(point[key] == point["isaac"][key]
                           for key in ("mesh_count", "total_triangles", "collider_count"))}
              for point in results]
    checks.extend({"id": f"{point['asset']}_matches_isaac_bounds",
                   "pass": bounds_match(point["world_size_m"], point["isaac"]["world_size_m"])}
                  for point in results)
    checks.extend({"id": f"{point['asset']}_loads_in_gazebo",
                   "pass": point["gazebo_load"]["pass"]} for point in results)
    checks.extend({"id": f"{point['asset']}_matches_isaac_collision_kinds",
                   "pass": collider_kinds_match(point["isaac"]["colliders"],
                                                point["gazebo_load"]["collision_entities"])}
                  for point in results)
    data = gazebo_result(ITEM, Path(__file__).stem, dict(assets=list(REFERENCES),
                              bounds_absolute_tolerance_m=BOUNDS_TOLERANCE_M, load_steps=LOAD_STEPS),
                         dict(assets=results), [], checks=checks,
                         differences=["Bounds use exported mesh vertices. Source bounds can include authored USD extents.",
                                      "The loaded pallet wood region uses a static triangle mesh in Gazebo in place of Isaac convex decomposition."])
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
