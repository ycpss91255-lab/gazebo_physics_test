import argparse
from math import acos, degrees, hypot, inf
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from common.l2 import ground
from common.probe import World, box, link
from common.schema import gazebo_result, write

ITEM = "convex-pocket"
DT = 1 / 60
STEPS = 210
HALF_SIZE = (.15, .2, .15)
DROP_Z = 1.1
ENTER_Z = .58
VOXEL_RESOLUTION = 500000
LANES = (
    ("hull", None, .75, .75),
    ("decomp_8", 8, .45, .4625),
    ("decomp_64", 64, .45, .4625),
)
BOXES = (
    ((0, 0, .15), (.5, .25, .15)),
    ((-.35, 0, .45), (.15, .25, .15)),
    ((.35, 0, .45), (.15, .25, .15)),
)
QUADS = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))


def write_pocket_mesh(path):
    vertices = []
    faces = []
    for (x, y, z), (hx, hy, hz) in BOXES:
        base = len(vertices)
        vertices.extend((x + sx * hx, y + sy * hy, z + sz * hz)
                        for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1))
        for a, b, c, d in QUADS:
            faces.extend(((base + a, base + b, base + c), (base + a, base + c, base + d)))
    write_obj(path, vertices, faces)


def write_obj(path, vertices, faces):
    with path.open("w") as stream:
        for x, y, z in vertices:
            print(f"v {x} {y} {z}", file=stream)
        for index, (a, b, c) in enumerate(faces, 1):
            ab = [second - first for first, second in zip(vertices[a], vertices[b], strict=True)]
            ac = [third - first for first, third in zip(vertices[a], vertices[c], strict=True)]
            normal = (ab[1] * ac[2] - ab[2] * ac[1], ab[2] * ac[0] - ab[0] * ac[2],
                      ab[0] * ac[1] - ab[1] * ac[0])
            length = hypot(*normal)
            if length == 0:
                raise ValueError("Pocket mesh has a degenerate face")
            print("vn", *(value / length for value in normal), file=stream)
            print(f"f {a + 1}//{index} {b + 1}//{index} {c + 1}//{index}", file=stream)


def build_world(directory, *, dt=DT):
    world = World(dt, STEPS * DT, sdf_version="1.11")
    ground(world)
    mesh = directory / "pocket.obj"
    write_pocket_mesh(mesh)
    uri = f"<uri>{mesh.as_uri()}</uri>"
    for index, (name, cap, _, _) in enumerate(LANES):
        y = 3 * index
        if cap is None:
            collision_mesh = f'<mesh optimization="convex_hull">{uri}</mesh>'
            visual_mesh = box("1 .5 .6")
            visual_pose = "0 0 .3 0 0 0"
        else:
            collision_mesh = f"""<mesh optimization="convex_decomposition">{uri}<convex_decomposition>
              <max_convex_hulls>{cap}</max_convex_hulls><voxel_resolution>{VOXEL_RESOLUTION}</voxel_resolution>
              </convex_decomposition></mesh>"""
            visual_mesh = f"<mesh>{uri}</mesh>"
            visual_pose = "0 0 0 0 0 0"
        obstacle = f"""<link name="body">
          <collision name="pocket"><geometry>{collision_mesh}</geometry>
            <surface><friction><ode><mu>.5</mu><mu2>.5</mu2></ode></friction></surface>
          </collision>
          <visual name="appearance"><pose>{visual_pose}</pose><geometry>{visual_mesh}</geometry></visual>
        </link>"""
        world.model(f"pocket_{name}", obstacle, f"0 {y} 0 0 0 0", static=True)
        world.model(f"probe_{name}", link("body", 1, geometry=box(".3 .4 .3")), f"0 {y} {DROP_Z} 0 0 0")
        world.bodies.append(dict(model=f"probe_{name}"))
    return world


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return y*k - z*j, z*i - x*k, x*j - y*i


def box_axes(pose):
    w, x, y, z = pose[3:7]
    return ((1 - 2*(y*y + z*z), 2*(x*y + w*z), 2*(x*z - w*y)),
            (2*(x*y - w*z), 1 - 2*(x*x + z*z), 2*(y*z + w*x)),
            (2*(x*z + w*y), 2*(y*z - w*x), 1 - 2*(x*x + y*y)))


