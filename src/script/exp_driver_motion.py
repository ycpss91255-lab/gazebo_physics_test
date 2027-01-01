import argparse
import hashlib
import math
import os
from pathlib import Path
from uuid import uuid4

from common import laws, schema
from common.drive import critical, fixture, tracking_fixture
from common.probe import World, profile
from common.visual import camera, material, solid
from exp_tb3_open_loop import ENGINES, verify_engine

GAINS = (500, 5000, 50000)
DT = .0001
STEP_END = 30000
SINE_START = 35000


def velocity_world():
    world = World(1/60, 185/60)
    world.record_clock = True
    world.real_time_factor = 1
    for name in ("left", "right"):
        fixture(world, name, 0, 0, profile(0, start=5/60, speed=10), angular=True,
                mass=1, lower=-100, upper=100)
        world.joints[-1]["mode"] = "velocity"
    return world


def velocity_metrics(samples):
    sim, wall, left, lv, right, rv = zip(*samples)
    updates = len(sim) - 1
    sim_hz = updates / (sim[-1] - sim[0]) if sim[-1] > sim[0] else 0
    wall_hz = updates / (wall[-1] - wall[0]) if wall[-1] > wall[0] else 0
    monotonic = all(b > a for a, b in zip(sim, sim[1:]))
    travel = [sum(math.remainder(b - a, math.tau) for a, b in zip(q, q[1:]))
              for q in (left, right)]
    speed_error = max(abs(x - 10) for v in (lv, rv) for x in v[1:])
    return dict(max_error_radps=speed_error, speed_ok=speed_error <= .2, updates=updates, sim_hz=sim_hz, wall_hz=wall_hz, monotonic=monotonic,
                clock_ok=updates == 180 and monotonic and 51 <= sim_hz <= 69 and 0 < wall_hz < 69,
                travel_rad=travel, delivered=all(x > 1 for x in travel),
                finite=all(math.isfinite(x) for row in samples for x in row),
                final_radps=[lv[-1], rv[-1]])


def tracking_world(frames):
    world = World(DT, 7.5)
    for k in GAINS:
        tracking_fixture(world, f"arm_{k}", k, critical(k, .1))
    if frames:
        frames.mkdir(parents=True)
        camera(world, frames, (0, 3.65, 1), (0, 4, .2), (800, 450), .79, 60, stamped=True)
        world.camera_output = frames.resolve()
        world.models[1] = material(world.models[1], ".02 .45 .8 1")
        solid(world, "backdrop", (0, 4, 0), (2, 2, .02), ".12 .16 .23 1")
        solid(world, "pivot", (0, 4, .26), (.026, .026, .01), "1 .68 .08 1")
    return world


def targets():
    return ([.5] * STEP_END + [0.] * (SINE_START - STEP_END)
            + [.5 * math.sin(math.pi * i * DT) for i in range(40000)])


def rms(q, commands):
    errors = [a - b for a, b in zip(q[SINE_START:], commands[SINE_START:], strict=True)]
    return 1000 * math.sqrt(math.fsum(x*x for x in errors) / len(errors))


def tracking_metrics(samples, commands):
    q, v = zip(*(sample[:2] for sample in samples))
    last = max((i for i, x in enumerate(q[:STEP_END]) if abs(x - .5) > .01), default=-1)
    trace = [[i + 1, commands[i], 0, q[i], v[i]] for i in range(len(q))
             if i < 1000 or i % 100 == 99]
    finite = all(math.isfinite(x) for values in (q, v) for x in values)
    peak = max(map(abs, q))
    return dict(finite=finite, diverged=not finite or peak > math.pi + .01,
                settle_s=(last+2)*DT if last < STEP_END-1 else None,
                settled_rad=q[STEP_END-1], settled_radps=v[STEP_END-1],
                reseated_rad=q[SINE_START-1], peak_rad=peak, peak_radps=max(map(abs, v)),
                sine_rms_mrad=rms(q, commands), trace=trace)


