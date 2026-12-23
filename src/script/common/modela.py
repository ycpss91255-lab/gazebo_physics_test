"""Primitive Model A chassis driving through a field of loose bodies."""
import hashlib
import json
import math
import os
from statistics import mean
from xml.etree import ElementTree as ET

from .l2 import ground, pose_errors
from .probe import ROOT, World, box, joint, link, profile, readback_m

WARMUP_S = 2

PARTS = (
    ("chassis", (0, 0, .5), (1.5, 1, 1)),
    ("mast_lower", (.85, 0, 1.40), (.15, .4, 1.8)),
    ("mast_upper", (.85, 0, 1.30), (.13, .35, 1.6)),
    ("carriage", (.95, 0, .075), (.08, .6, .15)),
    ("fork_left", (1.50, -.20, .075), (1, .08, .05)),
    ("fork_right", (1.50, .20, .075), (1, .08, .05)),
)
CLUTTER = (
    ("light_a", "path", (2.4, .55, .12), (.22,)*3, .5),
    ("light_b", "path", (2.7, -.55, .12), (.22,)*3, .5),
    ("medium_a", "path", (3.1, .95, .16), (.32,)*3, 5),
    ("heavy_backstop", "backstop", (5.6, 0, .30), (.5, .5, .6), 50),
    ("baffle_wall", "baffle", (6.6, 0, .35), (.15, 2, .7), 30),
    ("drop_a", "drop", (-1.8, 3.2, 1), (.3,)*3, 2),
    ("drop_b", "drop", (.4, -3.4, 1.25), (.3,)*3, 2),
    ("drop_c", "drop", (1.6, 4.1, .85), (.25,)*3, 1),
)


def pose(position):
    return " ".join(map(str, (*position, 0, 0, 0)))


def size(dimensions):
    return box(" ".join(map(str, dimensions)))


def path(t):
    def blend(fraction):
        u = max(0, min(1, fraction))
        return u*u*(3-2*u)

    yaw = math.pi / 3 * blend((t - 8) / 20)
    return (2.5 * blend(t / 8) + 4 * math.sin(yaw), 4 * (1-math.cos(yaw)), yaw)


def pallet():
    pieces = []
    for z in (-.065, .065):
        pieces.append(((0, 0, z), (1.2, .8, .03)))
    for x in (-.5, .5):
        for y in (-.3, .3):
            pieces.append(((x, y, 0), (.1, .1, .1)))
    content = link("body", 15, inertia=2)
    shapes = []
    for i, (origin, dimensions) in enumerate(pieces):
        geometry = size(dimensions)
        shapes.append(f"""<collision name="piece_{i}"><pose>{pose(origin)}</pose><geometry>{geometry}</geometry>
        <surface><friction><ode><mu>.5</mu><mu2>.5</mu2></ode></friction></surface></collision>
        <visual name="piece_{i}"><pose>{pose(origin)}</pose><geometry>{geometry}</geometry></visual>""")
    return content.replace("</link>", "".join(shapes) + "</link>")


def build_world(isaac_matched=False, asset=None, *, stock_cli=False):
    dt = 1/60 if isaac_matched else .001
    world = World(dt, 42)
    converted = {}
    if asset is None:
        ground(world)
    else:
        world.direct_server = not stock_cli
        converted = {model.attrib["name"]: model for model in ET.parse(asset).findall("world/model")}
        world.models.append(ET.tostring(converted["ground"], encoding="unicode"))
    targets = [path(step * dt - WARMUP_S) for step in range(world.steps + 1)]
    content = link("body", 1e7, inertia=1e6, gravity=False)
    parent = "world"
    for index, (child, axis) in enumerate((("axis_x", "1 0 0"), ("axis_y", "0 1 0"), ("body", "0 0 1"))):
        if child != "body":
            content += link(child, 1, gravity=False)
        name = f"drive_{index}"
        content += joint(name, parent, child, axis, "revolute" if index == 2 else "prismatic")
        world.joints.append(dict(model="forklift", joint=name, mode="servo",
                                 target=profile(0, period=dt, samples=[item[index] for item in targets])))
        parent = child
    if asset is None:
        parts = [(name, link(name, 1, geometry=size(dimensions), pose=pose(origin), gravity=False, bits=2))
                 for name, origin, dimensions in PARTS]
    else:
        parts = [(part.attrib["name"], ET.tostring(part, encoding="unicode"))
                 for part in converted["forklift"].findall("link")]
    for name, shape in parts:
        content += shape + joint(f"{name}_mount", "body", name, kind="fixed")
    world.model("forklift", content)
    world.bodies.append(dict(model="forklift"))
    for name, role, origin, dimensions, mass in CLUTTER:
        if asset is None:
            inertia = mass * sum(d*d for d in dimensions) / 18
        else:
            a, b, c = dimensions
            inertia = tuple(mass * (u*u + v*v) / 12 for u, v in ((b, c), (a, c), (a, b)))
        world.model(name, link("body", mass, geometry=size(dimensions), inertia=inertia), pose(origin))
        world.bodies.append(dict(model=name, linear_drag_N_s_per_m=.2 * mass if asset else 0))
    if asset is None:
        world.model("pallet", pallet(), pose((3.5, 0, .08)))
        pallet_mass = 15
    else:
        world.models.append(ET.tostring(converted["pallet"], encoding="unicode"))
        pallet_mass = float(converted["pallet"].findtext("link/inertial/mass"))
    world.bodies.append(dict(model="pallet"))
    if asset is not None:
        world.bodies.extend(dict(model="forklift", link=name) for name, _ in parts)
    return world, targets, pallet_mass


