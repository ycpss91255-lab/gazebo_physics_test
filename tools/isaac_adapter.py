"""Normalize the pinned Isaac 6.2.0 recordings and apply the shared laws."""

import argparse
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src/script"))

sys.path.insert(0, str(ROOT))
from common import laws
from tools import isaac_round_two as round_two
from common.schema import SCHEMA, passes, validate, write

REF = ROOT / "test/isaac_ref"
FILES = {
    "A-212": ("sag", "exp_l25_sag_sweep"),
    "A-227": ("multijoint", "exp_multijoint_sag"),
    "A-189": ("gain", "exp_revolute_gain_scaling"),
    "A-216": ("tracking", "exp_traj_tracking"),
    "A-219": ("limits", "exp_drive_limits"),
    "B-215": ("hold", "exp_l2_kinematic_substitution"),
    "B-220": ("push", "exp_l2_push_dynamic"),
    "B-218": ("carry", "exp_l2_carry_speed_limit"),
    "C-221": ("seam", "exp_l2_loop_joint_boundary"),
    "C-229": ("basecarry", "exp_l2_base_carries_arm"),
    "D1": ("l25-push", "exp_l25_dynamic_interaction"),
    "D2": ("l25-carry", "exp_l25_dynamic_interaction"),
    "D1-viz": ("6.0.1", "exp_l25_dynamic_interaction"),
    "#209": ("visual-metric", "exp_visual_metric_acceptance"),
    "#94": ("modela-stability", "exp_modela_usd_stability"),
}


def sag(raw):
    points = [{**p, "stiffness_N_per_m": p["stiffness"]} for p in raw["points"]]
    slope = laws.slope([p["stiffness"] for p in points], [p["droop_mm"] for p in points])
    return dict(mass_kg=raw["mass_kg"]), dict(points=points, damping_control=raw["damping_control"],
                                             loglog_slope=slope)


def serial(raw):
    coupling = raw["coupling"]
    held = [{**p, "peak_at_time_s": p["peak_at_step"] * raw["physics_dt"]}
            for p in coupling["held_joints"]]
    return dict(stiffness_N_per_m=raw["stiffness"]), dict(chain=raw["chain"],
                                                        coupling={**coupling, "held_joints": held})


def gains(raw):
    cases = []
    for entry in raw["cases"]:
        for path in ("import_path", "runtime_apply_path"):
            kp, kd = (entry[path][key] for key in ("stiffness", "damping"))
            cases.append(dict(joint_kind="hinge", path=path, config_K=kp["deg_input"],
                              config_D=kd["deg_input"], stored_K=kp["stored"], stored_D=kd["stored"]))
    limits = json.loads((REF / "A-219-limits.json").read_text())
    linear = next(p for p in limits["gain_scaling_pi_over_180"]["cases"] if p["joint_kind"] == "prismatic")
    cases.append(dict(joint_kind="prismatic", path="runtime_apply_path", config_K=linear["expected_stored"],
                      stored_K=linear["stored_stiffness_usd"]))
    return {}, dict(cases=cases, dynamic=[], range_check=None)


def tracking(raw):
    points = [dict(K_Nm_per_rad=laws.engine_gain(p["stiffness_stored"], "hinge"),
                   stiffness_stored=p["stiffness_stored"], zeta=math.sqrt(180 / math.pi),
                   step=p["step_phase"], sine=p["sine_phase"], ref=None)
              for p in raw["stiffness_sweep"]]
    slope = laws.slope([p["K_Nm_per_rad"] for p in points],
                       [p["sine"]["rms_tracking_error_mrad"] for p in points])
    return {}, dict(stiffness_sweep=points, repeatability=raw["repeatability"],
                    lane="isaac_recorded", loglog_slope=slope)