def verdicts(lanes, predictions):
    checks, comparisons = [], []
    for engine, lane in lanes.items():
        velocity = lane["velocity"]
        for key in ("finite", "delivered", "speed_ok", "clock_ok"):
            checks.append({"id": f"{engine}_velocity_{key}", "pass": velocity[key]})
        for point, predicted in zip(lane["tracking"], predictions, strict=True):
            label = f"{engine}_{point['k']}"
            observed = point["sine_rms_mrad"]
            comparisons.append({"id": f"{label}_ode_rms_mrad", "predicted": predicted,
                                "observed": observed, "tolerance": "rel 0.1",
                                "pass": abs(observed - predicted) <= .1 * predicted})
            stable = point["finite"] and not point["diverged"]
            settled = (point["settle_s"] is not None and point["settle_s"] <= 2.5
                       and abs(point["reseated_rad"]) <= .01)
            checks.extend([{"id": f"{label}_bounded_finite", "pass": stable},
                           {"id": f"{label}_settled", "pass": settled}])
    return comparisons, checks


def run(world, engine, domain, environments):
    world.partition = f"motion-{uuid4().hex}"
    world.sim_options = ("--physics-engine", f"gz-physics-{ENGINES[engine]}-plugin", "-v", "4")
    environments.append(dict(engine=engine, steps=world.steps, ros_domain_id=domain,
                             gz_partition=world.partition))
    return world.run(env=dict(os.environ, ROS_DOMAIN_ID=str(domain)),
                     headless_rendering=bool(world.camera_output),
                     check_stdout=lambda output: verify_engine(output, engine))


def frame_proof(frames, rows):
    stamps = sorted(int(p.stem) for p in frames.glob("*.ppm") if 3500000000 <= int(p.stem) < 7500000000)
    if len(stamps) != 240 or any(abs(t - (3.5 + i/60)*1e9) > 100000 for i, t in enumerate(stamps)):
        raise RuntimeError("Expected 240 consecutive 60 Hz camera stamps within one physics step")
    return [dict(stamp_ns=t, position_rad=rows[round(t/100000)-1][1][1][0],
                 sha256=hashlib.sha256((frames / f"{t}.ppm").read_bytes()).hexdigest())
            for t in stamps]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    first = int(os.environ["ROS_DOMAIN_ID"])
    if first < 1 or first > 229 or first == 73 or os.environ.get("ROS_AUTOMATIC_DISCOVERY_RANGE") != "LOCALHOST":
        parser.error("Use an isolated nonzero domain other than 73 and LOCALHOST discovery")
    domains = (n for n in range(first, first + 5) if n != 73)
    params = dict(dt_s=DT, steps=75000, inertia_kg_m2=.1, stiffness=list(GAINS),
                  target_velocity_radps=0, step_rad=.5, step_s=3, reseat_s=.5,
                  amplitude_rad=.5, frequency_hz=.5, sine_s=4,
                  tracking_columns=["tick", "target_rad", "target_radps", "q_rad", "v_radps"],
                  velocity_control=dict(hz=60, warmup=5, updates=180, command_radps=10,
                      columns=["sim_s", "wall_s", "left_rad", "left_radps", "right_rad", "right_radps"]))
    commands = targets()
    predictions = [rms(laws.ode_response(commands, .1, k, critical(k, .1), DT), commands) for k in GAINS]
    lanes, environments = {}, []
    load = os.getloadavg()[0]
    for engine in ENGINES:
        frames = args.frames if engine == "dart" else None
        rows = run(tracking_world(frames), engine, next(domains), environments)
        sweep = [dict(k=k, damping=critical(k, .1),
                      **tracking_metrics([row[1][j] for row in rows], commands))
                 for j, k in enumerate(GAINS)]
        if frames:
            proof = frame_proof(frames, rows)
        del rows
        rows = run(velocity_world(), engine, next(domains), environments)
        trace = [[sim, wall, *joints[0][:2], *joints[1][:2]] for _, joints, _, sim, wall in rows[4:]]
        lanes[engine] = dict(tracking=sweep, velocity=dict(trace=trace, **velocity_metrics(trace)))
    comparisons, checks = verdicts(lanes, predictions)
    result = schema.gazebo_result("driver-motion", "exp_driver_motion", params, dict(lanes=lanes),
                                  comparisons, checks=checks)
    result["engine_version"]["physics_plugin"] = ENGINES
    result["run_env"].update(worlds=environments, load_1m=[load, os.getloadavg()[0]])
    if args.frames:
        result["artifacts"]["dart_5000_sine"] = proof
    schema.write(args.out, result)
    return int(not result["pass"])


if __name__ == "__main__":
    raise SystemExit(main())
