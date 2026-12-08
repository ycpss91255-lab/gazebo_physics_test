"""Build and analyze the Gazebo round-one contact experiments."""

import math

from . import laws
from .l2 import L2_INERTIA_KG_M2, L2_MASS_KG, VELOCITY_RECIPE, carrier, ground, linear, payload, pose_errors, target
from .probe import World, box, profile, readback_m

DT = 0.001
CARRIER_HALF_LENGTH_M = 1
PAYLOAD_HALF_WIDTH_M = 0.1
CARRIER_TOP_M = 0.7
L2_PARAMS = dict(velocity_recipe=VELOCITY_RECIPE, carrier_mass_kg=L2_MASS_KG,
                 carrier_diagonal_inertia_kg_m2=L2_INERTIA_KG_M2)


def carry_world(cases, warmup, duration, dt=DT, damping=0):
    world = World(dt, warmup + duration)
    # Separate lanes share the same physics clock and avoid cross-lane contact.
    ground(world)
    for i, (recipe, mu, speed) in enumerate(cases):
        y = 4 * i
        plate, cube = f"plate_{i}", f"payload_{i}"
        carrier(world, plate, box("2 0.6 0.2"), (0, y, 0.6),
                linear(speed, warmup, duration), recipe, cube, mu)
        payload(world, cube, 0.2, 1, (0, y, 0.8), mu, damping=damping)
    return world


def carry_measure(cases, warmup, duration, dt=DT, damping=0):
    world = carry_world(cases, warmup, duration, dt, damping)
    rows = world.run()
    moving = rows[round(warmup / dt) - 1:]
    first, last = moving[0][2], moving[-1][2]
    results = []
    for i, (recipe, mu, speed) in enumerate(cases):
        plate, cube = 2 * i, 2 * i + 1
        plate_travel = last[plate][0] - first[plate][0]
        payload_travel = last[cube][0] - first[cube][0]
        result = dict(recipe=recipe, mu=mu, commanded_velocity_mps=speed,
                            payload_carried=last[cube][2] > 0.45, payload_final_z_m=last[cube][2],
                            plate_travel_m=plate_travel, payload_travel_m=payload_travel,
                            lag_m=plate_travel - payload_travel, predicted_slip_m=laws.slip(speed, mu))
        trace = carry_trace(moving, plate, dt)
        pitch = trace["max_abs_supported_pitch_deg"]
        result.update(travel_history=trace, max_abs_payload_pitch_deg=pitch,
                      max_abs_supported_pitch_deg=pitch, regime=laws.payload_regime(pitch))
        if recipe == "teleport":
            result.update(
                          payload_supported_displacement_m=trace["max_abs_payload_travel_with_full_footprint_m"])
        results.append(result)
    return results


