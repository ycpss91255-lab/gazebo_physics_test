"""Construct SI-gain joint drives and measure their Gazebo response."""

import math
import os
from statistics import mean
from tempfile import TemporaryDirectory
from pathlib import Path
import json

from . import laws
from .probe import World, box, joint, link, profile


def critical(stiffness, inertia):
    return 2 * math.sqrt(stiffness * inertia)


def drive(model, name, k, d, target, *, load=0, effort=1e9):
    return dict(model=model, joint=name, k=k, d=d, target=target, mode="force",
                load=load, effort=effort, target_velocity=0)


def fixture(world, name, k, d, target, *, mass=10, angular=False, load=0,
            lower=-1, upper=1, effort=1e9, velocity=1e9, implicit_mass=0):
    content = link("base", 1, inertia=0.01)
    content += joint("mount", "world", "base", kind="fixed")
    content += link("arm", mass, pose="0 0 0.2 0 0 0",
                    geometry=box("0.4 0.1 0.1") if angular else "", gravity=not angular and load == 0)
    content += joint("drive", "base", "arm", kind="revolute" if angular else "prismatic",
                     lower=lower, upper=upper, effort=effort, velocity=velocity)
    world.model(name, content, f"0 {4 * len(world.models)} 0 0 0 0")
    world.joints.append(dict(drive(name, "drive", k, d, target, load=load, effort=effort),
                             implicit_mass=implicit_mass))


def columns(rows):
    return list(zip(*(row[1] for row in rows)))


def a212(isaac_matched=False, matched_drive=None):
    stiffnesses = [5000, 10000, 100000, 500000, 1000000]
    points, controls = [], []
    factors = (0.25, 0.5, 1, 2)
    for k in stiffnesses:
        dt = 1/60 if isaac_matched else min(0.001, 0.1 * math.sqrt(10 / k))
        world = World(dt, 10, matched_drive=matched_drive)
        damping = critical(k, 10)
        test_factors = factors if k == stiffnesses[-1] else (1,)
        for index, factor in enumerate(test_factors):
            fixture(world, f"lift_{index}", k, damping * factor, profile(0.3), velocity=10 if isaac_matched else 1e9,
                    implicit_mass=10 if isaac_matched else 0)
        rows = world.run()
        for factor, samples in zip(test_factors, columns(rows)):
            q = [row[0] for row in samples]
            trace = [dict(time_s=row[0] * dt, position_m=position)
                     for row, position in zip(rows, q)]
            droop = (0.3 - q[-1]) * 1000
            window = q[-round(1 / dt):]
            drift = (max(window) - min(window)) * 1000
            health = "unstable" if drift > 1 else "ok"
            if k == stiffnesses[-1]:
                controls.append(dict(damping_factor=factor, damping=factor * damping, droop_mm=droop,
                                     drift_mm=drift, solver_health=health, trace=trace))
            if factor == 1:
                predicted = laws.sag_mm(10, k)
                points.append(dict(stiffness_N_per_m=k, damping_Ns_per_m=damping, dt_s=dt,
                                   steps=world.steps, settled_position_m=q[-1], droop_mm=droop,
                                   predicted_mm=predicted, drift_mm=drift, solver_health=health, trace=trace))
    droops = [p["droop_mm"] for p in points]
    slope = laws.slope(stiffnesses, droops) if min(droops) > 0 else None
    spread = max(p["droop_mm"] for p in controls) - min(p["droop_mm"] for p in controls)
    predicted = laws.sag_mm(10, stiffnesses[-1])
    independent = spread <= 0.01 * predicted
    largest_stable = max((p["stiffness_N_per_m"] for p in points if p["drift_mm"] <= .001
                          and abs(p["droop_mm"] - p["predicted_mm"]) <= .02 * p["predicted_mm"]), default=None)
    domain = os.environ.get("ROS_DOMAIN_ID")
    isolation = {"ros_domain_id": int(domain)} if domain else {}
    return (dict(isaac_matched=isaac_matched, mass_kg=10, target_m=0.3, sim_time_s=10, target_velocity_mps=0,
                 **isolation,
                 largest_stable_stiffness_N_per_m=largest_stable),
            dict(points=points, loglog_slope=slope,
                 damping_control=dict(fixed_stiffness=stiffnesses[-1], predicted_mm=predicted,
                     solver_health="unstable" if any(p["solver_health"] == "unstable" for p in controls) else "ok",
                     points=controls, droop_spread_mm=spread,
                     verdict="droop_is_stiffness_property" if independent else "droop_depends_on_damping")),
            [], [])


