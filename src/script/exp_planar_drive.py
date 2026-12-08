import argparse
import math
from pathlib import Path

from common import laws, schema
from common.probe import World, box, joint, link, profile

DT = 1 / 60
DURATION = 4
MASS = .0786
SIZE = (.30, .30, .15)
CASES = (
    ("world_translation", (.5, 0, 0), False),
    ("body_arc", (.5, 0, .5), True),
)


def build_world():
    world = World(DT, DURATION)
    world_pose = []
    for case, twist, body_frame in CASES:
        targets = [laws.integrate_twist((0, 0, 0), twist, step * DT, body_frame)
                   for step in range(world.steps + 1)]
        world_pose.append(targets)
        inertia = [MASS * (SIZE[j]**2 + SIZE[k]**2) / 12 for j, k in ((1, 2), (0, 2), (0, 1))]
        chassis = link("body", MASS, inertia=inertia[0], gravity=False,
                       geometry=box(" ".join(map(str, SIZE))))
        chassis = chassis.replace(f'<izz>{inertia[0]}</izz>', f'<izz>{inertia[2]}</izz>')
        content = link("longitudinal", .001, gravity=False) + link("lateral", .001, gravity=False) + chassis
        parent = "world"
        for i, (axis, child) in enumerate(zip(("1 0 0", "0 1 0", "0 0 1"), ("longitudinal", "lateral", "body"))):
            name = f"drive_{i}"
            content += joint(name, parent, child, axis, "revolute" if i == 2 else "prismatic")
            world.joints.append(dict(model=case, joint=name, mode="servo",
                                     target=profile(0, period=DT, samples=[pose[i] for pose in targets])))
            parent = child
        world.model(case, content, f"0 {2 * (len(world_pose) - 1)} 0 0 0 0")
    return world, world_pose


def summarize(samples, targets):
    cases = []
    for index, (case, twist, body_frame) in enumerate(CASES):
        trace = []
        for step, joints, _ in samples:
            subset = joints[index * 3:index * 3 + 3]
            pose = [joint[0] for joint in subset]
            velocity = [joint[1] for joint in subset]
            predicted = targets[index][step]
            previous = targets[index][step - 1]
            command = [(position - last) / DT for position, last in zip(predicted, previous)]
            trace.append(dict(time_s=step * DT, pose=pose, predicted_pose=predicted,
                              velocity=velocity, command_velocity=command))
        last = trace[-1]
        cases.append(dict(case=case, twist=twist, body_frame=body_frame, trace=trace,
                          final_pose=last["pose"], predicted_final_pose=last["predicted_pose"],
                          position_error_m=math.dist(last["pose"][:2], last["predicted_pose"][:2]),
                          heading_error_rad=max(abs(s["pose"][2] - s["predicted_pose"][2]) for s in trace),
                          linear_error_mps=max(math.dist(s["velocity"][:2], s["command_velocity"][:2]) for s in trace),
                          angular_error_radps=max(abs(s["velocity"][2] - twist[2]) for s in trace)))
    return cases


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    world, targets = build_world()
    rows = summarize(world.run(), targets)
    result = schema.gazebo_result(
        "planar-drive", "exp_planar_drive", dict(dt_s=DT, duration_s=DURATION, mass_kg=MASS, size_m=SIZE),
        dict(cases=rows), laws.planar_drive(rows),
    )
    schema.write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
