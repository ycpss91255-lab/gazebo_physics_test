"""Measure open-loop TurtleBot3 endpoint errors in Gazebo."""

import argparse
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import re
import statistics
import struct
import subprocess
from uuid import uuid4
import xml.etree.ElementTree as ET

from common.engine_version import gazebo_version
from common.probe import World, box, link

MODEL = Path("converted/tb3-wheel-colliders/sphere.sdf")
ENGINES = {"dart": "dartsim", "bullet-featherstone": "bullet-featherstone"}
ROUTES = ("straight", "square")
DAMPINGS = (1, 10, 174.5)
SUBSTEPS = (1, 2, 5, 10)
HZ = 60
RADIUS = 0.033
LEG_TICKS = 364
TURN_TICKS = 94
WHEEL_INERTIA = 2.0712558e-5
ENDPOINTS = {"straight": (1, 0), "square": (0, 0)}
REFERENCES = {
    "isaac": {
        "sources": ["https://github.com/ycpss91255-lab/isaac_physics_test/issues/25",
                    "https://github.com/ycpss91255-lab/isaac/issues/310"],
        "damping": 1,
        "physx": {"straight_mm": 25.6, "square_mm": 334, "bit_identical": True},
        "newton": {"straight_mm": 14.0, "square_mm": 168, "bit_identical": False, "substeps": 10},
        "physx_damping_174_5": {"straight_mm": 25.6, "square_mm": 333},
    },
    "mujoco": {
        "source": "https://github.com/ycpss91255-lab/mujoco_physics_test/pull/134",
        "damping": 1,
        "substeps": 10,
        "newton": {"straight_mm": 6.56, "square_mm": 39.62, "bit_identical": True},
        "pgs": {"straight_mm": 6.56, "square_mm": 39.79, "bit_identical": True},
        "cg": {"straight_mm": 6.56, "square_mm": 39.96, "bit_identical": True},
    },
}


def model_path():
    return Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser() / MODEL


def schedule(route, track):
    leg_speed = HZ / (RADIUS * LEG_TICKS)
    turn_speed = math.pi * track * HZ / (4 * RADIUS * TURN_TICKS)
    leg = (LEG_TICKS, leg_speed, leg_speed)
    turn = (TURN_TICKS, -turn_speed, turn_speed)
    return [leg] if route == "straight" else [leg, turn] * 12


def ideal_trace(route, track):
    x = y = yaw = 0.0
    trace = [(x, y, yaw)]
    for ticks, left, right in schedule(route, track):
        distance = RADIUS * (right + left) / (2 * HZ)
        turn = RADIUS * (right - left) / (track * HZ)
        for _ in range(ticks):
            x += distance * math.cos(yaw)
            y += distance * math.sin(yaw)
            yaw += turn
            trace.append((x, y, yaw))
    return trace


def load_model(path):
    model = ET.parse(path).getroot()
    positions = []
    for side in ("left", "right"):
        wheel = model.find(f"./link[@name='wheel_{side}_link']/collision/geometry/sphere")
        joint = model.find(f"./joint[@name='wheel_{side}_joint']/pose")
        if wheel is None or float(wheel.findtext("radius")) != RADIUS or joint is None:
            raise ValueError("expected the converted Waffle Pi model with 33 mm sphere wheels")
        positions.append(float(joint.text.split()[1]))
    if model.tag != "model" or model.get("name") != "waffle_pi" or positions[0] <= positions[1]:
        raise ValueError("expected the converted Waffle Pi with a positive wheel track")
    return ET.tostring(model, encoding="unicode"), positions[0] - positions[1]


def wheel_profile(segments, wheel, step_s):
    target = {"offset": 0}
    end_tick = HZ + sum(ticks for ticks, *_ in segments)
    for segment in reversed(segments):
        end = end_tick / HZ - step_s / 2
        end_tick -= segment[0]
        target = dict(offset=0, speed=segment[wheel], start=end_tick / HZ - step_s / 2,
                      end=end, next=target)
    return target


def make_world(model, track, engine, route, damping, substeps):
    segments = schedule(route, track)
    step_s = 1 / (HZ * substeps)
    world = World(step_s, 1 + sum(segment[0] for segment in segments) / HZ)
    plugin = f"gz-physics-{ENGINES[engine]}-plugin"
    world.sim_options = ("--physics-engine", plugin, "-v", "4")
    ground = link("body", 1, geometry=box("60 60 0.1"), mu=1).replace(
        "</friction>", "<bullet><friction>1</friction><friction2>1</friction2></bullet>"
        "<torsional><coefficient>0</coefficient></torsional></friction>")
    world.model("ground", ground, pose="0 0 -0.05 0 0 0", static=True)
    world.models.append(model)
    world.bodies.append(dict(model="waffle_pi", link="base_footprint", mode="observe_twist"))
    for index, side in enumerate(("left", "right"), 1):
        world.joints.append(dict(model="waffle_pi", joint=f"wheel_{side}_joint", mode="force",
                                 target=wheel_profile(segments, index, step_s),
                                 feed_forward=True, d=math.degrees(damping),
                                 implicit_mass=WHEEL_INERTIA))
    return world


