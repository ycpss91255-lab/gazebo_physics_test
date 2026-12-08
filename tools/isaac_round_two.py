"""Normalize the pinned round-two Isaac recordings."""
import json
from pathlib import Path

from common import laws

REF = Path(__file__).resolve().parents[1] / "test/isaac_ref"


def weld(raw):
    lanes = [dict(mechanism="loop", lane="default", mass_kg=p["mass_kg"],
                  static_give_mean_m=p["static_give_norm_m"], static_give_max_m=p["static_give_norm_m"],
                  motion_give_max_m=p["max_give_norm_motion_m"], follow_ratio=p["follow_ratio"],
                  lag_m=p["max_lag_x_m"], stable=p["stable"]) for p in raw["lanes"] if p["built"]]
    return {}, dict(lanes=lanes)


def arm(raw):
    fields = dict(K="stiffness_stored", D="damping_stored", inertia="axis_inertia_izz",
                  accel="base_peak_accel_mps2", base_travel_m="base_travel_x_m",
                  arm_travel_m="arm_travel_x_m", follow_ratio="follow_ratio",
                  ride_error_max_m="ride_along_anchor_err_max_m",
                  peak_dev_accel_rad="hold_peak_dev_accel_rad", peak_dev_decel_rad="hold_peak_dev_decel_rad",
                  residual_rad="hold_residual_rad", stable="stable")
    revolute = [{key: p[value] for key, value in fields.items()} for p in raw["lanes"]]
    for point in revolute:
        for gain in ("K", "D"):
            point[gain] = laws.engine_gain(point[gain], "hinge")
    ratios = [dict(peak_ratio=p["peak_dev_rad"][1]/p["peak_dev_rad"][0])
              for p in raw["disturbance_scales_with_accel"].values()]
    history = json.loads((REF / "C-229-hierarchy-6.0.1.json").read_text())["lanes"][0]
    return {}, dict(revolute=revolute, accel_monotonic=ratios, hierarchy=dict(lanes=[
        dict(base_driver="physics", follow_ratio=history["follow_ratio"], base_travel_m=history["base_travel_x_m"],
             arm_travel_m=history["arm_root_travel_x_m"])]))


def push(raw):
    points = []
    for p in raw["points"]:
        k = p["stiffness"]
        points.append(dict(stiffness=k, drive_lane="noFF", damping=p["damping_critical"],
                           control=dict(max_lag_mm=p["control_following_lag_mm"],
                                        predicted_lag_mm=laws.ramp_lag_mm(raw["sweep_velocity_mps"],
                                                                         raw["slider_mass_kg"], k)),
                           cube=dict(max_lag_mm=p["backoff_overall_mm"], max_contact_lag_mm=p["backoff_contact_mm"],
                                     contact_frames=p["contact_frames"], displacement_m=p["cube_displacement_x_m"],
                                     peak_speed_mps=p["cube_max_speed_mps"], final_z_m=p["cube_final_z_m"])))
    return {}, dict(points=points, backoff_loglog_slope={})


def carry(raw):
    fields = dict(travel_m="carrier_travel_x_m", err_max_mm="carrier_track_err_max_mm",
                  err_plateau_mean_mm="carrier_track_err_plateau_mm", err_settle_mm="carrier_track_err_settle_mm")
    points = [dict(stiffness=p["stiffness"], damping=p["damping_critical"], drive_lane="noFF",
                   carrier={key: p[value] for key, value in fields.items()},
                   payload=dict(travel_m=p["payload_travel_x_m"], lag_mm=p["payload_lag_mm"],
                                final_z_m=p["payload_z_final_m"], riding=p["payload_rode"]))
              for p in raw["points"]]
    return {}, dict(points=points)


def visual(raw):
    frame = raw["frame"]
    inventory = {k: raw["inventory"][k] for k in ("cubes", "lights", "cameras", "materials")}
    base = raw["key_prims"]["base"]
    authored = raw["key_prims"]["authored"]
    parts = [dict(name="base",
                  pose_err_m=max(abs(a-b) for a, b in zip(base["world_pos"], authored["base_pos"])),
                  dim_err_m=max(abs(a-b) for a, b in zip(base["extent"], authored["base_dims"])),
                  ndc=raw["camera_framing"][1]["ndc"])]
    return {}, dict(inventory=inventory, parts=parts, framing=raw["camera_framing"], frame=dict(
        mean_lum=frame["mean_luminance"], nonblack_frac=frame["nonblack_fraction"],
        channel_std=frame["min_channel_std"], lum_span=frame["luminance_span"]))


def viz(raw):
    frames = []
    for point in raw["per_k"].values():
        for frame in point["frames"]:
            frames.append(dict(frame, k=point["stiffness"], backoff_mm=frame["back_off_mm"]))
    return {}, dict(frames=frames)


def viz_checks(data):
    rows = []
    for k in (1e4, 1e6):
        frames = [p for p in data["frames"] if p["k"] == k]
        rows.append(laws.verdict(f"nonblack_{k:g}", 32, sum(p["nonblack"] for p in frames), "all frames",
                                 len(frames) == 32 and all(p["nonblack"] for p in frames)))
    return rows + [laws.unavailable("gap", "Trace has no pixel gap measurements")]


def model_a(raw):
    lock = raw["chassis_lock"]
    chassis = dict(track_pos_max_m=max(p["max_pos_track_err_m"] for p in raw["cubes"]),
                   track_ang_max_deg=max(p["max_ang_track_err_deg"] for p in raw["cubes"]),
                   z_drift_m=lock["z_lock_max_dev_m"], roll_max_deg=lock["roll_lock_max_dev_deg"],
                   pitch_max_deg=lock["pitch_lock_max_dev_deg"])
    bodies = [dict(name=p["name"].lower(), role=p["role"], settle_speed_mps=p["settle_mean_speed_mps"],
                   displacement_m=p["displacement_m"]) for p in raw["obstacles"]]
    return {}, dict(chassis=chassis, bodies=bodies, pallet_displacement_m=bodies[0]["displacement_m"],
                    max_abs_coord_m=raw["explosion_max_abs_coord_m"], stable=raw["stable"])
