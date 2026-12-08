"""Compare Waffle Pi wheel colliders on DART and Bullet Featherstone."""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import secrets
import statistics
from uuid import uuid4
import xml.etree.ElementTree as ET

from common.engine_version import gazebo_version
from common.probe import World, box, link, profile


MODEL_DIRECTORY = Path("tmp/gazebo_physics_test-126")
VARIANTS = ("cylinder", "hull", "sphere")
ENGINES = ("dart", "bullet-featherstone")
WHEELS = ("wheel_left_joint", "wheel_right_joint")
HZ = 60
SUBSTEPS = 10
PHYSICS_HZ = HZ * SUBSTEPS
SETTLE_S = 1
DRIVE_S = 10
TARGET = 5
RADIUS = 0.033
WIDTH = 0.018
HULL_SIDES = 64
DROP_M = 0.03
IDEAL = TARGET * RADIUS * DRIVE_S
DAMPING = 180 / math.pi
WHEEL_INERTIA = 2.0712558e-05
ISAAC = {
    "cylinder": {"physx_travel_m": 0, "newton_travel_m": 1.6374},
    "hull": {"physx_travel_m": 1.3108, "newton_travel_m": 1.6310},
    "sphere": {"physx_travel_m": 1.5356, "newton_travel_m": 1.6352,
               "physx_wheel_std_rad_s": [8.1e-05, 0.0001]},
}


def yaw(body):
    w, x, y, z = body[3:7]
    return math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))


def summarize(rows):
    settle_step = SETTLE_S * PHYSICS_HZ
    active = [row for row in rows if row[0] >= settle_step]
    _, _, (initial,) = active[0]
    trace = []
    for step, wheels, (body,) in active:
        if step % SUBSTEPS == 0:
            dx, dy = body[0] - initial[0], body[1] - initial[1]
            trace.append([(step - settle_step) / PHYSICS_HZ, math.hypot(dx, dy),
                          dx, dy, yaw(body), wheels[0][1], wheels[1][1],
                          wheels[0][0], wheels[1][0]])
    end, _, (body,) = active[-1]
    tail = [row for row in active if row[0] >= end - 2 * PHYSICS_HZ]
    _, first_wheels, (first_body,) = tail[0]
    _, last_wheels, _ = tail[-1]
    tail_s = (end - tail[0][0]) / PHYSICS_HZ
    speeds = [[row[1][index][1] for row in tail] for index in range(len(WHEELS))]
    heights = [row[2][0][2] for row in active]
    speed = math.hypot(body[0] - first_body[0], body[1] - first_body[1]) / tail_s
    means = [statistics.fmean(side) for side in speeds]
    omega = statistics.fmean(means)
    heading = yaw(body) - yaw(initial)
    return {
        "travel_m": trace[-1][1],
        "forward_m": trace[-1][2],
        "lateral_m": trace[-1][3],
        "heading_drift_rad": math.atan2(math.sin(heading), math.cos(heading)),
        "wheel_tail_mean_rad_s": means,
        "wheel_tail_std_rad_s": [statistics.pstdev(speed) for speed in speeds],
        "wheel_tail_from_angle_rad_s": [(last[0] - first[0]) / tail_s
                                        for first, last in zip(first_wheels, last_wheels)],
        "tail_planar_speed_m_s": speed,
        "effective_radius_m": speed / omega if omega else None,
        "ride_height_tail_mean_m": statistics.fmean(row[2][0][2] for row in tail),
        "min_z_m": min(heights),
        "max_z_m": max(heights),
        "travel_error_m": trace[-1][1] - IDEAL,
    }, trace