def a227(isaac_matched=False, matched_drive=None):
    dt, k = (1/60 if isaac_matched else 0.001), 5000
    settle = round((800 / 60) / dt)
    coupling = round((1100 / 60) / dt)
    start = settle * dt
    world = World(dt, (settle + coupling) * dt, matched_drive=matched_drive)
    content = link("base", 1, inertia=0.01) + joint("mount", "world", "base", kind="fixed")
    supported = laws.supported_masses([5, 5, 5])
    parent = "base"
    for i, mass in enumerate(supported):
        name, child = f"joint_{i}", f"link_{i}"
        content += link(child, 5, pose=f"0 0 {(i + 1) * 0.2} 0 0 0")
        content += joint(name, parent, child, lower=-1, upper=2)
        command = profile(0, start=start, step=0.5) if i == 0 else profile(0)
        world.joints.append(dict(drive("stack", name, k, critical(k, mass), command),
                                 implicit_mass=mass if isaac_matched else 0))
        parent = child
    world.model("stack", content)
    drift_rows, held = [], []
    for i, (mass, values) in enumerate(zip(supported, columns(world.run()))):
        q = [row[0] for row in values]
        rest, after = q[settle - 1], q[settle:]
        predicted = laws.sag_mm(mass, k)
        drift_window = q[settle - round(1/dt):settle]
        drift = (max(drift_window) - min(drift_window)) * 1000
        drift_rows.append(dict(joint=f"joint_{i}", supported_mass_kg=mass, settled_position_m=rest,
                               sag_mm=-rest * 1000, predicted_mm=predicted, drift_mm=drift, solver_health="ok" if drift <= 1 else "unstable"))
        if i:
            deviations = [abs(p - rest) * 1000 for p in after]
            index = max(range(len(deviations)), key=deviations.__getitem__)
            held.append(dict(joint=f"joint_{i}", resting_position_m=rest,
                             peak_transient_deviation_mm=deviations[index],
                             peak_at_time_s=(index + 1) * dt, residual_deviation_mm=deviations[-1]))
        else:
            moved = after[-1]
            short = (0.5 - moved) * 1000
    tip = sum(p["sag_mm"] for p in drift_rows)
    expected = sum(p["predicted_mm"] for p in drift_rows)
    ratio = tip / expected
    health = "unstable" if any(row["solver_health"] == "unstable" for row in drift_rows) else "ok"
    return (dict(isaac_matched=isaac_matched, dt_s=dt, steps=world.steps, sim_time_s=world.steps * dt, settle_steps=settle,
                 coupling_steps=coupling, masses_kg=[5, 5, 5], stiffness_N_per_m=k, target_velocity_mps=0),
            dict(chain=dict(per_joint=drift_rows, cumulative_tip_error_mm=tip,
                            sum_of_predicted_mm=expected, accumulation_ratio=ratio),
                 coupling=dict(moved_target_m=0.5, moved_settled_m=moved, solver_health=health,
                               moved_reached_mm_short=short, held_joints=held)),
            [], [])


def a189(isaac_matched=False):
    if isaac_matched:
        world = World(.001, 0)
        for label, angular, k, d in (("revolute", True, 800, 40), ("revolute", True, 180, 90),
                                      ("prismatic", False, 800, 40)):
            fixture(world, f"{label}_{k}", k, d, profile(0), angular=angular)
        with TemporaryDirectory() as directory:
            path = Path(directory)
            world.write(path)
            readback = json.loads((path / "spec.json").read_text())["joints"]
        cases = []
        for raw in readback:
            label = "hinge" if raw["model"].startswith("revolute") else "prismatic"
            paths = ("import_path", "runtime_apply_path") if label == "hinge" else ("runtime_apply_path",)
            # Both callers feed the same SI-valued Gazebo drive spec.
            for path in paths:
                cases.append(dict(joint_kind=label, path=path, config_K=raw["k"], config_D=raw["d"],
                                  stored_K=raw["k"], stored_D=raw["d"]))
        return dict(isaac_matched=True, steps=0, dt_s=None), dict(cases=cases), [], []
    world = World(0.001, 10)
    config = []
    for angular, label in ((True, "revolute"), (False, "prismatic")):
        for k, d in [(800, 40), (180, 90)]:
            load = 1 if angular else 10
            fixture(world, f"{label}_{k}", k, d, profile(0), mass=1, angular=angular, load=load)
            config.append((label, k, d, load))
    # Read back the very JSON fields the plugin uses for the force command.
    with TemporaryDirectory() as directory:
        path = Path(directory)
        world.write(path)
        stored = json.loads((path / "spec.json").read_text())["joints"]
    cases, dynamic = [], []
    for (label, k, d, load), raw, values in zip(config, stored, columns(world.run())):
        ratio_k, ratio_d = raw["k"] / k, raw["d"] / d
        deflection = values[-1][0]
        effective = laws.effective_gain(load, deflection)
        unit = "N*m/rad" if label == "revolute" else "N/m"
        cases.append(dict(joint_kind=label, config_K=k, config_D=d, stored_K=raw["k"],
                          stored_D=raw["d"], ratio_K=ratio_k, ratio_D=ratio_d, unit=unit))
        dynamic.append(dict(joint_kind=label, config_K=k, applied_load=load, deflection=deflection,
                            K_eff=effective, ratio_K_eff=effective / k))
    data = dict(cases=cases, dynamic=dynamic, range_check=None)
    data["all_pass"] = all(check["pass"] for check in laws.grade("A-189", {}, data, "gazebo"))
    return (dict(dt_s=world.dt, steps=world.steps, sim_time_s=10, target_velocity_mps=0),
            data, [], ["Gazebo's drive spec stores angular gains per radian."])


