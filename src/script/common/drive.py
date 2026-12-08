"""Construct SI-gain joint drives and measure their Gazebo response."""

import math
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
            lower=-1, upper=1, effort=1e9, velocity=1e9):
    content = link("base", 1, inertia=0.01)
    content += joint("mount", "world", "base", kind="fixed")
    content += link("arm", mass, pose="0 0 0.2 0 0 0",
                    geometry=box("0.4 0.1 0.1") if angular else "", gravity=not angular and load == 0)
    content += joint("drive", "base", "arm", kind="revolute" if angular else "prismatic",
                     lower=lower, upper=upper, effort=effort, velocity=velocity)
    world.model(name, content)
    world.joints.append(drive(name, "drive", k, d, target, load=load, effort=effort))


def columns(rows):
    return list(zip(*(row[1] for row in rows)))


def a212():
    stiffnesses = [5000, 10000, 100000, 500000, 1000000]
    points, controls, verdicts = [], [], []
    factors = (0.25, 0.5, 1, 2)
    for k in stiffnesses:
        dt = min(0.001, 0.1 * math.sqrt(10 / k))
        world = World(dt, 10)
        damping = critical(k, 10)
        test_factors = factors if k == stiffnesses[-1] else (1,)
        for index, factor in enumerate(test_factors):
            fixture(world, f"lift_{index}", k, damping * factor, profile(0.3))
        for factor, samples in zip(test_factors, columns(world.run())):
            q = [row[0] for row in samples]
            droop = (0.3 - q[-1]) * 1000
            if k == stiffnesses[-1]:
                controls.append(dict(damping_factor=factor, damping=factor * damping, droop_mm=droop))
            if factor == 1:
                window = q[-round(1 / dt):]
                drift = (max(window) - min(window)) * 1000
                predicted = laws.sag_mm(10, k)
                points.append(dict(stiffness_N_per_m=k, damping_Ns_per_m=damping, dt_s=dt,
                                   steps=world.steps, settled_position_m=q[-1], droop_mm=droop,
                                   predicted_mm=predicted, drift_mm=drift))
                verdicts.extend([laws.near(f"sag_{k}", droop, predicted, 0.02),
                                 laws.band(f"drift_{k}", drift, 0, 0.001)])
    slope = laws.slope(stiffnesses, [p["droop_mm"] for p in points])
    spread = max(p["droop_mm"] for p in controls) - min(p["droop_mm"] for p in controls)
    predicted = laws.sag_mm(10, stiffnesses[-1])
    control = laws.band("damping_independence", spread, 0, 0.01 * predicted)
    verdicts.extend([laws.band("loglog_slope", slope, -1.02, -0.98), control])
    return (dict(mass_kg=10, target_m=0.3, sim_time_s=10, target_velocity_mps=0,
                 largest_stable_stiffness_N_per_m=stiffnesses[-1]),
            dict(points=points, loglog_slope=slope,
                 damping_control=dict(fixed_stiffness=stiffnesses[-1], predicted_mm=predicted,
                     points=controls, droop_spread_mm=spread,
                     verdict="droop_is_stiffness_property" if control["pass"] else "droop_depends_on_damping")),
            verdicts, [])


def a227():
    dt, k = 0.001, 5000
    settle = round((800 / 60) / dt)
    coupling = round((1100 / 60) / dt)
    start = settle * dt
    world = World(dt, (settle + coupling) * dt)
    content = link("base", 1, inertia=0.01) + joint("mount", "world", "base", kind="fixed")
    supported = laws.supported_masses([5, 5, 5])
    parent = "base"
    for i, mass in enumerate(supported):
        name, child = f"joint_{i}", f"link_{i}"
        content += link(child, 5, pose=f"0 0 {(i + 1) * 0.2} 0 0 0")
        content += joint(name, parent, child, lower=-1, upper=2)
        command = profile(0, start=start, step=0.5) if i == 0 else profile(0)
        world.joints.append(drive("stack", name, k, critical(k, mass), command))
        parent = child
    world.model("stack", content)
    drift_rows, held, verdicts = [], [], []
    for i, (mass, values) in enumerate(zip(supported, columns(world.run()))):
        q = [row[0] for row in values]
        rest, after = q[settle - 1], q[settle:]
        predicted = laws.sag_mm(mass, k)
        drift_window = q[settle - 1000:settle]
        drift = (max(drift_window) - min(drift_window)) * 1000
        drift_rows.append(dict(joint=f"joint_{i}", supported_mass_kg=mass, settled_position_m=rest,
                               sag_mm=-rest * 1000, predicted_mm=predicted, drift_mm=drift))
        verdicts.extend([laws.near(f"sag_{i}", -rest * 1000, predicted, 0.05),
                         laws.band(f"drift_{i}", drift, 0, 0.001)])
        if i:
            deviations = [abs(p - rest) * 1000 for p in after]
            index = max(range(len(deviations)), key=deviations.__getitem__)
            held.append(dict(joint=f"joint_{i}", resting_position_m=rest,
                             peak_transient_deviation_mm=deviations[index],
                             peak_at_time_s=(index + 1) * dt, residual_deviation_mm=deviations[-1]))
            verdicts.extend([laws.above(f"coupling_peak_{i}", deviations[index], 1),
                             laws.below(f"coupling_residual_{i}", deviations[-1], 0.05)])
        else:
            moved = after[-1]
            short = (0.5 - moved) * 1000
            verdicts.append(laws.near("moved_joint_sag", short, predicted, 0.05))
    tip = sum(p["sag_mm"] for p in drift_rows)
    expected = sum(p["predicted_mm"] for p in drift_rows)
    ratio = tip / expected
    verdicts.append(laws.band("accumulation_ratio", ratio, 0.95, 1.05))
    return (dict(dt_s=dt, steps=world.steps, sim_time_s=world.steps * dt, settle_steps=settle,
                 coupling_steps=coupling, masses_kg=[5, 5, 5], stiffness_N_per_m=k, target_velocity_mps=0),
            dict(chain=dict(per_joint=drift_rows, cumulative_tip_error_mm=tip,
                            sum_of_predicted_mm=expected, accumulation_ratio=ratio),
                 coupling=dict(moved_target_m=0.5, moved_settled_m=moved,
                               moved_reached_mm_short=short, held_joints=held)),
            verdicts, [])