def vertical_interval(triangle, axes, center):
    edges = [tuple(x - y for x, y in zip(vertex, triangle[i-1], strict=True))
             for i, vertex in enumerate(triangle)]
    directions = [*axes, cross(edges[0], edges[1])]
    directions.extend(cross(edge, axis) for edge in edges for axis in axes)
    low, high = -inf, inf
    for direction in directions:
        radius = sum(h * abs(dot(direction, axis))
                     for h, axis in zip(HALF_SIZE, axes, strict=True))
        projected = [dot(direction, vertex) - dot(direction, center) for vertex in triangle]
        a, b = min(projected) - radius, max(projected) + radius
        dz = direction[2]
        if abs(dz) < 1e-14:
            if a > 1e-14 or b < -1e-14:
                return None
            continue
        bounds = a / dz, b / dz
        low, high = max(low, min(bounds)), min(high, max(bounds))
        if low > high + 1e-12:
            return None
    return low, high


def support(triangles, pose):
    axes = box_axes(pose)
    center = pose[0], pose[1], 0
    intervals = (vertical_interval(triangle, axes, center) for triangle in triangles)
    return max(interval[1] for interval in intervals if interval is not None)


def height_breakdown(triangles, pose, contacts, predicted):
    level = support(triangles, [*pose[:3], 1, 0, 0, 0])
    posed = support(triangles, pose)
    depth = max(d / abs(nz) for d, nz in contacts if abs(nz) > 1e-9)
    tilt = degrees(acos(max(-1, min(1, box_axes(pose)[2][2]))))
    terms = dict(geometry=1000 * (level - predicted), pose=1000 * (posed - level),
                 contact=-1000 * depth, residual=1000 * (pose[2] - posed + depth))
    return dict(level_top_mm=1000 * (level - HALF_SIZE[2]), posed_center_mm=1000 * posed,
                tilt_deg=tilt, terms_mm=terms, gap_mm=1000 * (pose[2] - predicted),
                final_pose_xyz_wxyz=pose[:7], contacts_depth_m_normal_z=contacts)


def summarize(rows):
    heights = list(zip(*([body[2] for body in row[2]] for row in rows), strict=True))
    return [dict(lane=name, max_convex_hulls=cap,
                 probe_final_z_m=series[-1], entered_pocket=series[-1] < ENTER_Z,
                 predicted_center_z_m=predicted, isaac_center_z_m=isaac, trace_z_m=list(series))
            for (name, cap, predicted, isaac), series in zip(LANES, heights, strict=True)]


def measure(dt=DT):
    with TemporaryDirectory(prefix="gz-convex-pocket-") as directory:
        world = build_world(Path(directory), dt=dt)
        world.partition = os.environ.get("GZ_PARTITION")
        for body, (name, *_) in zip(world.bodies, LANES, strict=True):
            body.update(mode="mesh_support", partner=f"pocket_{name}")
        rows = world.run()
        points = summarize(rows)
        for point, first, last in zip(points, rows[0][2], rows[-1][2], strict=True):
            predicted = point["predicted_center_z_m"]
            point["height_breakdown"] = height_breakdown(first[13], last[:7], last[12], predicted)
            point["height_breakdown"]["final_vz_mm_s"] = 1000 * last[10]
            point["isaac_gap_mm"] = 1000 * (point["isaac_center_z_m"] - predicted)
            point["isaac_terms_mm"] = "Isaac data pending (paused)"
        return points


def main():
    parser = argparse.ArgumentParser(description="Measure whether the archived probe can enter a convex-decomposed pocket")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--fine-control", action="store_true")
    args = parser.parse_args()
    dt = .001 if args.fine_control else DT
    points = measure(dt)
    checks = [{"id": "probe_enters_when_pocket_survives",
               "value": [point["entered_pocket"] for point in points],
               "pass": [point["entered_pocket"] for point in points] == [False, True, True]}]
    expected = [point["predicted_center_z_m"] for point in points]
    actual = [point["probe_final_z_m"] for point in points]
    law = {"id": "resting_center_is_support_height_plus_half_height", "predicted": expected,
           "observed": actual, "tolerance_m": .025,
           "pass": all(abs(value - reference) <= .025 for value, reference in zip(actual, expected, strict=True))}
    data = gazebo_result(ITEM, Path(__file__).stem,
                         dict(dt_s=dt, steps=round(STEPS * DT / dt), drop_center_z_m=DROP_Z, slot_width_m=.4,
                              probe_width_m=.3, entry_threshold_m=ENTER_Z, voxel_resolution=VOXEL_RESOLUTION,
                              mesh_optimization="native"), dict(lanes=points), [law], checks=checks)
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
