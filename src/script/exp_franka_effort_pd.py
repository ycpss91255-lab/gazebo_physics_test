import argparse
import hashlib
import json
import math
import os
import signal
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
from random import SystemRandom
import xml.etree.ElementTree as ET
from uuid import uuid4

from common import visual
from common.probe import ROOT, World, profile
from common.schema import run_env

USD = "2bfd004928d4157ca2fdca3e79bcfb913b4008eef3ec16f839ad89314141976b"
INITIAL = (0.011999999973626089, -0.5700000299561582, 0, -2.810000069419046,
           0, 3.03699993125413, 0.741000005653492)
TARGET = (0.5, -0.57, 0, -2, 0, 3.037, 0.741)
KP = (20, 20, 20, 20, 2, 2, 0.5)
KD = (2, 2, 2, 2, 0.1, 0.1, 0.02)
TIMINGS = ((60, 10), (60, 1), (60, 40), (240, 10))
BULLET_CAP = 100.0
ENGINES = ("dartsim", "bullet-featherstone")


def load_model():
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser().resolve()
    usd = root / "nvidia/4.2/Isaac/Robots/Franka/franka.usd"
    sdf = root / "tmp/gazebo_physics_test-180/franka.sdf"
    if not usd.is_file() or not sdf.is_file():
        raise FileNotFoundError("needs local models (Isaac 4.2 Franka USD and converted SDF)")
    if hashlib.sha256(usd.read_bytes()).hexdigest() != USD:
        raise ValueError("unexpected Franka USD")
    model = ET.parse(sdf).find("model")
    for uri in model.iter("uri"):
        mesh = sdf.parent / uri.text
        if not mesh.is_file():
            raise FileNotFoundError("needs local models (Franka meshes)")
        uri.text = mesh.as_uri()
    limits = []
    for i in range(1, 8):
        axis = model.find(f"joint[@name='panda_joint{i}']/axis")
        if float(axis.findtext("dynamics/damping")) != 0:
            raise ValueError("expected zero passive damping")
        limits.append(tuple(float(axis.findtext("limit/" + key)) for key in ("lower", "upper")))
    return ET.tostring(model, encoding="unicode"), limits, hashlib.sha256(sdf.read_bytes()).hexdigest()


def scene(model, engine, hz, substeps, frames=None):
    world = World(1 / (hz * substeps), 10)
    world.sim_options = ("--physics-engine", f"gz-physics-{engine}-plugin")
    world.partition = f"franka-{uuid4().hex}"
    world.models.append(model)
    visual.solid(world, "ground", (0, 0, -0.05), (6, 6, 0.1), ".24 .33 .44 1")
    for i, (q, goal, k, d) in enumerate(zip(INITIAL, TARGET, KP, KD), 1):
        world.joints.append(dict(model="panda", joint=f"panda_joint{i}", mode="held_pd",
                                 target=profile(goal - q), k=k, d=d, hold_steps=substeps))
    if frames:
        frames.mkdir()
        visual.camera(world, frames, (1.2, -1.8, 1.15), (.23, 0, .32), (768, 432), .92, 60, stamped=True)
        world.camera_output = frames
    return world


def simulate(world, domain):
    env = dict(os.environ, GZ_PARTITION=world.partition, ROS_DOMAIN_ID=str(domain),
               ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
               GZ_SIM_SYSTEM_PLUGIN_PATH=os.getenv("PHYSICS_PROBE_BUILD", str(ROOT / "build")))
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        command = ["gz", "sim", "-s", "-r", "--iterations", str(world.steps), *world.sim_options]
        if world.camera_output:
            command.append("--headless-rendering")
        process = subprocess.run([*command, world.write(directory)], env=env, timeout=300,
                                 stderr=subprocess.PIPE, text=True)
        abort = process.returncode == -signal.SIGABRT and "verifyTransform(mT)" in process.stderr
        if not abort and process.returncode:
            print(process.stderr)
            process.check_returncode()
        with (directory / "samples").open() as stream:
            rows = [json.loads(line) for line in stream]
        if not abort and len(rows) != world.steps:
            raise RuntimeError(f"missing physics samples: {len(rows)}/{world.steps}")
        return rows, abort


def grade(engine, finite, peak, trace):
    if not finite:
        return "failed"
    if peak < BULLET_CAP:
        return "finite"
    if engine == "bullet-featherstone":
        return "saturated"
    if sum(row[8] >= BULLET_CAP for row in trace[-60:]) >= 30:
        return "sustained_runaway"
    return "speed_spike"