def measure(rows, route, substeps):
    digest = hashlib.sha256()
    trace = []
    height = []
    settle = HZ * substeps
    for step, wheels, (body,) in rows[settle - 1::substeps]:
        state = [*body[:8], *body[9:11], *body[12:], *wheels[0][:2], *wheels[1][:2]]
        if not all(map(math.isfinite, state)):
            raise ValueError(f"nonfinite state at physics step {step}")
        digest.update(struct.pack(f"<{len(state)}d", *state))
        w, x, y, z = body[3:7]
        yaw = math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))
        height.append(body[2])
        trace.append([body[0], body[1], yaw])
    initial = tuple(trace[0])
    c, s = math.cos(initial[2]), math.sin(initial[2])
    for sample in trace:
        x, y, yaw = (value - origin for value, origin in zip(sample, initial))
        sample[:] = [c * x + s * y, -s * x + c * y, math.atan2(math.sin(yaw), math.cos(yaw))]
    return {
        "state_sha256": digest.hexdigest(),
        "endpoint_xy_m": trace[-1][:2],
        "endpoint_error_mm": 1000 * math.dist(trace[-1][:2], ENDPOINTS[route]),
        "path_length_m": sum(math.dist(a[:2], b[:2]) for a, b in zip(trace, trace[1:])),
        "base_z_std_m": statistics.pstdev(height),
    }, trace


def verify_engine(output, engine):
    plain = re.sub(r"\x1b\[[0-9;]*m", "", output)
    library = f"libgz-physics-{ENGINES[engine]}-plugin.so"
    if not re.search(r"Loaded \[gz::physics::[^\]]+\] from library \[[^\]]*/" + re.escape(library) + r"\]", plain):
        raise RuntimeError(f"Gazebo did not report loading {library}")


def run_group(model, track, engine, route, damping, substeps, domains, repeats):
    world = make_world(model, track, engine, route, damping, substeps)
    group = dict(engine=engine, physics_plugin=ENGINES[engine], route=route,
                 damping_usd_per_degree=damping, substeps=substeps, step_s=world.dt, runs=[])
    for repeat in range(repeats):
        domain = next(domains)
        world.partition = f"tb3-132-{uuid4().hex}"
        run = dict(ros_domain_id=domain, gz_partition=world.partition)
        try:
            samples = world.run(extra_env={"ROS_DOMAIN_ID": str(domain),
                                           "ROS_AUTOMATIC_DISCOVERY_RANGE": "LOCALHOST"},
                                check_stdout=lambda output: verify_engine(output, engine))
            metrics, trace = measure(samples, route, substeps)
            run.update(status="completed", **metrics)
            if repeat == 0 and damping == 1:
                group["trace_xy_yaw"] = trace
        except (subprocess.SubprocessError, RuntimeError, ValueError, FileNotFoundError) as error:
            print(f"{engine} {route} D={damping} substeps={substeps}: {type(error).__name__}", flush=True)
            run.update(status="failed", failure_type=type(error).__name__)
        group["runs"].append(run)
    completed = [run for run in group["runs"] if run["status"] == "completed"]
    group["bit_identical"] = (len({run["state_sha256"] for run in completed}) == 1
                              if len(completed) == repeats and repeats > 1 else None)
    group["mean_endpoint_error_mm"] = (statistics.fmean(run["endpoint_error_mm"] for run in completed)
                                       if completed else None)
    group["max_endpoint_spread_mm"] = (1000 * max(math.dist(a["endpoint_xy_m"], b["endpoint_xy_m"])
                                                  for a, b in itertools.combinations(completed, 2))
                                       if len(completed) > 1 else None)
    return group


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--engine", choices=ENGINES, nargs="+", default=list(ENGINES))
    parser.add_argument("--route", choices=ROUTES, nargs="+", default=ROUTES)
    parser.add_argument("--damping", choices=DAMPINGS, type=float, nargs="+", default=DAMPINGS)
    parser.add_argument("--substeps", choices=SUBSTEPS, type=int, nargs="+", default=SUBSTEPS)
    parser.add_argument("--repeats", type=int, choices=(1, 2, 3), default=3)
    args = parser.parse_args(argv)
    path = model_path()
    if not path.is_file():
        parser.error(f"needs local models: {MODEL} under ISAAC_TEST_MODELS")
    model, track = load_model(path)
    first_domain = int(os.environ.get("ROS_DOMAIN_ID", "132"))
    if not 1 <= first_domain <= 232:
        parser.error("ROS_DOMAIN_ID must be between 1 and 232")
    domains = (1 + (first_domain - 1 + offset) % 232 for offset in itertools.count())
    groups = []
    for engine, route, damping, substeps in itertools.product(
            args.engine, args.route, args.damping, args.substeps):
        group = run_group(model, track, engine, route, damping, substeps, domains, args.repeats)
        groups.append(group)
        print(engine, route, damping, substeps, group["mean_endpoint_error_mm"], flush=True)
    version = gazebo_version()
    del version["physics_plugin"]
    result = dict(issue=132, versions=version, model=str(MODEL),
                  model_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  wheel_radius_m=RADIUS, wheel_track_m=track, command_hz=HZ, settle_s=1,
                  ros_discovery_range="LOCALHOST", velocity_drive_inertia_kg_m2=WHEEL_INERTIA,
                  schedule_ticks_left_right={route: schedule(route, track) for route in ROUTES},
                  law=dict(name="no-slip differential drive", endpoints_xy_m=ENDPOINTS,
                           trace_xy_yaw={route: ideal_trace(route, track) for route in ROUTES}),
                  error_definition="Euclidean XY distance from ideal endpoint in settled start frame",
                  repeatability="SHA-256 of float64 base pose and velocity and wheel position and velocity at 60 Hz",
                  references=REFERENCES, groups=groups)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n")
    return int(any(run["status"] != "completed" or
                   (group["damping_usd_per_degree"] == 1 and group["substeps"] == 10
                    and run["path_length_m"] < 0.5)
                   for group in groups for run in group["runs"]))


if __name__ == "__main__":
    raise SystemExit(main())