def make_world(model_path, engine, partition):
    model = ET.parse(model_path).getroot()
    if model.tag != "model" or model.get("name") != "waffle_pi":
        raise ValueError(f"expected a waffle_pi SDF model in {model_path.name}")
    world = World(1 / PHYSICS_HZ, SETTLE_S + DRIVE_S)
    world.partition = partition
    plugin = "dartsim" if engine == "dart" else engine
    world.sim_options = ("--physics-engine", f"gz-physics-{plugin}-plugin")
    collider = "mesh" if model_path.stem == "hull" else model_path.stem
    for side in ("left", "right"):
        geometry = model.find(f"./link[@name='wheel_{side}_link']/collision/geometry")
        if geometry is None or [shape.tag for shape in geometry] != [collider]:
            raise ValueError(f"expected {model_path.stem} wheel collision on the {side} wheel")
        shape = geometry[0]
        if collider == "mesh":
            if shape.get("optimization") != "convex_hull" or shape.findtext("uri") != "wheel_hull.obj":
                raise ValueError("expected the local wheel_hull.obj and convex hull optimization")
            shape.find("uri").text = (model_path.parent / "wheel_hull.obj").resolve().as_uri()
        elif (float(shape.findtext("radius", "nan")) != RADIUS
              or (collider == "cylinder" and float(shape.findtext("length", "nan")) != WIDTH)):
            raise ValueError(f"unexpected {collider} dimensions on the {side} wheel")
        if model.find(f"./link[@name='caster_back_{side}_link']/collision") is None:
            raise ValueError("expected separate caster links")
    for pose in model.findall("pose"):
        model.remove(pose)
    ET.SubElement(model, "pose").text = f"0 0 {DROP_M} 0 0 0"
    for part in model.findall("link"):
        mu = 0.01 if part.get("name").startswith("caster_back_") else 1
        for collision in part.findall("collision"):
            for surface in collision.findall("surface"):
                collision.remove(surface)
            collision.append(ET.fromstring(f"""
              <surface><friction>
                <ode><mu>{mu}</mu><mu2>{mu}</mu2></ode>
                <bullet><friction>{mu}</friction><friction2>{mu}</friction2></bullet>
              </friction><bounce><restitution_coefficient>0</restitution_coefficient></bounce></surface>"""))
    ground = link("body", 1, geometry=box("60 60 0.1"), mu=1).replace(
        "</friction>", "<bullet><friction>1</friction><friction2>1</friction2></bullet>"
        "<torsional><coefficient>0</coefficient></torsional></friction>")
    world.model("ground", ground, pose="0 0 -0.05 0 0 0", static=True)
    world.models.append(ET.tostring(model, encoding="unicode"))
    world.bodies.append(dict(model="waffle_pi", link="base_footprint"))
    world.joints.extend(
        dict(model="waffle_pi", joint=wheel, mode="force",
             target=profile(0, start=SETTLE_S, duration=DRIVE_S, speed=TARGET),
             feed_forward=True, d=DAMPING, implicit_mass=WHEEL_INERTIA)
        for wheel in WHEELS
    )
    return world


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--require-models", action="store_true")
    args = parser.parse_args(argv)
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    models = {variant: root / MODEL_DIRECTORY / f"{variant}.sdf" for variant in VARIANTS}
    missing = [path.name for path in models.values() if not path.is_file()]
    if models["hull"].is_file() and not (root / MODEL_DIRECTORY / "wheel_hull.obj").is_file():
        missing.append("wheel_hull.obj")
    if missing:
        reason = "needs local models"
        print(f"{reason}: {', '.join(missing)}")
        result = dict(status="skipped", reason=reason, missing=missing)
    else:
        result = {
            "status": "completed",
            "model": "TurtleBot3 Waffle Pi",
            "engine_versions": {key: value for key, value in gazebo_version().items() if key != "physics_plugin"},
            "environment": {key: os.environ.get(key, "unreported")
                            for key in ("RUN_LOCATION", "HOST_GPU", "GL_RENDERER")},
            "model_sha256": {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                             for path in [*models.values(), root / MODEL_DIRECTORY / "wheel_hull.obj"]},
            "isaac_duration_s": 10,
            "isaac_other_metrics": "Isaac data pending (paused)",
            "isaac_sources": [
                "https://github.com/ycpss91255-lab/isaac_physics_test/issues/16",
            ],
            "parameters": {
                "wheel_radius_m": RADIUS, "cylinder_width_m": WIDTH, "hull_sides": HULL_SIDES,
                "target_rad_s": TARGET, "duration_s": DRIVE_S, "settle_s": SETTLE_S,
                "drop_m": DROP_M, "physics_hz": PHYSICS_HZ, "trace_hz": HZ,
                "ground_mu": 1, "chassis_mu": 1, "wheel_mu": 1, "caster_mu": 0.01, "restitution": 0,
                "drive_damping_N_m_s_per_rad": DAMPING,
                "implicit_drive_inertia_kg_m2": WHEEL_INERTIA,
            },
            "law": {"travel_m": IDEAL, "formula": "target_rad_s * wheel_radius_m * duration_s"},
            "isaac": ISAAC,
            "trace_columns": ["time_s", "travel_m", "x_m", "y_m", "yaw_rad", "left_rad_s",
                              "right_rad_s", "left_angle_rad", "right_angle_rad"],
            "runs": [],
        }
        os.environ["ROS_AUTOMATIC_DISCOVERY_RANGE"] = "LOCALHOST"
        domains = set()
        for engine in ENGINES:
            for variant, path in models.items():
                domain = secrets.choice(sorted(set(range(1, 101)) - domains))
                domains.add(domain)
                os.environ["ROS_DOMAIN_ID"] = str(domain)
                partition = f"tb3-wheel-{uuid4().hex}"
                print(f"{engine} / {variant}", flush=True)
                world = make_world(path, engine, partition)
                metrics, trace = summarize(world.run())
                result["runs"].append(dict(engine=engine, variant=variant, ros_domain_id=domain,
                                           gz_partition=partition, metrics=metrics, trace=trace))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n")
    return int(bool(missing) and args.require_models)


if __name__ == "__main__":
    raise SystemExit(main())