def limits(raw):
    effort = raw["effort_clamp"]
    velocity = raw["velocity_clamp"]
    return (
        dict(mass_kg=raw["mass_kg"], stiffness_N_per_m=raw["stiffness_ref"]),
        dict(effort_clamp={**effort, "points": [{**p, "applied_drive_force_N": None}
                                              for p in effort["points"]]},
             velocity_clamp=dict(supported=True, high_limit_peak_velocity_mps=velocity["high_limit_peak_velocity"],
                                 low_limit_peak_velocity_mps=velocity["low_limit_peak_velocity"],
                                 low_limit_setting_mps=velocity["low_limit_setting"]),
             position_limit=raw["position_limit"], solver_iterations={**raw["solver_iterations"], "supported": True})
    )


def poses(raw):
    shapes = [dict(name=p["name"], max_position_error_m=p["max_pos_err_m"],
                   max_angle_error_deg=p["max_ang_err_deg"],
                   contact_frames=p["pusher_carried_frames"],
                   pusher_carried=p["pusher_carried"], pusher_final_z_m=p["pusher_final_z_m"])
              for p in raw["bodies"]]
    return {}, dict(lanes=[dict(recipe="teleport", shapes=shapes)], all_zero_error=raw["all_zero_error"])


def push(raw):
    plate, cube = raw["plate"], raw["cube"]
    return {}, dict(lanes=[dict(recipe="teleport", plate_max_pos_error_m=plate["max_pos_err_m"],
                                plate_max_pos_error_during_contact_m=plate["max_pos_err_contact_m"],
                                contact_frames=plate["contact_frames"],
                                cube=dict(displacement_m=cube["displacement_x_m"],
                                          peak_speed_mps=cube["max_speed_mps"], final_z_m=cube["final_z_m"]))])


def carry(raw):
    dt = raw["physics_dt"]
    brackets = [dict(mu=p["mu"], carried_max_v=p["max_carried_ramp_step_m"] / dt,
                     failed_min_v=p["min_slipped_ramp_step_m"] / dt,
                     predicted_v_crit_mps=laws.critical_speed(p["mu"], raw["back_edge_reach_m"]))
                for p in raw["threshold_by_friction"].values()]
    pairs = [{**p, "recipe": "velocity", "plate_travel_m": p["plate_travel_x_m"],
              "payload_travel_m": p["payload_travel_x_m"], "payload_final_z_m": p["payload_z_final_m"],
              "predicted_slip_m": laws.slip(p["commanded_velocity_mps"], p["mu"])} for p in raw["pairs"]]
    return {}, dict(half_length_m=raw["back_edge_reach_m"], pairs=pairs, thresholds=brackets,
                    friction_monotonic=raw["friction_monotonic"], teleport_control=[])


NORMALIZE = {"A-212": sag, "A-227": serial, "A-189": gains, "A-216": tracking,
             "A-219": limits, "B-215": poses, "B-220": push, "B-218": carry}


NORMALIZE.update({"C-221": round_two.weld, "C-229": round_two.arm, "D1": round_two.push,
                  "D2": round_two.carry, "D1-viz": round_two.viz, "#209": round_two.visual,
                  "#94": round_two.model_a})


def adapt(item):
    label, driver = FILES[item]
    source = REF / f"{item.lstrip('#')}-{label}.json"
    raw = json.loads(source.read_text())
    params, data = NORMALIZE[item](raw)
    params.update(dt_s=raw.get("physics_dt"), gravity=raw.get("gravity", laws.G),
                  source_json=str(source.relative_to(ROOT)))
    result = dict(schema=SCHEMA, item=item, engine="isaac", engine_version={"isaac_sim": raw["isaac_variant"]},
                  driver=f"src/script/{driver}.py", git_sha=(REF / "SHA").read_text().strip(),
                  image=None, timestamp_utc=None, params=params, measurements=data,
                  laws=round_two.viz_checks(data) if item == "D1-viz" else laws.grade(item, params, data, "isaac"), checks=[], expected_engine_differences=[],
                  artifacts=dict(png=[], mp4=None, trace=None), error=raw.get("error"))
    result["pass"] = passes(result)
    validate(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("item", choices=FILES)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    write(args.out, adapt(args.item))
