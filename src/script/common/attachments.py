"""Rigid and compliant attachment experiments."""
import math
from statistics import mean
from uuid import uuid4

from . import laws
from .l2 import target
from .probe import World, box, joint, link, profile, readback_m


def slider(command, name):
    return dict(model=name, joint="slide", target=command, mode="servo")


def smooth_weld_motion():
    # A half-cosine velocity ramp approximated by a smooth sinusoidal position blend.
    ramp = .25
    return profile(0, start=1.5, speed=.25, amplitude=-.25 * ramp / math.pi,
                   omega=math.pi / ramp, end=1.5 + ramp,
                   next=profile(.25 * ramp, start=1.5 + ramp, speed=.5))


def weld(isaac_matched=False, *, artic=False):
    dt = 1/60 if isaac_matched else .001
    world = World(dt, 5.5)
    spring = 1e4
    lanes, anchor_joints = [], []
    profiles = [("impulse", profile(0, start=1.5, speed=.5))]
    if not isaac_matched:
        profiles.append(("ramp", smooth_weld_motion()))
    for lane, command in profiles:
        for mechanism in (("loop",) if isaac_matched else ("loop", "tree", "spring_control")):
            for mass in ((1, 10, 100) if mechanism == "spring_control" else (1, 10, 100, 1000)):
                y = 3 * len(lanes)
                anchor, child = f"anchor_{len(lanes)}", f"child_{len(lanes)}"
                content = link("body", 1, geometry=box(".3 .3 .3"), gravity=False)
                content += joint("slide", "world", "body", "1 0 0")
                follower = dict(model=anchor, link="child")
                if mechanism == "loop":
                    topic = f"/physics/weld/{uuid4().hex}"
                    content += f"""
                    <plugin filename="gz-sim-detachable-joint-system" name="gz::sim::systems::DetachableJoint">
                       <parent_link>body</parent_link><child_model>{child}</child_model><child_link>body</child_link>
                       <detach_topic>{topic}/detach</detach_topic><attach_topic>{topic}/attach</attach_topic>
                       <output_topic>{topic}/state</output_topic>
                    </plugin>"""
                    assembly = link("body", mass, geometry=box(".3 .3 .3"))
                    if artic:
                        assembly += link("child", .5 * mass, pose=".3 0 0 0 0 0", geometry=box(".3 .3 .3"))
                        assembly += joint("internal", "body", "child", kind="fixed")
                    world.model(child, assembly, f"0 {y} 1.4 0 0 0")
                    follower = dict(model=child)
                else:
                    content += link("child", mass, pose="0 0 -.6 0 0 0", geometry=box(".3 .3 .3"))
                    kind = "fixed" if mechanism == "tree" else "prismatic"
                    content += joint("seam", "body", "child", kind=kind)
                    if kind == "prismatic":
                        world.joints.append(dict(model=anchor, joint="seam", mode="force", target=profile(0),
                                                 k=spring, d=2 * math.sqrt(spring * mass)))
                world.model(anchor, content, f"0 {y} 2 0 0 0")
                anchor_joints.append((len(world.joints), command))
                world.joints.append(slider(command, anchor))
                world.bodies.extend((dict(model=anchor), follower))
                lanes.append(dict(mechanism=mechanism, lane=lane, mass_kg=mass, solver_params={"dt_s": dt}))
    rows = world.run()
    warmup = round(1.5 / dt)
    for index, lane in enumerate(lanes):
        pairs = [(body[2*index], body[2*index+1]) for _, _, body in rows]
        give = [math.dist((a[0], a[1], a[2] - .6), b[:3]) for a, b in pairs]
        first, last = pairs[warmup-1], pairs[-1]
        follow = (last[1][0] - first[1][0]) / (last[0][0] - first[0][0])
        joint_index, command = anchor_joints[index]
        error = max(abs(joints[joint_index][0] - target(command, step * dt))
                    for step, joints, _ in rows)
        if artic:
            lane["trace"] = [dict(time_s=step * dt, seam_give_m=gap, anchor_x_m=a[0], base_x_m=b[0])
                             for (step, _, _), (a, b), gap in zip(rows, pairs, give)]
        static = give[:warmup]
        # Measure spring equilibrium after the damping transient.
        if lane["mechanism"] == "spring_control":
            static = static[-round(.25 / dt):]
        lane.update(static_give_mean_m=mean(static), static_give_max_m=max(static),
                    static_give_report=readback_m(max(static)), motion_give_report=readback_m(max(give[warmup:])),
                    anchor_joint_track_max_m=error, velocity_recipe="world_joint_velocity_servo",
                    motion_give_max_m=max(give[warmup:]), follow_ratio=follow,
                    lag_m=last[0][0] - last[1][0], compliant=mean(static) > 1e-4,
                    stable=all(math.isfinite(value) and value < 1 for value in give))
    ratios = {}
    for lane, _ in profiles:
        for mechanism in {point["mechanism"] for point in lanes}:
            values = [p["static_give_mean_m"] for p in lanes if p["lane"] == lane and p["mechanism"] == mechanism]
            ratios[f"{mechanism}_{lane}"] = max(values) / min(values) if min(values) > 0 else None
    return dict(dt_s=dt, warmup_s=1.5, steps=world.steps, spring_stiffness_N_per_m=spring,
                isaac_matched=isaac_matched, **({"artic": True} if artic else {})), dict(lanes=lanes, mass_independence_ratio=ratios), [], []