def tracking_run(stored, isaac_matched=False, matched_drive=None):
    dt, inertia = (1/60 if isaac_matched else 0.0001), 0.1
    k = laws.engine_gain(stored, "hinge") if isaac_matched else stored
    d = critical(stored, inertia)
    if isaac_matched:
        d = laws.engine_gain(d, "hinge")
    world = World(dt, 7.5, matched_drive=matched_drive)
    fixture(world, "step", k, d, profile(0, step=0.5, end=3), angular=True, mass=1,
            lower=-math.pi, upper=math.pi, implicit_mass=inertia if isaac_matched else 0)
    # Keep the same joint and simulated re-seat phase by composing target segments.
    world.joints[0]["target"]["next"] = profile(0, start=3.5, amplitude=0.5, omega=math.pi)
    sample = [row[0] for row in columns(world.run())[0]]
    step_end, sine_start = round(3/dt), round(3.5/dt)
    step = sample[:step_end]
    sine = sample[sine_start:]
    commands = [0.5 * math.sin(math.pi * n * dt) for n in range(len(sine))]
    reference = (None if isaac_matched else laws.ode_response(
        [0.5] * step_end + [0] * (sine_start-step_end) + commands, inertia, k, d, dt)[sine_start:])

    def tracking(values):
        error = [a - b for a, b in zip(commands, values)]
        return math.sqrt(mean(x * x for x in error)) * 1000, max(map(abs, error)) * 1000

    rms, peak = tracking(sine)
    ref_rms, ref_peak = tracking(reference) if reference else (None, None)
    last_cycle = sine[-round(2/dt):]
    sin_component = sum(value * math.sin(math.pi * n * dt) for n, value in enumerate(last_cycle))
    cos_component = sum(value * math.cos(math.pi * n * dt) for n, value in enumerate(last_cycle))
    last_outside = max((n for n, q in enumerate(step) if abs(q - 0.5) > 0.01), default=-1)
    tail = step[-round(.5/dt):]
    steady = mean(tail)
    overshoot = max(step) - .5
    return dict(K_Nm_per_rad=k, D=d, zeta=d/critical(k, inertia), dt_s=dt,
                solver_health="unstable" if max(map(abs, sample)) > math.pi + .01 else "ok",
                step=dict(settled_rad=steady, steady_state_error_rad=.5-steady,
                          steady_state_error_mrad=1000*(.5-steady),
                          residual_drift_mrad=1000*(max(tail)-min(tail)),
                          overshoot_rad=overshoot, overshoot_frac=overshoot/.5 if isaac_matched else max(0, overshoot/.5),
                          settle_step=last_outside+1,
                          settle_time_s=(last_outside + 2) * dt,
                          has_nan=any(not math.isfinite(q) for q in step)),
                sine=dict(rms_tracking_error_mrad=rms, max_tracking_error_mrad=peak,
                          amplitude_ratio=math.hypot(sin_component, cos_component) / (.25 * len(last_cycle)),
                          phase_lag_deg=-math.degrees(math.atan2(cos_component, sin_component))),
                ref=dict(rms_mrad=ref_rms, max_mrad=ref_peak))


def a216(isaac_matched=False, matched_drive=None):
    sweep = [tracking_run(k, isaac_matched, matched_drive) for k in (500, 5000, 50000)]
    repeats = [sweep[1], tracking_run(5000, isaac_matched, matched_drive), tracking_run(5000, isaac_matched, matched_drive)]
    rms = [p["sine"]["rms_tracking_error_mrad"] for p in sweep]
    ss_repeat = [p["step"]["steady_state_error_rad"] * 1000 for p in repeats]
    rms_repeat = [p["sine"]["rms_tracking_error_mrad"] for p in repeats]
    rms_spread = max(rms_repeat) - min(rms_repeat)
    ss_spread = max(ss_repeat) - min(ss_repeat)
    slopes = [math.log10(b / a) if a > 0 and b > 0 else None for a, b in zip(rms, rms[1:])]
    return (dict(isaac_matched=isaac_matched, dt_s=sweep[0]["dt_s"], steps=round(7.5/sweep[0]["dt_s"]), sim_time_s=7.5, inertia_kg_m2=0.1, target_velocity_radps=0),
            dict(stiffness_sweep=sweep, lane="primary", decade_slopes=slopes,
                 repeatability=dict(runs=3, rms_per_run=rms_repeat, ss_per_run=ss_repeat,
                                    rms_spread_mrad=rms_spread, ss_spread_mrad=ss_spread,
                                    deterministic=rms_spread < 1e-12 and ss_spread < 1e-12)),
            [], ["Isaac 6.2.0 uses effective damping ratio 7.57 and a coarser step."])


