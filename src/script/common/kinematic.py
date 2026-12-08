"""Build and analyze the Gazebo round-one contact experiments."""

import math

from . import laws
from .l2 import carrier, ground, linear, payload, pose_errors, target
from .probe import World, box, profile

DT = 0.001


def carry_world(cases, warmup, duration):
    world = World(DT, warmup + duration)
    # Every pair has its own world when its friction differs from other pairs.
    ground(world)
    for i, (recipe, mu, speed) in enumerate(cases):
        y = 4 * i
        plate, cube = f"plate_{i}", f"payload_{i}"
        carrier(world, plate, box("2 0.6 0.2"), (0, y, 0.6),
                linear(speed, warmup, duration), recipe, cube, mu)
        payload(world, cube, 0.2, 1, (0, y, 0.8), mu)
    return world


def carry_measure(cases, warmup, duration):
    world = carry_world(cases, warmup, duration)
    rows = world.run()
    first, last = rows[round(warmup / DT) - 1][2], rows[-1][2]
    results = []
    for i, (recipe, mu, speed) in enumerate(cases):
        plate, cube = 2 * i, 2 * i + 1
        plate_travel = last[plate][0] - first[plate][0]
        payload_travel = last[cube][0] - first[cube][0]
        results.append(dict(recipe=recipe, mu=mu, commanded_velocity_mps=speed,
                            payload_carried=last[cube][2] > 0.45, payload_final_z_m=last[cube][2],
                            plate_travel_m=plate_travel, payload_travel_m=payload_travel,
                            lag_m=plate_travel - payload_travel, predicted_slip_m=laws.slip(speed, mu)))
    return results


def p0():
    cases = [(recipe, mu, speed) for recipe in ("velocity", "teleport", "overwrite")
             for mu in (0.2, 0.5) for speed in (0.5, 1.8)]
    points = carry_measure(cases, 1, 2)
    verdicts = []
    for point in points:
        label = f"{point['recipe']}_{point['mu']}_{point['commanded_velocity_mps']}"
        if point["recipe"] == "teleport":
            result = laws.teleport_check(point["payload_travel_m"], point["plate_travel_m"])
        else:
            expected = point["plate_travel_m"] - point["predicted_slip_m"]
            point["predicted_payload_travel_m"] = expected
            result = laws.near("payload_travel", point["payload_travel_m"], expected, 0.10)
        verdicts.append({**result, "id": f"{result['id']}_{label}"})
    return dict(dt_s=DT, steps=3000, sim_time_s=3, warmup_s=1), dict(pairs=points), verdicts, []


def b218():
    points, controls, thresholds, verdicts = [], [], [], []
    for mu in (0.2, 0.5, 1.0):
        predicted = laws.critical_speed(mu, 1.1)
        speeds = sorted({0.18, 0.6, 1.2, 1.8, 2.4, 3.0, 3.6, 4.5, 6.0, 12.0,
                         *(round(predicted * factor, 9) for factor in (0.85, 0.9, 0.95, 1, 1.05, 1.1))})
        lanes = carry_measure([("velocity", mu, v) for v in speeds]
                              + [("teleport", mu, v) for v in (0.6, 1.8)], 1, 5)
        velocity, teleport = lanes[:-2], lanes[-2:]
        points.extend(velocity)
        controls.extend(teleport)
        carried = max((p["commanded_velocity_mps"] for p in velocity if p["payload_carried"]), default=None)
        failed = min((p["commanded_velocity_mps"] for p in velocity if not p["payload_carried"]), default=None)
        bracket = laws.bracket_check(carried, failed, predicted)
        thresholds.append(dict(mu=mu, predicted_v_crit_mps=predicted, carried_max_v=carried,
                               failed_min_v=failed, bracket_contains_prediction_10pct=bracket["pass"]))
        verdicts.append({**bracket, "id": f"critical_speed_mu_{mu}"})
        for p in velocity:
            if p["payload_carried"] and p["lag_m"] >= 0.05:
                verdicts.append(laws.near(f"slip_mu_{mu}_v_{p['commanded_velocity_mps']}",
                                          p["lag_m"], p["predicted_slip_m"], 0.10))
        for p in teleport:
            verdict = laws.teleport_check(p["payload_travel_m"], p["plate_travel_m"])
            p["carried_by_teleport"] = not verdict["pass"]
            verdicts.append({**verdict, "id": f"teleport_mu_{mu}_v_{p['commanded_velocity_mps']}"})
    boundaries = [p["carried_max_v"] for p in thresholds]
    monotonic = all(a is not None and b is not None and a < b for a, b in zip(boundaries, boundaries[1:]))
    verdicts.append(laws.verdict("friction_monotonic", True, monotonic, "strictly increasing", monotonic))
    return (dict(dt_s=DT, steps=6000, sim_time_s=6, warmup_s=1, half_length_m=1.1),
            dict(half_length_m=1.1, dt_s=DT, pairs=points, thresholds=thresholds,
                 friction_monotonic=monotonic, teleport_control=controls), verdicts, [])


