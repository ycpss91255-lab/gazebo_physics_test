"""Gazebo velocity-bearing and zero-velocity L2 recipes."""

import math

from .probe import box, joint, link, profile

L2_MASS_KG = 1e6
L2_INERTIA_KG_M2 = 1e5
VELOCITY_RECIPE = "free_link_state_overwrite"

AXES = ("1 0 0", "0 1 0", "0 0 1", "0 0 1")


def carrier(world, name, geometry, origin, motion, recipe, partner, mu=0.5):
    body = {"model": name, "partner": partner}
    pose = f"{origin[0]} {origin[1]} {origin[2]} 0 0 0"
    heavy = recipe in ("velocity", "nonstatic_teleport", "dynamic_pose")
    content = link("body", L2_MASS_KG if heavy else 1,
                   inertia=L2_INERTIA_KG_M2 if heavy else 0.1,
                   geometry=geometry, gravity=False, mu=mu, bits=2)
    if recipe == "servo":
        active = [i for i, command in enumerate(motion) if len(command) > 1]
        parent = "world"
        for index in active:
            child = "body" if index == active[-1] else f"axis_{index}"
            if child != "body":
                content += link(child, 0.01, inertia=0.001, gravity=False)
            name_joint = f"joint_{index}"
            content += joint(name_joint, parent, child, AXES[index],
                             "revolute" if index == 3 else "prismatic")
            world.joints.append(dict(model=name, joint=name_joint, target=motion[index], mode="servo"))
            parent = child
    else:
        mode = {"velocity": "overwrite", "dynamic_pose": "teleport"}.get(recipe, recipe)
        body.update(mode=mode, motion=[{**command, "offset": command["offset"] + offset}
                                       for command, offset in zip(motion, (*origin, 0))])
    world.model(name, content, pose, static=recipe == "teleport")
    world.bodies.append(body)


def payload(world, name, side, mass, origin, mu=0.5, damping=0):
    world.model(name, link("body", mass, inertia=mass * side**2 / 6,
                           geometry=box(f"{side} {side} {side}"), mu=mu, bits=3),
                " ".join(map(str, (*origin, 0, 0, 0))))
    world.bodies.append(dict(model=name, linear_drag_N_s_per_m=mass*damping))


def ground(world, mu=0.5):
    world.model("ground", link("floor", 1, geometry=box("300 300 0.1"), bits=1, mu=mu),
                "0 0 -0.05 0 0 0", static=True)


def linear(speed, warmup, duration):
    return [profile(0, speed=speed, start=warmup, duration=duration), *[profile(0) for _ in range(3)]]


def target(command, t):
    local = t - command.get("start", 0)
    if t >= command.get("end", math.inf) and "next" in command:
        return target(command["next"], t)
    if local < 0 or t >= command.get("end", math.inf):
        return command["offset"]
    elapsed = min(local, command.get("duration", math.inf))
    return (command["offset"] + command.get("step", 0)
            + command.get("speed", 0) * elapsed
            + 0.5 * command.get("acceleration", 0) * elapsed**2
            + command.get("amplitude", 0) * math.sin(command.get("omega", 0) * local))


def pose_errors(body, xyz, yaw):
    position = math.dist(body[:3], xyz)
    desired = (math.cos(yaw / 2), 0, 0, math.sin(yaw / 2))
    quaternion = body[3:7]
    chord = min(math.dist(quaternion, desired), math.dist(quaternion, [-q for q in desired]))
    return position, math.degrees(4 * math.asin(min(chord / 2, 1)))
