"""Finite-drive pushing and frictional delivery on a world-prismatic slider."""
import math
from statistics import mean

from . import laws
from .l2 import ground, payload, target
from .probe import UnstableDrive, World, box, joint, link, profile

STIFFNESSES = (1e4, 1e5, 1e6, 1e7)
SPEED = 0.4
ACCELERATION = 0.75
WARMUP = 1


def command_time(step, dt, isaac_matched):
    """Match the reference's zero-based command to the post-step observation."""
    return (step - int(isaac_matched)) * dt


def triangular(time):
    time = min(max(time, 0), 5)
    if time <= 2.5:
        return ACCELERATION * time**2 / 2, ACCELERATION * time
    remaining = 5 - time
    return 4.6875 - ACCELERATION * remaining**2 / 2, ACCELERATION * remaining


def motion(push):
    if push:
        return profile(0, start=WARMUP, speed=SPEED, duration=5)
    return profile(0, start=WARMUP, acceleration=ACCELERATION, end=3.5,
                   next=profile(2.34375, start=3.5, speed=1.875,
                                acceleration=-ACCELERATION, duration=2.5))


def setup(k, mode, isaac_matched=False, lanes=("noFF", "FF"), matched_drive=None, *, dt=None):
    push = mode == "push"
    if dt is None:
        dt = 1/60 if isaac_matched else round(min(.001, .1 / math.sqrt(k)), 9)
    world = World(dt, 8, matched_drive=matched_drive)
    ground(world)
    command = motion(push)
    damping = 2 * math.sqrt(k)
    cube_damping = .2 if isaac_matched and push else 0
    points = []
    for lane in lanes:
        for with_cube in ((True, False) if push else (True,)):
            index = len(points)
            y = 4 * index
            plate, cube = f"plate_{index}", f"cube_{index}"
            z, dimensions = (.32, "0.1 1 0.6") if push else (.6, "2 0.6 0.2")
            world.model(plate, link("body", 1, geometry=box(dimensions), gravity=False, bits=2)
                        + joint("slide", "world", "body", "1 0 0"), f"0 {y} {z} 0 0 0")
            world.bodies.append(dict(model=plate, **({"partner": cube} if with_cube else {})))
            world.joints.append(dict(model=plate, joint="slide", mode="force", target=command,
                                     k=k, d=damping, feed_forward=lane == "FF",
                                     implicit_mass=1 if isaac_matched else 0))
            points.append((lane, with_cube, len(world.bodies) - 1))
            if with_cube:
                payload(world, cube, .3 if push else .2, 1,
                        (1, y, .15) if push else (0, y, .8), damping=cube_damping)
    return world, command, points


def push_points(samples, commands, points, k, dt, start):
    results = []
    for contact, control in zip(points[::2], points[1::2]):
        lane, _, index = contact
        plate = [row[2][index] for row in samples]
        cube = [row[2][index + 1] for row in samples]
        contacts = [i for i, body in enumerate(plate) if body[8]]
        first = next((i for i in contacts if samples[i][0] * dt >= start), len(samples))
        end = round((start + 5) / dt)
        window = slice(min(first + round(.5 / dt), end - 1), end)
        load_lag = [1000 * (cmd - body[0]) for cmd, body in zip(commands, plate)]
        free_lag = [1000 * (cmd - row[2][control[2]][0]) for cmd, row in zip(commands, samples)]
        loaded, free = mean(load_lag[window]), mean(free_lag[window])
        results.append(dict(stiffness=k, damping=2 * math.sqrt(k), dt_s=dt, drive_lane=lane,
                            stable=max(map(abs, load_lag + free_lag)) < 10000,
                            control=dict(steady_lag_mm=free, max_lag_mm=max(map(abs, free_lag)),
                                         predicted_lag_mm=2000 * SPEED / math.sqrt(k) if lane == "noFF" else 0),
                            cube=dict(steady_lag_mm=loaded, max_lag_mm=max(map(abs, load_lag)),
                                      max_contact_lag_mm=max((abs(load_lag[i]) for i in contacts), default=0),
                                      settle_lag_mm=mean(map(abs, load_lag[end:])) if end < len(load_lag) else None,
                                      contact_backoff_mm=loaded-free, predicted_backoff_mm=500 * laws.G / k,
                                      contact_frames=len(contacts), displacement_m=cube[-1][0]-1,
                                      peak_speed_mps=max(body[7] for body in cube), final_z_m=cube[-1][2])))
    return results