def carry_trace(samples, plate_index, dt):
    """Track horizontal transfer on the top and the subsequent edge and fall events."""
    payload_index = plate_index + 1
    baseline = samples[0][2]
    checkpoints = {}
    peak_under_support = peak_full_footprint = peak_plate_speed = peak_pitch = supported_pitch = 0
    for step, _, bodies in samples:
        plate, cube = bodies[plate_index], bodies[payload_index]
        peak_plate_speed = max(peak_plate_speed, plate[7])
        sample = dict(time_s=step * dt, plate_travel_m=plate[0] - baseline[plate_index][0],
                      payload_travel_m=cube[0] - baseline[payload_index][0],
                      payload_z_m=cube[2], payload_speed_mps=cube[7],
                      plate_reports_payload_contact=bool(plate[8]),
                      payload_vx_mps=cube[9] if len(cube) > 9 else None,
                      payload_vz_mps=cube[10] if len(cube) > 10 else None,
                      payload_pitch_deg=math.degrees(math.atan2(
                          2 * (cube[3] * cube[5] - cube[6] * cube[4]),
                          1 - 2 * (cube[4]**2 + cube[5]**2))))
        peak_pitch = max(peak_pitch, abs(sample["payload_pitch_deg"]))
        if sample["plate_reports_payload_contact"]:
            checkpoints["last_top_contact"] = sample
        if plate[0] - cube[0] > CARRIER_HALF_LENGTH_M - PAYLOAD_HALF_WIDTH_M:
            checkpoints.setdefault("trailing_edge_overhang", sample)
        if "trailing_edge_overhang" not in checkpoints:
            peak_full_footprint = max(peak_full_footprint, abs(sample["payload_travel_m"]))
        if "first_below_top_support" not in checkpoints:
            supported_pitch = max(supported_pitch, abs(sample["payload_pitch_deg"]))
        if cube[2] < CARRIER_TOP_M + PAYLOAD_HALF_WIDTH_M - 0.01:
            checkpoints.setdefault("first_below_top_support", sample)
        if cube[2] < PAYLOAD_HALF_WIDTH_M + 0.005:
            checkpoints.setdefault("first_near_ground", sample)
        if sample["payload_vx_mps"] is not None and sample["payload_vx_mps"] < -0.01:
            checkpoints.setdefault("first_backward_velocity", sample)
        if ("first_below_top_support" not in checkpoints and abs(sample["payload_pitch_deg"]) < 1
                and sample["plate_reports_payload_contact"]):
            peak_under_support = max(peak_under_support, abs(sample["payload_travel_m"]))
    last_contact = checkpoints.get("last_top_contact")
    contact_loss = (last_contact if last_contact and not sample["plate_reports_payload_contact"]
                    else None)
    return dict(full_footprint_loss=checkpoints.get("trailing_edge_overhang"),
                top_contact_loss=contact_loss, first_fall=checkpoints.get("first_below_top_support"),
                final_excursion=sample, max_abs_supported_pitch_deg=supported_pitch,
                max_abs_supported_payload_travel_m=peak_under_support,
                max_abs_payload_travel_with_full_footprint_m=peak_full_footprint,
                plate_max_reported_speed_mps=peak_plate_speed, max_abs_payload_pitch_deg=peak_pitch,
                **checkpoints, end=sample)


teleport_history = carry_trace


def p0():
    cases = [(recipe, mu, speed) for recipe in ("velocity", "teleport")
             for mu in (0.2, 0.5) for speed in (0.5, 1.8)]
    points = carry_measure(cases, 1, 2)
    servo = carry_measure([("servo", mu, speed) for _, mu, speed in cases[:4]], 1, 2)
    for row in servo:
        predicted = row["plate_travel_m"] - row["predicted_slip_m"]
        row.update(predicted_payload_travel_m=predicted,
                   within_10pct=abs(row["payload_travel_m"] - predicted) <= .1 * predicted)
    for point in points:
        point["predicted_payload_travel_m"] = (
            0 if point["recipe"] == "teleport" else point["plate_travel_m"] - point["predicted_slip_m"]
        )
    data = dict(pairs=points, servo_control=servo)
    return dict(dt_s=DT, steps=3000, sim_time_s=3, warmup_s=1, **L2_PARAMS), data, [], []


def annotate_teleport(point):
    fraction = point["payload_travel_m"] / point["plate_travel_m"]
    supported = point.get("payload_supported_displacement_m")
    carried = (supported / point["plate_travel_m"] >= 0.05 if supported is not None
               else point["payload_carried"] and fraction >= 0.05)
    return {**point, "payload_travel_fraction": abs(fraction), "carried_by_teleport": carried}