def a189():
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
    cases, dynamic, verdicts = [], [], []
    for (label, k, d, load), raw, values in zip(config, stored, columns(world.run())):
        ratio_k, ratio_d = raw["k"] / k, raw["d"] / d
        deflection = values[-1][0]
        effective = laws.effective_gain(load, deflection)
        unit = "N*m/rad" if label == "revolute" else "N/m"
        cases.append(dict(joint_kind=label, config_K=k, config_D=d, stored_K=raw["k"],
                          stored_D=raw["d"], ratio_K=ratio_k, ratio_D=ratio_d, unit=unit))
        dynamic.append(dict(joint_kind=label, config_K=k, applied_load=load, deflection=deflection,
                            K_eff=effective, ratio_K_eff=effective / k))
        verdicts.extend([laws.near(f"{label}_{k}_stored_K", ratio_k, 1, 1e-6),
                         laws.near(f"{label}_{k}_stored_D", ratio_d, 1, 1e-6),
                         laws.near(f"{label}_{k}_effective_K", effective, k, 0.01)])
    return (dict(dt_s=world.dt, steps=world.steps, sim_time_s=10, target_velocity_mps=0),
            dict(cases=cases, dynamic=dynamic, range_check=None, all_pass=all(v["pass"] for v in verdicts)),
            verdicts, ["Gazebo's drive spec stores angular gains per radian."])


def tracking_run(k):
    dt, inertia = 0.0001, 0.1
    d = critical(k, inertia)
    world = World(dt, 7.5)
    fixture(world, "step", k, d, profile(0, step=0.5, end=3), angular=True, mass=1,
            lower=-math.pi, upper=math.pi)
    # Keep the same joint and simulated re-seat phase by composing target segments.
    world.joints[0]["target"]["next"] = profile(0, start=3.5, amplitude=0.5, omega=math.pi)
    sample = [row[0] for row in columns(world.run())[0]]
    step = sample[:30000]
    sine = sample[35000:]
    commands = [0.5 * math.sin(math.pi * n * dt) for n in range(40000)]
    reference = laws.ode_response([0.5] * 30000 + [0] * 5000 + commands, inertia, k, d, dt)[35000:]

    def tracking(values):
        error = [a - b for a, b in zip(commands, values)]
        return math.sqrt(mean(x * x for x in error)) * 1000, max(map(abs, error)) * 1000

    rms, peak = tracking(sine)
    ref_rms, ref_peak = tracking(reference)
    last_cycle = sine[-20000:]
    sin_component = sum(value * math.sin(math.pi * n * dt) for n, value in enumerate(last_cycle))
    cos_component = sum(value * math.cos(math.pi * n * dt) for n, value in enumerate(last_cycle))
    last_outside = max((n for n, q in enumerate(step) if abs(q - 0.5) > 0.01), default=-1)
    return dict(K_Nm_per_rad=k, D=d, zeta=1, dt_s=dt,
                step=dict(steady_state_error_rad=0.5 - mean(step[-5000:]),
                          overshoot_frac=max(0, (max(step) - 0.5) / 0.5),
                          settle_time_s=(last_outside + 2) * dt,
                          has_nan=any(not math.isfinite(q) for q in step)),
                sine=dict(rms_tracking_error_mrad=rms, max_tracking_error_mrad=peak,
                          amplitude_ratio=math.hypot(sin_component, cos_component) / 5000,
                          phase_lag_deg=-math.degrees(math.atan2(cos_component, sin_component))),
                ref=dict(rms_mrad=ref_rms, max_mrad=ref_peak))


