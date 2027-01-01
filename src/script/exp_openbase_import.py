import argparse
import hashlib
import math
import os
from pathlib import Path
import subprocess
from uuid import uuid4
import xml.etree.ElementTree as ET

from common.probe import ROOT, World
from common.schema import gazebo_result, write
from common.visual import camera, solid
from exp_tb3_open_loop import ENGINES, verify_engine

MINIMAL = "local/isaac_physics_test_ws/data/forklift-perf-benchmarks/src/model/urdf/robot/openbase/openbase_minimal.urdf"
PACKAGE = "upstream/OpenBase/ROS/open_base"
TENSOR = "ixx ixy ixz iyy iyz izz".split()
ROLES = ("visual", "collision")
STEPS = 2000
FPS = 60
DT = .001
HEIGHT = .05


def vector(text):
    return list(map(float, text.split()))


def link_data(node, source):
    inertia = node.find("inertial/inertia")
    if source:
        mass = node.find("inertial/mass").attrib["value"]
        tensor = [float(inertia.attrib[k]) for k in TENSOR]
        origin = node.find("inertial/origin")
        pose = vector(origin.get("xyz") if origin is not None else "0 0 0") + [0]*3
    else:
        mass = node.findtext("inertial/mass")
        tensor = [float(inertia.findtext(k)) for k in TENSOR]
        pose = vector(node.findtext("inertial/pose", "0 0 0 0 0 0"))
    data = dict(mass_kg=float(mass), inertia_kg_m2=tensor, pose=pose)
    for role in ROLES:
        meshes = node.findall(f"{role}/geometry/mesh")
        data[role] = [m.attrib["filename"] if source else m.findtext("uri") for m in meshes]
    return data


def joint_data(joint, source):
    data = dict(type=joint.attrib["type"])
    for side in ("parent", "child"):
        data[side] = joint.find(side).attrib["link"] if source else joint.findtext(side)
    if data["type"] != "fixed":
        axis = joint.find("axis")
        data["axis"] = vector(axis.attrib["xyz"] if source else axis.findtext("xyz"))
        limit = joint.find("limit" if source else "axis/limit")
        data["limits"] = ({} if limit is None else
                          dict(limit.attrib) if source else {x.tag: x.text for x in limit})
    return data


def inventory(robot, source):
    links = robot.findall("link")
    joints = robot.findall("joint")
    return dict(root=robot.attrib["name"], counts=[len(links), len(joints)],
                links={x.attrib["name"]: link_data(x, source) if x.find("inertial") is not None else None
                       for x in links},
                joints={x.attrib["name"]: joint_data(x, source) for x in joints})


def inspect(path, resources):
    def read():
        return subprocess.check_output(["gz", "sdf", "-p", str(path)], text=True, timeout=180)

    sdf = read()
    model, = ET.fromstring(sdf).findall("model")
    imported = inventory(model, False)
    frames = {f.attrib["name"]: [f.attrib["attached_to"], vector(f.findtext("pose"))]
              for f in model.findall("frame")}
    uris = sorted({uri for data in imported["links"].values() for role in ROLES for uri in data[role]})
    paths = [(resources / uri.removeprefix("model://")).resolve() for uri in uris]
    if any(not p.is_relative_to(resources.resolve()) or not p.is_file() for p in paths):
        raise ValueError("unresolved OpenBase mesh")
    binary = Path(os.environ.get("PHYSICS_PROBE_BUILD", ROOT / "build")) / "mesh_counts"
    args = [arg for pair in zip(uris, paths) for arg in pair]
    lines = subprocess.check_output([binary, *args], input=sdf, text=True).splitlines()
    bounds = {name: [float(low), float(high)]
              for name, low, high in map(str.split, lines[len(uris):])}
    if bounds.keys() != imported["links"].keys():
        raise ValueError("incomplete collision bounds")
    meshes = {uri: dict(vertices=int(v), indices=int(i))
              for uri, (v, i) in zip(uris, map(str.split, lines[:len(uris)]), strict=True)}
    return model, dict(urdf=inventory(ET.parse(path).getroot(), True), sdf=imported, frames=frames,
                       repeat_identical=read() == sdf, meshes=meshes, collision_z_bounds_m=bounds)


