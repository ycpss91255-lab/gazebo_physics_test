import argparse
import json
import os
from pathlib import Path
from statistics import mean, pstdev

from common import laws, schema
from common.drive import critical, drive
from common.probe import World, box, joint, link, profile

PLATFORM_MASS = .1
PAYLOAD_MASS = 10
TARGET_M = .3
DT = .0001
STIFFNESSES = (100000, 5000)
PLATFORM_HEIGHT_M = .04
PLATFORM_CENTER_Z_M = .2
PAYLOAD_SIZE_M = .2
INITIAL_GAP_M = .002
STEADY_WINDOW_S = 1
POSE_READBACK_FLOOR_MM = .001
ISAAC_REFERENCE = Path(__file__).resolve().parents[2] / "test/isaac_ref/184-precision-load.json"


def build_world():
    world = World(DT, 10)
    for index, k in enumerate(STIFFNESSES):
        y = .9 * index
        lift = f"lift_{index}"
        load = f"payload_{index}"
        base = link("base", 1)
        platform = link("body", PLATFORM_MASS, inertia=.01,
                        pose=f"0 0 {PLATFORM_CENTER_Z_M} 0 0 0",
                        geometry=box(f".4 .4 {PLATFORM_HEIGHT_M}"))
        world.model(lift, base + platform + joint("mount", "world", "base", kind="fixed")
                    + joint("drive", "base", "body", lower=-.15, upper=1), f"0 {y} 0 0 0 0")
        easing = profile(0, start=.3, speed=.3, duration=1)
        world.joints.append(drive(lift, "drive", k, critical(k, PLATFORM_MASS + PAYLOAD_MASS), easing))
        cube = link("body", PAYLOAD_MASS, geometry=box(" ".join([str(PAYLOAD_SIZE_M)] * 3)))
        payload_z = PLATFORM_CENTER_Z_M + PLATFORM_HEIGHT_M / 2 + PAYLOAD_SIZE_M / 2 + INITIAL_GAP_M
        world.model(load, cube, f"0 {y} {payload_z:.12g} 0 0 0")
        world.bodies.append(dict(model=lift, partner=load))
        world.bodies.append(dict(model=load))
    return world


def payload_gap_mm(platform, payload):
    return 1000 * (payload[2] - PAYLOAD_SIZE_M / 2 - (platform[2] + PLATFORM_HEIGHT_M / 2))


def gap_report(gap_mm):
    if abs(gap_mm) < POSE_READBACK_FLOOR_MM:
        return "< 0.001 mm (readback floor)"
    return gap_mm


def data(samples):
    reference = json.loads(ISAAC_REFERENCE.read_text())
    isaac_gaps = {point["stiffness"]: point["payload_gap_mm"] for point in reference["points"]}
    results = []
    window = samples[-round(STEADY_WINDOW_S / DT):]
    for index, k in enumerate(STIFFNESSES):
        droop = 1000 * (TARGET_M - mean(joints[index][0] for _, joints, _ in window))
        contact = mean(bodies[2 * index][11] for _, _, bodies in window)
        gaps = [payload_gap_mm(bodies[2 * index], bodies[2 * index + 1]) for _, _, bodies in window]
        gap_mean = mean(gaps)
        trace = [dict(time_s=step * DT, command_m=min(TARGET_M, max(0, (step - 1) * DT - .3) * .3),
                      actual_m=joints[index][0], payload_z_m=bodies[2 * index + 1][2],
                      contact_force_N=bodies[2 * index][11],
                      payload_gap_mm=payload_gap_mm(bodies[2 * index], bodies[2 * index + 1]))
                 for step, joints, bodies in samples[49::50]]
        results.append(dict(stiffness=k, droop_mm=droop, contact_force_N=contact,
                            payload_gap_mm=gap_mean,
                            payload_gap_steady=dict(samples=len(gaps), min_mm=min(gaps), max_mm=max(gaps),
                                                    stddev_mm=pstdev(gaps), max_abs_mm=max(map(abs, gaps)),
                                                    final_mm=gaps[-1], mean_report=gap_report(gap_mean),
                                                    final_report=gap_report(gaps[-1]),
                                                    readback_floor_mm=POSE_READBACK_FLOOR_MM),
                            isaac_payload_gap_mm=isaac_gaps[k],
                            gazebo_minus_isaac_final_gap_mm=gaps[-1] - isaac_gaps[k], trace=trace))
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    rows = data(build_world().run())
    gap_checks = [laws.band(f"steady_abs_payload_gap_{row['stiffness']}",
                            row["payload_gap_steady"]["max_abs_mm"], 0, 1.0) for row in rows]
    result = schema.gazebo_result(
        "A-212-load", "exp_drive_precision_load",
        dict(dt_s=DT, target_m=TARGET_M, mass_kg=PLATFORM_MASS, payload_mass_kg=PAYLOAD_MASS,
             steady_window_s=STEADY_WINDOW_S, ros_domain_id=os.environ.get("ROS_DOMAIN_ID")),
        dict(points=rows), laws.load_precision(rows) + gap_checks,
    )
    schema.write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