def cube_tracking(rows, targets, parts):
    tracking = []
    for index, (name, (rx, ry, rz)) in enumerate(parts):
        errors = []
        for step, _, bodies in rows:
            x, y, yaw = targets[step]
            cosine, sine = math.cos(yaw), math.sin(yaw)
            expected = (x + rx * cosine - ry * sine, y + rx * sine + ry * cosine, rz)
            errors.append(pose_errors(bodies[index], expected, yaw))
        distance, angle = zip(*errors)
        peak_distance, peak_angle = max(distance), max(angle)
        tracking.append(dict(cube=name, max_pos_track_err_m=peak_distance,
                             mean_pos_track_err_m=mean(distance), max_ang_track_err_deg=peak_angle,
                             tracks_exact=peak_distance < 1e-4 and peak_angle < 1e-2))
    return tracking


def drop_contact(rows, dt):
    index, dimensions = next((i, item[3]) for i, item in enumerate(CLUTTER, 1) if item[0] == "drop_b")
    heights = [sample[index][2] for _, _, sample in rows]
    rest = dimensions[2] / 2
    lowest = min(range(len(rows)), key=heights.__getitem__)
    depth = max(0, rest - heights[-1])
    first_drive = round(WARMUP_S / dt)
    return dict(rest_center_z_m=rest, tile_thickness_m=.02, minimum_z_m=heights[lowest],
                first_drive_step=rows[first_drive][0], first_drive_z_m=heights[first_drive],
                first_drive_penetration_m=max(0, rest - heights[first_drive]),
                minimum_z_step=rows[lowest][0], peak_penetration_m=max(0, rest - heights[lowest]),
                final_penetration_m=depth, final_vertical_speed_mps=(heights[-1] - heights[-2]) / dt,
                penetrating_at_end=depth > 1e-6)


def compare_archive(measurements):
    archive = json.loads((ROOT / "test/isaac_ref/94-modela-stability.json").read_text())
    reference = {row["name"].lower(): {key: row[key] for key in
                 ("displacement_m", "settle_mean_speed_mps", "final_z_m", "max_speed_mps")}
                 for row in archive["obstacles"]}
    measurements["isaac_reference"] = dict(
        version=archive["isaac_variant"], bodies=reference, chassis_lock=archive["chassis_lock"],
        max_abs_coord_m=archive["explosion_max_abs_coord_m"],
        peak_cube_error_m=max(c["max_pos_track_err_m"] for c in archive["cubes"]),
        time_series="Isaac data pending (paused)")
    differences = []
    for body in measurements["bodies"]:
        ref = reference[body["name"]]
        delta = dict(body=body["name"],
                     settle_speed_delta_mps=body["settle_speed_mps"] - ref["settle_mean_speed_mps"])
        if body["role"] == "drop":
            delta.update(final_z_delta_m=body["final_z_m"] - ref["final_z_m"],
                         description="Compare final height. Gazebo starts displacement after step 1, "
                                     "about 13.5 mm above the archived Isaac starting sample.")
        else:
            delta["displacement_delta_m"] = body["displacement_m"] - ref["displacement_m"]
        differences.append(delta)
    contact = measurements["drop_b_contact"]
    if contact["penetrating_at_end"]:
        differences.append(dict(body="drop_b", **contact,
                                description="DART leaves the cube penetrating the tile. Isaac ends at the "
                                            "surface. The 0.05 m/s threshold permits slow upward drift."))
    return differences