def base_motion(a, warmup=0):
    stop = profile(a / 2, start=warmup+1.5)
    brake = profile(.375*a, start=warmup+1, speed=.5*a, acceleration=-a, end=warmup+1.5, next=stop)
    cruise = profile(.125*a, start=warmup+.5, speed=.5*a, end=warmup+1, next=brake)
    return profile(0, start=warmup, acceleration=a, end=warmup+.5, next=cruise)


def arm(isaac_matched=False, matched_drive=None):
    dt = 1/60 if isaac_matched else .001
    warmup = 1 if isaac_matched else 0
    world = World(dt, warmup + 2.5, matched_drive=matched_drive)
    mass, length = 2, .4
    inertia = mass * .2**2 / 6 + mass * length**2
    trials = []
    for stored in (1e3, 1e4):
        for a in (2, 5):
            index = len(trials)
            name = f"base_{index}"
            k = laws.engine_gain(stored, "hinge") if isaac_matched else stored
            d = (laws.engine_gain(2 * math.sqrt(stored * .32), "hinge") if isaac_matched
                 else 2 * math.sqrt(k * inertia))
            content = link("body", 1, geometry=box(".6 .6 .6"), gravity=False)
            content += link("arm", mass, inertia=mass * .2**2 / 6, pose="0 0 -.4 0 0 0")
            content += joint("slide", "world", "body", "1 0 0")
            content += joint("hinge", "body", "arm", "0 1 0", "revolute").replace(
                "<parent>", '<pose relative_to="body">0 0 0 0 0 0</pose><parent>', 1)
            world.model(name, content, f"0 {4*index} .5 0 0 0")
            world.joints.extend((slider(base_motion(a, warmup), name),
                                 dict(model=name, joint="hinge", mode="force", target=profile(0), k=k, d=d,
                                      implicit_mass=inertia if isaac_matched else 0)))
            world.bodies.extend((dict(model=name), dict(model=name, link="arm")))
            trials.append(dict(K=k, D=d, inertia=inertia, accel=a, stored_K=stored))
    hierarchy = []
    for i, recipe in enumerate(("physics", "teleport")):
        name = f"nested_base_{i}"
        content = link("body", 1, gravity=False)
        content += '<model name="nested_arm"><pose>0 0 -.4 0 0 0</pose>' + link("body", 2) + "</model>"
        command = base_motion(5, warmup)
        y = 20 + 4*i
        base = dict(model=name)
        if recipe == "physics":
            content += joint("slide", "world", "body", "1 0 0")
            world.joints.append(slider(command, name))
        else:
            base.update(mode="teleport", motion=[command, profile(y), profile(.5), profile(0)])
        world.model(name, content, f"0 {y} .5 0 0 0")
        world.bodies.extend((base, dict(model=name, nested="nested_arm")))
        hierarchy.append(dict(base_driver=recipe))
    rows = world.run()
    times = [step * dt - warmup for step, _, _ in rows]
    peaks = []
    for i, point in enumerate(trials):
        a, k, d = (point[key] for key in ("accel", "K", "D"))
        angles = [j[2*i+1][0] for _, j, _ in rows]
        pairs = [(b[2*i], b[2*i+1]) for _, _, b in rows]
        ride = [abs(arm[0] + length * math.sin(angle) - base[0])
                for angle, (base, arm) in zip(angles, pairs)]
        travel = pairs[-1][0][0]
        arm_travel = pairs[-1][1][0] + length * math.sin(angles[-1])
        accels = [a if t <= .5 else -a if 1 < t <= 1.5 else 0 for t in times]
        reference = laws.pendulum_response(accels, mass, length, inertia, k, d, dt) if not isaac_matched else []
        peak_a = max(abs(q) for t, q in zip(times, angles) if t <= .5)
        peak_d = max(abs(q) for t, q in zip(times, angles) if 1 <= t <= 1.5)
        peaks.append(max(peak_a, peak_d))
        base_joint_error = max(abs(joints[2*i][0] - target(base_motion(a, warmup), tick * dt))
                               for tick, joints, _ in rows)
        point.update(base_travel_m=travel, arm_travel_m=arm_travel, follow_ratio=arm_travel/travel,
                     base_joint_track_max_m=base_joint_error, ride_error_report=readback_m(max(ride)),
                     velocity_recipe="world_joint_velocity_servo",
                     ride_error_max_m=max(ride), peak_dev_accel_rad=peak_a, peak_dev_decel_rad=peak_d,
                     peak_ref_rad=max(map(abs, reference), default=None), residual_rad=mean(abs(q) for t, q in zip(times, angles) if t > 2) if isaac_matched else angles[-1],
                     stable=all(math.isfinite(q) for q in angles))
    for i, point in enumerate(hierarchy, start=len(trials)):
        base, child = rows[-1][2][2*i:2*i+2]
        point.update(base_travel_m=base[0], arm_travel_m=child[0], follow_ratio=child[0]/base[0])
    return (dict(dt_s=dt, steps=world.steps, warmup_s=warmup, isaac_matched=isaac_matched), dict(
        revolute=trials, accel_monotonic=[dict(peak_ratio=peaks[i+1]/peaks[i]) for i in (0, 2)],
        hierarchy=dict(engine_mechanism="nested SDF model", compile_error=None, lanes=hierarchy)), [], [])
