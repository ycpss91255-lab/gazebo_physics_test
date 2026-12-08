import argparse
from pathlib import Path
from statistics import mean

from common import laws, schema
from common.drive import critical, drive
from common.probe import World, box, joint, link, profile

PLATFORM_MASS = .1
PAYLOAD_MASS = 10
TARGET_M = .3
DT = .0001
STIFFNESSES = (100000, 5000)


def build_world():
    world = World(DT, 10)
    for index, k in enumerate(STIFFNESSES):
        y = .9 * index
        lift = f"lift_{index}"
        load = f"payload_{index}"
        base = link("base", 1)
        platform = link("body", PLATFORM_MASS, inertia=.01, pose="0 0 .2 0 0 0",
                        geometry=box(".4 .4 .04"))
        world.model(lift, base + platform + joint("mount", "world", "base", kind="fixed")
                    + joint("drive", "base", "body", lower=-.15, upper=1), f"0 {y} 0 0 0 0")
        easing = profile(0, start=.3, speed=.3, duration=1)
        world.joints.append(drive(lift, "drive", k, critical(k, PLATFORM_MASS + PAYLOAD_MASS), easing))
        cube = link("body", PAYLOAD_MASS, pose="0 0 0 0 0 0", geometry=box(".2 .2 .2"))
        world.model(load, cube, f"0 {y} .322 0 0 0")
        world.bodies.append(dict(model=lift, partner=load))
        world.bodies.append(dict(model=load))
    return world


def data(samples):
    results = []
    window = samples[-round(1 / DT):]
    for index, k in enumerate(STIFFNESSES):
        droop = 1000 * (TARGET_M - mean(joints[index][0] for _, joints, _ in window))
        contact = mean(bodies[2 * index][11] for _, _, bodies in window)
        trace = [dict(time_s=step * DT, command_m=min(TARGET_M, max(0, (step - 1) * DT - .3) * .3),
                      actual_m=joints[index][0], payload_z_m=bodies[2 * index + 1][2],
                      contact_force_N=bodies[2 * index][11])
                 for step, joints, bodies in samples[49::50]]
        results.append(dict(stiffness=k, droop_mm=droop, contact_force_N=contact, trace=trace))
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    rows = data(build_world().run())
    result = schema.gazebo_result(
        "A-212-load", "exp_drive_precision_load",
        dict(dt_s=DT, target_m=TARGET_M, mass_kg=PLATFORM_MASS, payload_mass_kg=PAYLOAD_MASS),
        dict(points=rows), laws.load_precision(rows),
    )
    schema.write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