def b218(isaac_matched=False):
    dt = 1/60 if isaac_matched else DT
    points, controls, thresholds, damped = [], [], [], []
    for mu in (0.2, 0.5, 1.0):
        predicted = laws.critical_speed(mu, 1.1)
        speeds = laws.carry_speeds(mu)
        if isaac_matched:
            velocities = (0.18, 0.6, 1.2, 1.8, 2.4, 3, 3.6, 4.5, 6, 12)
            velocity = carry_measure([("velocity", mu, v) for v in velocities], 1, 5, dt, damping=.05)
            teleport = []
        else:
            cases = ([("velocity", mu, v) for v in speeds]
                     + [("teleport", mu, v) for v in (0.6, 1.8)])
            lanes = carry_measure(cases, 1, 5)
            damped.extend(dict(row, payload_damping_per_s=.05)
                          for row in carry_measure(cases, 1, 5, damping=.05))
            velocity, teleport = lanes[:-2], lanes[-2:]
        points.extend(velocity)
        controls.extend(map(annotate_teleport, teleport))
        carried = max((p["commanded_velocity_mps"] for p in velocity if p["payload_carried"]), default=None)
        failed = min((p["commanded_velocity_mps"] for p in velocity if not p["payload_carried"]), default=None)
        bracket = laws.bracket_check(carried, failed, predicted)
        thresholds.append(dict(mu=mu, slide_law_applicable=mu < 1,
                               bracket_width_mps=failed - carried if failed is not None and carried is not None else None,
                               predicted_v_crit_mps=predicted, carried_max_v=carried,
                               failed_min_v=failed, bracket_contains_prediction_10pct=bracket["pass"]))
    boundaries = [p["carried_max_v"] for p in thresholds]
    monotonic = all(a is not None and b is not None and a < b for a, b in zip(boundaries, boundaries[1:]))
    return (dict(isaac_matched=isaac_matched, dt_s=dt, steps=round(6/dt), sim_time_s=6, warmup_s=1, half_length_m=1.1, **L2_PARAMS),
            dict(half_length_m=1.1, dt_s=dt, pairs=points, thresholds=thresholds,
                 damping_control=damped, payload_width_m=.2, payload_height_m=.2, mu_tip=1,
                 friction_monotonic=monotonic, teleport_control=controls), [], [])


def b220(isaac_matched=False):
    dt = 1/60 if isaac_matched else DT
    world = World(dt, 6 if isaac_matched else 8)
    ground(world)
    motion = linear(0.4, 1, 5)
    pairs = (("teleport", .2),) if isaac_matched else (
        ("velocity", 0), ("teleport", 0), ("velocity", .2), ("teleport", .2),
        ("nonstatic_teleport", .2), ("servo", .2))
    for i, (recipe, damping) in enumerate(pairs):
        plate, cube, y = f"plate_{i}", f"cube_{i}", 4 * i
        carrier(world, plate, box("0.1 1 0.6"), (0, y, 0.3), motion, recipe, cube)
        payload(world, cube, 0.3, 1, (1, y, 0.15), damping=damping)
    samples = world.run()
    lanes, verdicts = [], []
    for i, (recipe, damping) in enumerate(pairs):
        plate = [row[2][2 * i] for row in samples]
        cube = [row[2][2 * i + 1] for row in samples]
        errors = [pose_errors(p, (target(motion[0], step * dt), 4 * i, 0.3), 0)
                  for (step, _, _), p in zip(samples, plate)]
        contacts = [error[0] for error, p in zip(errors, plate) if p[8]]
        pos_error = max(p for p, a in errors)
        displacement = cube[-1][0] - 1
        expected = laws.push_distance(2, 1, 0.05, 0.15)
        speed = max(p[7] for p in cube)
        locks = max(math.hypot(p[1] - 4 * i, p[2] - 0.3) for p in plate)
        angle = max(a for p, a in errors)
        overlap = max(max(0, min(p[0]+.05, c[0]+.15) - max(p[0]-.05, c[0]-.15))
                      for p, c in zip(plate, cube))
        lanes.append(dict(recipe=recipe, payload_damping_per_s=damping,
                          normal_contact_impulse_Ns=sum(p[11] for p in plate) * dt,
                          max_geometric_overlap_m=overlap,
                          plate_max_pos_error_m=pos_error, plate_position_error_report=readback_m(pos_error), plate_lock_error_m=locks,
                          plate_max_angle_error_deg=angle,
                          plate_max_pos_error_during_contact_m=max(contacts, default=None),
                          contact_frames=len(contacts), cube=dict(start_x_m=1, final_x_m=cube[-1][0],
                              displacement_m=displacement, geometric_expected_m=expected,
                              peak_speed_mps=speed, final_z_m=cube[-1][2])))
        if recipe == "velocity" and damping == 0:
            verdicts.extend([laws.below("plate_lock_error", locks, 1e-6),
                             laws.below("plate_angle_error", angle, 1e-4)])
    data = dict(lanes=lanes[:2])
    if not isaac_matched:
        data.update(damping_control=lanes[2:4], nonstatic_teleport=lanes[4], servo_control=lanes[5])
    return (dict(isaac_matched=isaac_matched, dt_s=dt, steps=world.steps,
                 sim_time_s=world.steps*dt, **L2_PARAMS), data, verdicts, [])