def deviations(case):
    for name, data in case["urdf"]["links"].items():
        if data is None:
            continue
        key = "origin_link" if name == "base_link" and case["frames"] else name
        actual = case["sdf"]["links"][key]
        yield name, abs(data["mass_kg"] - actual["mass_kg"]), max(
            abs(a-b) for a, b in zip(data["inertia_kg_m2"], actual["inertia_kg_m2"], strict=True))


def import_checks(case, full):
    source, target = case["urdf"], case["sdf"]
    expected = dict(source["links"])
    joints = dict(source["joints"])
    frames = {}
    if full:
        frames = dict(origin_joint=["origin_link", [0, 0, .01905, 0, 0, 0]],
                      base_link=["origin_joint", [0]*6])
        if expected["origin_link"] is not None or joints.pop("origin_joint") != dict(
                type="fixed", parent="origin_link", child="base_link"):
            raise ValueError("unexpected fixed root")
        expected["origin_link"] = dict(expected.pop("base_link"), pose=frames["origin_joint"][1])
    hierarchy = (source["root"] == target["root"] == "open_base" and case["repeat_identical"]
                 and source["counts"] == ([29, 28] if full else [1, 0])
                 and target["counts"] == [len(expected), len(joints)]
                 and case["frames"] == frames and expected.keys() == target["links"].keys()
                 and joints.keys() == target["joints"].keys()
                 and len(expected) == (28 if full else 1) and len(joints) == (27 if full else 0))
    yield "hierarchy", hierarchy
    if not hierarchy:
        return
    yield "joints", all(
        j["type"] == "continuous" and j["limits"] == {} and target["joints"][name] == dict(
            j, type="revolute", limits=dict(lower="-inf", upper="inf"),
            parent="origin_link" if full and j["parent"] == "base_link" else j["parent"])
        for name, j in joints.items())
    loaded = {uri for uri, counts in case["meshes"].items()
              if counts["vertices"] > 0 and counts["indices"] > 0}
    yield "geometry", all(
        len(data[role]) == 1 and data[role][0].startswith("package://open_base/mesh/")
        and target["links"][name][role] == [data[role][0].replace("package://", "model://")]
        and target["links"][name][role][0] in loaded
        for name, data in expected.items() for role in ROLES)
    yield "inertials", (all(data["pose"] == target["links"][name]["pose"] for name, data in expected.items())
                        and all(dm <= 1e-12 and di <= 1e-15 for _, dm, di in deviations(case)))


def checks(measured):
    verdicts = []

    def add(key, ok):
        verdicts.append({"id": key, "pass": ok})

    for label in ("minimal", "full"):
        for key, ok in import_checks(measured["imports"][label], label == "full"):
            add(f"{label}.{key}", ok)
        for engine in ENGINES:
            case = measured["settle"][engine][label]
            key = f"{engine}.{label}"
            add(key + ".finite", case["finite_steps"] == STEPS)
            add(key + ".settled", case["tail_span_m"] < .0005
                and case["tail_rms_mps"] < .005 and case["tail_rms_radps"] < .2)
    return verdicts


def laws(measured):
    for label, model in measured["imports"].items():
        rest = -min(low for low, high in model["collision_z_bounds_m"].values())
        for engine in ENGINES:
            case = measured["settle"][engine][label]
            key = f"{engine}.{label}"
            fall = HEIGHT - .5 * 9.81 * .05**2
            error = case["z_50ms_m"] - fall
            yield {"id": key + ".fall", "predicted_m": fall, "observed_m": case["z_50ms_m"],
                   "deviation_m": error, "tolerance_m": .0005, "pass": abs(error) < .0005}
            offset = case["final_z_m"] - rest
            expected = .01 if engine == "bullet-featherstone" else 0.
            yield {"id": key + ".rest", "predicted_m": rest, "observed_m": case["final_z_m"],
                   "deviation_m": offset, "matches_geometry": abs(offset) < .0005,
                   "expected_collision_offset_m": expected, "tolerance_m": .0005,
                   "pass": abs(offset - expected) < .0005}