def a216():
    sweep = [tracking_run(k) for k in (500, 5000, 50000)]
    repeats = [sweep[1], tracking_run(5000), tracking_run(5000)]
    rms = [p["sine"]["rms_tracking_error_mrad"] for p in sweep]
    ss_repeat = [p["step"]["steady_state_error_rad"] * 1000 for p in repeats]
    rms_repeat = [p["sine"]["rms_tracking_error_mrad"] for p in repeats]
    rms_spread = max(rms_repeat) - min(rms_repeat)
    ss_spread = max(ss_repeat) - min(ss_repeat)
    slopes = [math.log10(b / a) for a, b in zip(rms, rms[1:])]
    verdicts = [laws.near(f"rms_{p['K_Nm_per_rad']}", observed, p["ref"]["rms_mrad"], 0.10)
                for p, observed in zip(sweep, rms)]
    verdicts += [laws.band(f"decade_slope_{i}", value, -0.6, -0.4) for i, value in enumerate(slopes)]
    decreasing = rms[0] > rms[1] > rms[2]
    verdicts.append(laws.verdict("rms_decreases", True, decreasing, "strict", decreasing))
    verdicts += [laws.below(f"step_error_{p['K_Nm_per_rad']}", abs(p["step"]["steady_state_error_rad"]), 1e-6)
                 for p in sweep]
    verdicts += [laws.below("repeat_rms_spread", rms_spread, 1e-12),
                 laws.below("repeat_step_spread", ss_spread, 1e-12)]
    return (dict(dt_s=0.0001, steps=75000, sim_time_s=7.5, inertia_kg_m2=0.1, target_velocity_radps=0),
            dict(stiffness_sweep=sweep, lane="primary", decade_slopes=slopes,
                 repeatability=dict(runs=3, rms_per_run=rms_repeat, ss_per_run=ss_repeat,
                                    rms_spread_mrad=rms_spread, ss_spread_mrad=ss_spread,
                                    deterministic=rms_spread < 1e-12 and ss_spread < 1e-12)),
            verdicts, ["Isaac 6.2.0 uses effective damping ratio 7.57 and a coarser step."])


def a219():
    world = World(0.001, 10)
    k, mass = 100000, 10
    damping = critical(k, mass)
    caps = (1e6, 117.72, 49.05)
    for i, cap in enumerate(caps):
        fixture(world, f"effort_{i}", k, damping, profile(0.5), lower=-2, upper=2, effort=cap)
    for i, limit in enumerate((1000, 0.3)):
        fixture(world, f"velocity_{i}", k, 0.2 * damping, profile(0, start=0.5, step=1),
                lower=-2, upper=2, effort=1e7, velocity=limit)
    fixture(world, "position_limit", k, damping, profile(2), lower=-2, upper=0.5, effort=1e7)
    samples = columns(world.run())
    points, verdicts = [], []
    predicted = laws.sag_mm(mass, k)
    for i, (cap, values) in enumerate(zip(caps, samples)):
        q = values[-1][0]
        droop = (0.5 - q) * 1000
        applied = mean(abs(row[3]) for row in values[-1000:])
        held = abs(q - 0.5) < 0.05
        stalled = abs(q + 2) <= 0.005
        points.append(dict(max_force_N=cap, max_force_vs_load=cap / (mass * laws.G),
                           settled_position_m=q, droop_mm=droop, applied_drive_force_N=applied,
                           requested_drive_force_N=mean(abs(row[2]) for row in values[-1000:]),
                           held_target=held, stalled_at_lower_limit=stalled))
        if cap >= mass * laws.G:
            verdicts.extend([laws.verdict(f"held_{i}", True, held, "target reached", held),
                             laws.near(f"droop_{i}", droop, predicted, 0.02)])
        else:
            verdicts.append(laws.band("stall_position", q, -2.005, -1.995))
        verdicts.append(laws.near(f"applied_force_{i}", applied, laws.hold_force(mass, cap), 0.01))
    high, low = (max(abs(row[1]) for row in lane[500:]) for lane in samples[3:5])
    limited = low < high * 0.1
    passed = low <= 0.315 and high > 10 * low
    if limited:
        verdicts.append(laws.verdict("velocity_limit", [0.315, ">10 times low peak"], [low, high],
                                     "low peak bound and high/low ratio", passed))
    else:
        verdicts.append(laws.unavailable("velocity_limit", f"DART force mode measured {low:.6g} vs {high:.6g} m/s"))
    q = samples[5][-1][0]
    peak = max(row[0] for row in samples[5])
    overshoot = (peak - 0.5) * 1000
    offset = (q - 0.5) * 1000
    verdicts += [laws.band("settled_position_limit_mm", offset, -2, 2),
                 laws.band("position_limit_overshoot_mm", overshoot, -math.inf, 2)]
    # Avoid a non-finite interval endpoint in the portable JSON.
    verdicts[-1]["predicted"] = 2
    verdicts[-1]["tolerance"] = "inclusive upper bound"
    verdicts.append(laws.unavailable("solver_iterations", "DART Dantzig is a direct solver"))
    return (dict(dt_s=world.dt, steps=world.steps, sim_time_s=10, stiffness_N_per_m=k,
                 mass_kg=mass, target_velocity_mps=0,
                 applied_force_method="JointForceCmd clipped to native SDF limit"),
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
                                        points=[], droop_spread_mm=None)), verdicts, [])