def b220():
    world = World(DT, 8)
    ground(world)
    motion = linear(0.4, 1, 5)
    recipes = ("velocity", "teleport")
    for i, recipe in enumerate(recipes):
        plate, cube, y = f"plate_{i}", f"cube_{i}", 4 * i
        carrier(world, plate, box("0.1 1 0.6"), (0, y, 0.3), motion, recipe, cube)
        payload(world, cube, 0.3, 1, (1, y, 0.15))
    samples = world.run()
    lanes, verdicts = [], []
    for i, recipe in enumerate(recipes):
        plate = [row[2][2 * i] for row in samples]
        cube = [row[2][2 * i + 1] for row in samples]
        errors = [pose_errors(p, (target(motion[0], step * DT), 4 * i, 0.3), 0)
                  for (step, _, _), p in zip(samples, plate)]
        contacts = [error[0] for error, p in zip(errors, plate) if p[8]]
        pos_error = max(p for p, a in errors)
        displacement = cube[-1][0] - 1
        expected = laws.push_distance(2, 1, 0.05, 0.15)
        speed = max(p[7] for p in cube)
        locks = max(math.hypot(p[1] - 4 * i, p[2] - 0.3) for p in plate)
        angle = max(a for p, a in errors)
        lanes.append(dict(recipe=recipe, plate_max_pos_error_m=pos_error, plate_lock_error_m=locks,
                          plate_max_angle_error_deg=angle,
                          plate_max_pos_error_during_contact_m=max(contacts, default=None),
                          contact_frames=len(contacts), cube=dict(start_x_m=1, final_x_m=cube[-1][0],
                              displacement_m=displacement, geometric_expected_m=expected,
                              peak_speed_mps=speed, final_z_m=cube[-1][2])))
        verdicts.extend([laws.below(f"{recipe}_plate_error", pos_error, 1e-6),
                         laws.above(f"{recipe}_contact_frames", len(contacts), 0),
                         laws.band(f"{recipe}_cube_z", cube[-1][2], 0.145, 0.155)])
        if recipe == "velocity":
            verdicts.extend([laws.band("cube_displacement", displacement, expected - 0.02, expected + 0.02),
                             laws.band("cube_peak_speed", speed, 0.36, 0.48),
                             laws.below("plate_lock_error", locks, 1e-6),
                             laws.below("plate_angle_error", angle, 1e-4)])
    return dict(dt_s=DT, steps=8000, sim_time_s=8), dict(lanes=lanes), verdicts, []


def b215():
    world = World(DT, 6)
    ground(world)
    omega = math.tau / 6
    motion = [profile(0, amplitude=0.5, omega=omega), profile(0, amplitude=0.3, omega=2 * omega),
              profile(0, amplitude=0.2, omega=omega), profile(0, speed=omega)]
    shapes = [("leaf_link", box("0.1 0.1 0.1"), 0.05),
              ("internal_link", box("0.4 0.1 0.1"), 0.05),
              ("base_link", box("0.6 0.6 0.2"), 0.1),
              ("odd_shape", "<cylinder><radius>0.15</radius><length>0.3</length></cylinder>", 0.15)]
    recipes = ("velocity", "teleport", "overwrite")
    for j, recipe in enumerate(recipes):
        for i, (name, geometry, height) in enumerate(shapes):
            plate, cube = f"{name}_{j}", f"pusher_{i}_{j}"
            origin = (3 * i, 4 * j, 1)
            carrier(world, plate, geometry, origin, motion, recipe, cube)
            payload(world, cube, 0.12, 0.5, (origin[0], origin[1], 1 + height + 0.06))
    rows = world.run()
    lanes, verdicts = [], []
    for j, recipe in enumerate(recipes):
        outcomes = []
        for i, (name, geometry, _) in enumerate(shapes):
            body_index = 2 * (j * len(shapes) + i)
            errors = []
            contacts = 0
            for step, _, bodies in rows:
                x, y, z, yaw = (target(command, step * DT) for command in motion)
                errors.append(pose_errors(bodies[body_index], (3 * i + x, 4 * j + y, 1 + z), yaw))
                contacts += bodies[body_index][8]
            pos, angle = map(max, zip(*errors))
            final_z = rows[-1][2][body_index + 1][2]
            verdict = laws.pose_check(pos, angle, contacts)
            outcomes.append(dict(name=name, geometry=geometry, max_position_error_m=pos,
                                 max_angle_error_deg=angle, contact_frames=contacts,
                                 pusher_carried=final_z > 0.5, pusher_final_z_m=final_z,
                                 zero_error=pos < 1e-6 and angle < 1e-4))
            if recipe == "overwrite":
                verdicts.append(laws.unavailable(f"overwrite_{name}", "G2 diagnostic cross-check"))
            else:
                verdicts.append({**verdict, "id": f"{recipe}_{name}"})
        lanes.append(dict(recipe=recipe, shapes=outcomes))
    return (dict(dt_s=DT, steps=6000, sim_time_s=6),
            dict(lanes=lanes[:2], g2_cross_check=lanes[2],
                 all_zero_error=all(p["zero_error"] for lane in lanes[:2] for p in lane["shapes"])),
            verdicts, [])