def measure(rows, index):
    bodies = [r[2][index] for r in rows]
    tail = bodies[-250:]
    heights = [b[2] for b in tail]
    return dict(finite_steps=sum(all(map(math.isfinite, b)) for b in bodies),
                z_50ms_m=bodies[49][2], final_z_m=heights[-1], tail_span_m=max(heights)-min(heights),
                tail_rms_mps=math.sqrt(sum(b[7]**2 for b in tail)/len(tail)),
                tail_rms_radps=math.sqrt(sum(sum(x*x for x in b[13:16]) for b in tail)/len(tail)),
                z_m_60hz=[bodies[round(i*1000/FPS)-1][2] for i in range(1, 121)])


def settle(models, engine, resources, domain, frames):
    world = World(DT, STEPS*DT, sdf_version="1.11")
    world.partition = f"openbase-{uuid4().hex}"
    world.sim_options = ("--physics-engine", f"gz-physics-{ENGINES[engine]}-plugin", "-v", "4")
    solid(world, "ground", (0, 0, -.05), (2, 2, .1), ".12 .24 .32 1")
    roots = {}
    for label, x in (("minimal", -.08), ("full", .08)):
        model = ET.fromstring(ET.tostring(models[label]))
        for plugin in model.findall("plugin[@name='gazebo_ros_control']"):
            model.remove(plugin)
        model.set("name", label)
        ET.SubElement(model, "pose").text = f"{x} 0 {HEIGHT} 0 0 0"
        world.models.append(ET.tostring(model, encoding="unicode"))
        root = "base_link" if label == "minimal" else "origin_link"
        for node in model.findall("link"):
            if node.attrib["name"] == root:
                roots[label] = len(world.bodies)
            world.bodies.append(dict(model=label, link=node.attrib["name"], mode="observe_twist"))
    if frames:
        directory = frames.resolve() / engine
        directory.mkdir(parents=True)
        camera(world, directory, (0, -.34, .19), (0, 0, .025), (800, 450), .89, FPS, stamped=True)
        world.camera_output = directory
    env = dict(os.environ, ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
               GZ_SIM_RESOURCE_PATH=str(resources))
    rows = world.run(headless_rendering=bool(frames), env=env,
                     check_stdout=lambda out: verify_engine(out, engine))
    if not all(math.isfinite(value) for _, _, bodies in rows for b in bodies for value in b):
        raise ValueError("nonfinite link state")
    data = {label: measure(rows, index) for label, index in roots.items()}
    if frames:
        files = sorted(directory.glob("*.ppm"), key=lambda p: int(p.stem))[:120]
        if len(files) != 120 or any(abs(int(p.stem)/1e9-i/FPS) > .004 for i, p in enumerate(files)):
            raise ValueError("incomplete 60 Hz camera capture")
        data["frames"] = {p.stem: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    return data, dict(ros_domain_id=domain, gz_partition=world.partition, ros_automatic_discovery_range="LOCALHOST")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser().resolve()
    paths = dict(minimal=root / MINIMAL, full=root / PACKAGE / "urdf/description.urdf")
    if not all(path.is_file() for path in paths.values()):
        print("openbase-import: needs local models (minimal URDF and upstream OpenBase)")
        return
    domain = int(os.environ["ROS_DOMAIN_ID"])
    if not 1 <= domain <= 100 or 73 in (domain, domain+1):
        parser.error("reserve two consecutive ROS domains in 1..101 excluding 73")
    resources = (root / PACKAGE).parent
    before = os.getloadavg()[0]
    cases = {}
    models, imports, runs = {}, {}, {}
    for label, path in paths.items():
        models[label], imports[label] = inspect(path, resources)
    for i, engine in enumerate(ENGINES):
        runs[engine], cases[engine] = settle(models, engine, resources, domain+i, args.frames)
    measured = dict(imports=imports, settle=runs)
    after = os.getloadavg()[0]
    result = gazebo_result("openbase-import", Path(__file__).stem,
                           dict(dt_s=DT, steps=STEPS, spawn_z_m=HEIGHT, tensor_order=TENSOR),
                           measured, laws(measured), checks=checks(measured),
                           differences=["Bullet Featherstone shows a +10 mm collision offset from mesh support."])
    result["engine_version"].pop("physics_plugin")
    result["run_env"].update(cases=cases, load_1m_before=before, load_1m_after=after)
    write(args.out, result)
    return int(not result["pass"])


if __name__ == "__main__":
    raise SystemExit(main())