def infer_drive_effort(rows, dt, mass):
    """Infer actuator effort from acceleration away from either mechanical stop."""
    samples = [mass * ((current[1] - previous[1]) / dt + laws.G)
               for previous, current in zip(rows, rows[1:])
               if max(abs(previous[0]), abs(current[0])) < 1.99]
    return (mean(samples) if samples else None), len(samples)


def a219(isaac_matched=False, matched_drive=None):
    native = matched_drive == "native-spring"
    world = World(1/60 if isaac_matched else .001, 10, matched_drive=matched_drive)
    k, mass = 100000, 10
    damping = critical(k, mass)
    caps = (1e6, 117.72) if native else (1e6, 117.72, 49.05)
    for i, cap in enumerate(caps):
        fixture(world, f"effort_{i}", k, damping, profile(0.5), lower=-2, upper=2, effort=cap)
    for i, limit in enumerate((1000, 0.3)):
        fixture(world, f"velocity_{i}", k, 0.2 * damping, profile(0, start=0.5, step=1),
                lower=-2, upper=2, effort=1e7, velocity=limit)
    fixture(world, "position_limit", k, damping, profile(2), lower=-2, upper=0.5, effort=1e7)
    if isaac_matched:
        for configuration in world.joints:
            configuration["implicit_mass"] = mass
    samples = columns(world.run())
    points = []
    predicted = laws.sag_mm(mass, k)
    for i, (cap, values) in enumerate(zip(caps, samples)):
        q = values[-1][0]
        droop = (0.5 - q) * 1000
        window = values[-round(1/world.dt):] if abs(q - .5) < .05 else values
        applied, sample_count = infer_drive_effort(window, world.dt, mass)
        held = abs(q - 0.5) < 0.05
        stalled = abs(q + 2) <= 0.005
        points.append(dict(max_force_N=cap, max_force_vs_load=cap / (mass * laws.G),
                           settled_position_m=q, droop_mm=droop, applied_drive_force_N=applied,
                           solver_health="unstable" if abs(q) > 2.005 else "ok",
                           effort_inference_samples=sample_count, effort_cap_evaluated=not native,
                           effort_source=None if native else "free_travel_acceleration",
                           requested_drive_force_N=mean(abs(row[2]) for row in values[-round(1/world.dt):]),
                           held_target=held, stalled_at_lower_limit=stalled))
        if native:
            points[-1].update(applied_drive_force_N=None, requested_drive_force_N=None,
                              effort_cap_evaluated=False)
    high, low = (max(abs(row[1]) for row in lane[round(.5/world.dt):]) for lane in samples[len(caps):len(caps)+2])
    limited = low < high * 0.1
    passed = low <= 0.315 and high > 10 * low
    q = samples[-1][-1][0]
    peak = max(row[0] for row in samples[-1])
    overshoot = (peak - 0.5) * 1000
    offset = (q - 0.5) * 1000
    return (dict(isaac_matched=isaac_matched, dt_s=world.dt, steps=world.steps, sim_time_s=10, stiffness_N_per_m=k,
                 mass_kg=mass, target_velocity_mps=0,
                 applied_force_method=("Passive spring equilibrium only; SDF effort caps constrain commanded force"
                                       if native else "m * (delta_v / dt + g), using free travel or steady hold away from stops")),
            dict(effort_clamp=dict(predicted_droop_when_held_mm=predicted, points=points),
                 velocity_clamp=dict(supported=limited, reason=None if limited else
                                     f"DART force mode measured {low:.6g} vs {high:.6g} m/s",
                                     high_limit_peak_velocity_mps=high,
                                     low_limit_peak_velocity_mps=low, low_limit_setting_mps=0.3,
                                     clamp_confirmed=passed),
                 position_limit=dict(upper_limit_m=0.5, commanded_target_m=2, settled_position_m=q,
                                     peak_position_m=peak, overshoot_past_limit_mm=overshoot,
                                     settled_error_from_limit_mm=offset, limit_params={"solver": "Dantzig LCP"}),
                 solver_iterations=dict(supported=False, reason="DART Dantzig is a direct solver",
                                        points=[], droop_spread_mm=None)), [], [])