def carry_points(samples, commands, points, k, dt, isaac_matched, *, subdivide_reference=False):
    results = []
    baseline = round(WARMUP/dt)-1 if isaac_matched else 0
    settle = round((WARMUP+5)/dt)
    for joint_index, (lane, _, index) in enumerate(points):
        plate, cube = ([row[2][index + offset] for row in samples] for offset in (0, 1))
        positions = [joints[joint_index][0] for _, joints, _ in samples]
        errors = [1000 * abs(cmd - position) for cmd, position in zip(commands, positions)]
        # In error coordinates the ODE forcing is m*a + d*v for noFF
        # and m*a for FF. Integrating that forcing avoids a fictitious
        # half-step lag from holding the sampled absolute ramp target.
        targets = []
        for tick, _, _ in samples:
            time = (tick - .5) * dt - WARMUP
            _, velocity = triangular(time)
            acceleration = ACCELERATION if 0 < time < 2.5 else -ACCELERATION if 2.5 <= time < 5 else 0
            targets.append((2 * acceleration + (2 * math.sqrt(k) * velocity if lane == "noFF" else 0)) / k)
        subdivisions = max(1, math.ceil(dt * math.sqrt(k) / 10)) if subdivide_reference else 1
        reference_dt = dt / subdivisions
        reference = []
        if subdivide_reference or reference_dt * math.sqrt(k) < 10:
            held_targets = (force for force in targets for _ in range(subdivisions))
            reference = laws.ode_response(held_targets, 2, k, 2 * math.sqrt(k), reference_dt)
        peak = max((1000 * abs(error) for error in reference), default=None)
        peak_index = max(range(len(errors)), key=errors.__getitem__)
        start, end = round(1.75 / dt), round(3 / dt)
        travel = positions[-1] - positions[baseline]
        delivered = cube[-1][0] - cube[baseline][0]
        lag = 1000 * (travel - delivered)
        riding = cube[-1][2] > .45
        results.append(dict(stiffness=k, damping=2 * math.sqrt(k), dt_s=dt, drive_lane=lane,
                            solver_health="unstable" if max(errors) > 10000 else "ok",
                            carrier=dict(travel_m=travel, err_max_mm=max(errors),
                                         err_plateau_mean_mm=mean(errors[start:end]),
                                         err_settle_mm=mean(errors[settle:]) if isaac_matched else errors[-1],
                                         err_ref_max_mm=peak, err_peak_time_s=samples[peak_index][0]*dt),
                            payload=dict(travel_m=delivered, lag_mm=lag, final_z_m=cube[-1][2],
                                         riding=riding, delivery_ok=riding and abs(lag) < 1)))
    return results


def measure(mode, isaac_matched=False, matched_drive=None):
    all_points, failures = [], []
    for k in STIFFNESSES:
        lanes = ("noFF", "FF")
        world, command, points = setup(k, mode, isaac_matched, lanes, matched_drive)
        try:
            samples = world.run()
        except UnstableDrive as failure:
            if matched_drive != "explicit-pd":
                raise
            failures.append(dict(stiffness=k, solver_health="unstable", reason=str(failure)))
            continue
        commands = [target(command, command_time(step, world.dt, isaac_matched)) for step, _, _ in samples]
        if mode == "push":
            all_points.extend(push_points(samples, commands, points, k, world.dt, WARMUP))
        else:
            all_points.extend(carry_points(samples, commands, points, k, world.dt, isaac_matched))
    data = dict(points=all_points)
    if failures:
        data["solver_failures"] = failures
    if mode == "push":
        slopes = {}
        for lane in ("noFF", "FF"):
            backoff = [p["cube"]["contact_backoff_mm"] for p in all_points if p["drive_lane"] == lane]
            slopes[lane] = laws.slope(STIFFNESSES, backoff) if len(backoff) == 4 and min(backoff) > 0 else None
        data["backoff_loglog_slope"] = slopes
    return dict(warmup_s=WARMUP, sweep_s=5, settle_s=2, slider_mass_kg=1, cube_mass_kg=1,
                speed_mps=SPEED, acceleration_mps2=ACCELERATION, mu=.5, cube_damping_N_s_per_m=.2 if isaac_matched and mode == "push" else 0,
                isaac_matched=isaac_matched), data, [], []