def measure(isaac_matched=False, asset=None, *, stock_cli=False, env=None):
    world, targets, pallet_mass = build_world(isaac_matched, asset, stock_cli=stock_cli)
    dt = world.dt
    if asset is not None:
        world.partition = (env or os.environ).get("GZ_PARTITION")
    rows = world.run() if env is None else world.run(env=env)
    errors = [pose_errors(b[0], (targets[step][0], targets[step][1], 0), targets[step][2]) for step, _, b in rows]
    # DART's generalized coordinates describe this exact SE(2) chain.
    # ECM world pose publication can quantize translations of order 1 µm.
    joint_error = max(math.hypot(j[0][0] - targets[step][0], j[1][0] - targets[step][1])
                      for step, j, _ in rows)
    joint_angle_error = max(math.degrees(abs(j[2][0] - targets[step][2]))
                            for step, j, _ in rows)
    chassis = dict(track_pos_max_m=joint_error, track_ang_max_deg=joint_angle_error,
                   tracking_source="DART generalized x, y and yaw",
                   link_pose_track_ang_max_deg=max(a for _, a in errors),
                   z_drift_report=readback_m(max(abs(b[0][2]) for _, _, b in rows)),
                   link_pose_track_pos_max_m=max(p for p, _ in errors),
                   z_drift_m=max(abs(b[0][2]) for _, _, b in rows),
                   roll_max_deg=max(abs(math.degrees(2*math.asin(b[0][4]))) for _, _, b in rows),
                   pitch_max_deg=max(abs(math.degrees(2*math.asin(b[0][5]))) for _, _, b in rows))
    bodies = []
    initial = [item[:3] for item in rows[0][2]]
    warmup_steps = round(WARMUP_S / dt)
    settle_start = warmup_steps + int(.70 * (world.steps - warmup_steps))
    differences = []
    tail = rows[-round(8 / dt):]
    names = [(name, role) for name, role, *_ in CLUTTER] + [("pallet", "pallet")]
    for index, (name, role) in enumerate(names, start=1):
        if asset is None:
            settled = mean(sample[index][7] for _, _, sample in tail)
        else:
            speeds = [math.dist(a[2][index][:3], b[2][index][:3]) / dt for a, b in zip(rows, rows[1:])]
            settled = mean(speeds[settle_start - 1:])
        bodies.append(dict(name=name, role=role, displacement_m=math.dist(initial[index], rows[-1][2][index][:3]),
                           settle_speed_mps=settled, settled=settled < .05))
        if asset is not None:
            bodies[-1].update(start_z_m=initial[index][2], max_speed_mps=max(speeds),
                              final_z_m=rows[-1][2][index][2])
    bound = max(abs(value) for _, _, b in rows for body in b for value in body[:3])
    measurements = dict(chassis=chassis, bodies=bodies, pallet_displacement_m=bodies[-1]["displacement_m"],
                        max_abs_coord_m=bound, stable=math.isfinite(bound) and bound < 1000)
    if asset is not None:
        forklift = next(model for model in world.models if model.startswith('<model name="forklift"'))
        part_links = ET.fromstring(forklift).findall("link")[3:]
        parts = [("body" if part.attrib["name"] == "chassis" else part.attrib["name"],
                  tuple(map(float, part.findtext("pose").split()[:3]))) for part in part_links]
        part_rows = [(step, joints, sample[len(names) + 1:]) for step, joints, sample in rows]
        cubes = cube_tracking(part_rows, targets, parts)
        locked = (chassis["z_drift_m"] < 1e-4 and chassis["roll_max_deg"] < 1e-2
                  and chassis["pitch_max_deg"] < 1e-2)
        finite = all(math.isfinite(value) for _, _, sample in rows for body in sample for value in body[:8])
        no_explosion = finite and bound < 1000
        tracks = all(cube["tracks_exact"] for cube in cubes)
        settles = all(body["settled"] for body in bodies)
        measurements["trace_sha256"] = hashlib.sha256(json.dumps(rows).encode()).hexdigest()
        measurements.update(cubes=cubes, chassis_locked=locked, no_explosion=no_explosion,
                            all_cubes_track_exact=tracks, all_obstacles_settled=settles,
                            stable=no_explosion and tracks and settles and locked)
        measurements["drop_b_contact"] = drop_contact(rows, dt)
        measurements["settle_definition"] = "Mean readback speed below 0.05 m/s over the last 30% of drive. This permits residual motion and penetration."
        if isaac_matched:
            differences = compare_archive(measurements)
    params = dict(dt_s=dt, steps=world.steps, warmup_s=WARMUP_S, pallet_mass_kg=pallet_mass, mu=.5,
                  velocity_recipe="world_joint_velocity_servo", isaac_matched=isaac_matched)
    if asset is not None:
        params["fixture"] = "converted"
    return params, measurements, [], differences