def b215(isaac_matched=False):
    dt = 1/60 if isaac_matched else DT
    world = World(dt, 6)
    ground(world)
    omega = math.tau / 6
    motion = [profile(0, amplitude=0.5, omega=omega), profile(0, amplitude=0.3, omega=2 * omega),
              profile(0, amplitude=0.2, omega=omega), profile(0, speed=omega)]
    shapes = [("leaf_link", box("0.1 0.1 0.1"), 0.05),
              ("internal_link", box("0.4 0.1 0.1"), 0.05),
              ("base_link", box("0.6 0.6 0.2"), 0.1),
              ("odd_shape", "<cylinder><radius>0.15</radius><length>0.3</length></cylinder>", 0.15)]
    pairs = (("teleport", .5),) if isaac_matched else (
        ("velocity", 0), ("teleport", 0), ("velocity", .5), ("teleport", .5))
    for j, (recipe, damping) in enumerate(pairs):
        for i, (name, geometry, height) in enumerate(shapes):
            plate, cube = f"{name}_{j}", f"pusher_{i}_{j}"
            origin = (3 * i, 4 * j, 1)
            carrier(world, plate, geometry, origin, motion, recipe, cube)
            payload(world, cube, 0.12, 0.5, (origin[0], origin[1], 1 + height + 0.06),
                    damping=damping)
    rows = world.run()
    lanes = []
    for j, (recipe, damping) in enumerate(pairs):
        outcomes = []
        for i, (name, geometry, _) in enumerate(shapes):
            body_index = 2 * (j * len(shapes) + i)
            errors = []
            contacts = 0
            for step, _, bodies in rows:
                x, y, z, yaw = (target(command, step * dt) for command in motion)
                errors.append(pose_errors(bodies[body_index], (3 * i + x, 4 * j + y, 1 + z), yaw))
                contacts += bodies[body_index][8]
            pos, angle = map(max, zip(*errors))
            final_z = rows[-1][2][body_index + 1][2]
            outcomes.append(dict(name=name, geometry=geometry, max_position_error_m=pos,
                                 position_error_report=readback_m(pos),
                                 max_angle_error_deg=angle, contact_frames=contacts,
                                 pusher_carried=final_z > 0.5, pusher_final_z_m=final_z,
                                 zero_error=pos < 1e-6 and angle < 1e-4))
        lanes.append(dict(recipe=recipe, payload_damping_per_s=damping, shapes=outcomes))
    return (dict(isaac_matched=isaac_matched, dt_s=dt, steps=world.steps, sim_time_s=6, **L2_PARAMS),
            dict(lanes=lanes[:2], damping_control=lanes[2:],
                 all_zero_error=all(p["zero_error"] for lane in lanes for p in lane["shapes"])),
            [], [])