def summarize(rows, hz, substeps, limits, abort, engine):
    trace = []
    peak = excess = 0.0
    squared = [0.0] * 7
    finite = 0
    failure = None
    error = None
    previous = [(0, 0)] * 7
    for step, joints, _ in rows:
        if step != finite + 1 or len(joints) != 7:
            raise ValueError("incomplete probe sample")
        state = [value for joint in joints for value in joint]
        if None in state:
            raise ValueError("missing joint readback")
        flags = sorted({value for value in state if value in ("NaN", "Inf")})
        if flags:
            failure = dict(step=step, reason="+".join(flags))
            break
        if (step - 1) % substeps == 0:
            effort = [k * ((goal - q) - old[0]) - d * old[1]
                      for k, d, goal, q, old in zip(KP, KD, TARGET, INITIAL, previous)]
        if any(not math.isclose(j[2], u, abs_tol=1e-12) for j, u in zip(joints, effort)):
            raise ValueError(f"PD effort mismatch at step {step}")
        previous = joints
        position = [q + j[0] for q, j in zip(INITIAL, joints)]
        speed = max(abs(j[1]) for j in joints)
        peak = max(peak, speed)
        for joint, (low, high) in zip(joints, limits):
            excess = max(excess, low - joint[0], joint[0] - high)
        error = [goal - q for goal, q in zip(TARGET, position)]
        squared = [s + e * e for s, e in zip(squared, error)]
        finite += 1
        if step % (hz * substeps // 60) == 0:
            trace.append([round(x, 9) for x in (step / (hz * substeps), *position, speed, *effort)])
    if abort and not failure:
        failure = dict(step=finite + 1, reason="SIGABRT verifyTransform(mT)")
    planned = 10 * hz * substeps
    all_finite = finite == planned and failure is None
    verdict = grade(engine, all_finite, peak, trace)
    near_cap = 0
    if engine == "bullet-featherstone":
        near_cap = sum(row[8] >= BULLET_CAP - 0.001 for row in trace)
    return dict(planned_steps=planned, finite_steps=finite, finite=all_finite,
                verdict=verdict, near_cap_samples=near_cap,
                first_failure=failure, peak_speed_rad_s=peak, limit_excess_rad=excess,
                rms_error_rad=[math.sqrt(x / finite) for x in squared] if finite else None,
                final_error_rad=error, trace=trace)


def sweep(model, limits, frames, environment):
    runs = []
    domains = iter(SystemRandom().sample([i for i in range(1, 102) if i != 73], 2 * 3 * len(ENGINES) * len(TIMINGS)))
    environment["runs"] = []
    for engine in ENGINES:
        for hz, substeps in TIMINGS:
            for damping in (0, 1):
                if damping and all(r["verdict"] == "finite" for r in runs[-3:]):
                    break
                fixture = model
                if damping:
                    tree = ET.fromstring(model)
                    for field in tree.findall("joint/axis/dynamics/damping"):
                        field.text = str(damping)
                    fixture = ET.tostring(tree, encoding="unicode")
                for attempt in range(1, 4):
                    capture = engine == ENGINES[1] and (hz, substeps, damping, attempt) == (60, 10, 0, 1)
                    world = scene(fixture, engine, hz, substeps, frames if capture else None)
                    domain = next(domains)
                    environment["runs"].append(dict(ros_domain_id=domain, gz_partition=world.partition))
                    rows, abort = simulate(world, domain)
                    result = summarize(rows, hz, substeps, limits, abort, engine)
                    print(engine, hz, substeps, damping, attempt, result["finite_steps"],
                          result["peak_speed_rad_s"], result["verdict"], result["first_failure"], flush=True)
                    runs.append(dict(engine=engine, control_hz=hz, substeps=substeps, attempt=attempt,
                                     armature_kg_m2=0, passive_damping=damping, **result))
    return runs


def recording(frames):
    paths = sorted(frames.glob("*.ppm"), key=lambda p: int(p.stem))
    if len(paths) != 600 or any(abs(int(p.stem) / 1e9 - i / 60) > 0.005 for i, p in enumerate(paths)):
        raise ValueError("expected 600 stamped frames within 5 ms of the 60 Hz grid")
    return dict(engine=ENGINES[1], control_hz=60, substeps=10, attempt=1, passive_damping=0,
                frames=[dict(stamp_ns=int(p.stem), sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                        for p in paths])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    try:
        model, limits, digest = load_model()
    except FileNotFoundError as error:
        print(f"180-franka-effort-pd: {error}")
        return 0
    environment = run_env()
    environment["load_1m_before"] = os.getloadavg()[0]
    runs = sweep(model, limits, args.frames.resolve() if args.frames else None, environment)
    environment["load_1m_after"] = os.getloadavg()[0]
    measurements = dict(runs=runs)
    if args.frames:
        measurements["recording"] = recording(args.frames)
        log = Path.home() / ".gz/rendering/ogre2.log"
        environment["renderer"] = next(line.split("GL_RENDERER = ")[1] for line in log.read_text().splitlines()
                                       if "GL_RENDERER = " in line)
    params = dict(usd_sha256=USD, sdf_sha256=digest, duration_s=10, initial_rad=INITIAL, target_rad=TARGET,
                  kp=KP, kd=KD, bullet_speed_cap_rad_s=BULLET_CAP,
                  trace_fields=["time_s", "q1..7_rad", "max_abs_speed_rad_s", "effort1..7_nm"],
                  unavailable=dict(armature_kg_m2=0.1, timings_hz_substeps=TIMINGS,
                                   reason="No independent joint rotor inertia in SDF 1.10 or gz-physics 7"))
    result = dict(run_env=environment, params=params, measurements=measurements)
    args.out.write_text(json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
