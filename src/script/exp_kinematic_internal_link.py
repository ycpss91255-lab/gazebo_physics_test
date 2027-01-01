import argparse
import hashlib
from itertools import accumulate
import math
import os
from pathlib import Path
import re
from uuid import uuid4

from common import laws
from common.schema import gazebo_result, write
from common.probe import World, box, joint, link, profile
from common.visual import camera, material

DT = 1 / 60
MASS = 2
LENGTH = .4
INERTIA = MASS * (.2**2 / 6 + LENGTH**2)
DAMPING = 1.5
ENGINES = ("dartsim", "bullet-featherstone")
SIDES = (("base", -.21, ".05 .45 .95 1"), ("child", .21, ".95 .27 .08 1"))


def motion(a):
    acc = [0] * 60 + [a] * 30 + [0] * 30 + [-a] * 30 + [0] * 60
    velocity = [v * DT for v in accumulate(acc)]
    position = [x * DT for x in accumulate(velocity)]
    return acc, velocity, position


def scene(engine, a, reroot):
    acc, velocity, position = motion(a)
    world = World(DT, len(acc) * DT)
    world.sim_options = ("--physics-engine", f"gz-physics-{engine}-plugin", "-v", "4")
    middle = material(link("middle", 1, geometry=box(".6 .6 .4")), ".08 .73 .54 1")
    drive = dict(model="chain", link="middle", mode="observe_twist")
    if reroot:
        middle = link("rail", 1) + joint("mount", "world", "rail", kind="fixed") + middle
        middle += joint("slide", "rail", "middle", "1 0 0")
        world.joints.append(dict(model="chain", joint="slide", mode="servo",
                                 target=profile(0, period=DT, samples=[0, *position])))
    else:
        middle = middle.replace("</link>", "<kinematic>true</kinematic></link>")
        drive.update(mode="velocity_only", motion=[profile(0, period=DT, samples=velocity),
                                                   profile(0), profile(0)])
    world.bodies.append(drive)
    links = {}
    hinges = ""
    for name, x, color in SIDES:
        cube = link(name, MASS, inertia=MASS * .2**2 / 6, geometry=box(".2 .2 .2"),
                    pose=f"{x} 0 -{LENGTH} 0 0 0")
        rod = f"""<visual name="rod"><pose>0 0 .2 0 0 0</pose>
            <geometry>{box(".035 .035 .4")}</geometry></visual>"""
        links[name] = material(cube.replace("</link>", rod + "</link>"), color)
        parent, child = ("base", "middle") if name == "base" and not reroot else ("middle", name)
        hinges += joint(name + "_pin", parent, child, "0 1 0", "revolute").replace(
            "<parent>", f'<pose relative_to="middle">{x} 0 0 0 0 0</pose><parent>')
        world.joints.append(dict(model="chain", joint=name + "_pin", mode="force",
                                 target=profile(0), d=DAMPING))
        world.bodies.append(dict(model="chain", link=name, mode="observe_twist"))
    order = [middle, links["base"]] if reroot else [links["base"], middle]
    world.model("chain", "".join(order) + links["child"] + hinges, "0 0 .5 0 0 0")
    return world


def capture_paths(directory):
    paths = sorted(directory.glob("*.ppm"), key=lambda p: int(p.stem))
    frames = [(round(int(p.stem) * 1e-9 / DT), p) for p in paths]
    clip = [(tick, p) for tick, p in frames if 61 <= tick <= 210]
    if [t for t, _ in clip] != list(range(61, 211)):
        raise RuntimeError(f"Incomplete camera sequence in {directory}")
    return [p for _, p in clip]


def measure(engine, a, topology, domain, frames):
    world = scene(engine, a, topology == "rerooted")
    world.partition = "internal-" + uuid4().hex
    env = dict(os.environ, ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST")
    directory = None
    if frames:
        directory = frames.resolve() / f"{engine}-{a}-{topology}"
        directory.mkdir(parents=True)
        camera(world, directory, (1.25, -3.7, 1.1), (1.25, 0, .1), (640, 320), 1, 0, stamped=True)
        world.camera_output = directory
        world.real_time_factor = .22

    def verify(output):
        plain = re.sub(r"\x1b\[[0-9;]*m", "", output)
        library = f"/libgz-physics-{engine}-plugin.so]"
        if not any("Loaded [gz::physics::" in line and library in line for line in plain.splitlines()):
            raise RuntimeError(f"Missing engine {engine}")

    rows = world.run(env=env, check_stdout=verify, headless_rendering=bool(directory),
                     validate_capture=(lambda _: capture_paths(directory)) if directory else None)
    lane = dict(engine=engine, accel_m_s2=a, topology=topology, trace=rows)
    if directory:
        lane["ppm_sha256"] = [hashlib.sha256(p.read_bytes()).hexdigest() for p in capture_paths(directory)]
    return lane, dict(ros_domain_id=domain, gz_partition=world.partition)


def collect(frames):
    lanes, runs = [], []
    domain = int(os.environ["ROS_DOMAIN_ID"])
    for a in (2, 5):
        for engine in ENGINES:
            for topology in ("internal", "rerooted"):
                while domain not in range(1, 102) or domain == 73:
                    domain = (domain + 1) % 102
                lane, run = measure(engine, a, topology, domain, frames)
                lanes.append(lane)
                runs.append(run)
                domain += 1
    return lanes, runs


def energy(q, speed):
    return .5 * INERTIA * speed**2 + MASS * laws.G * LENGTH * (1 - math.cos(q))


def evaluate(trace, a):
    acc, _, positions = motion(a)
    if [row[0] for row in trace] != list(range(1, len(acc) + 1)):
        raise ValueError("Incomplete physics samples")
    finite = all(math.isfinite(x) for _, joints, bodies in trace for state in joints + bodies for x in state)
    if not finite:
        raise ValueError("Nonfinite physics state")
    middle = [b[0] for _, _, b in trace]
    errors = [math.dist(b[:3], (x, 0, .5)) for b, x in zip(middle, positions)]
    rotation = max(2 * math.atan2(math.hypot(*b[4:7]), abs(b[3])) for b in middle)
    metrics = dict(finite=finite, max_error_m=max(errors), max_rotation_rad=rotation,
                   hold_drop_m=.5 - middle[59][2], stop_drift_m=math.dist(middle[149][:3], middle[-1][:3]),
                   x_error_m=max(abs(b[0] - x) for b, x in zip(middle, positions)))
    metrics["tracks"] = metrics["max_error_m"] <= 1e-6 and rotation <= 1e-6
    reference = laws.pendulum_response(acc, MASS, LENGTH, INERTIA, 0, DAMPING, DT)
    for i, (name, x, _) in enumerate(SIDES):
        gaps, angles, energies, excess = [], [], [], []
        work = last_sine = 0
        for tick, joints, bodies in trace:
            q, v = joints[-2 + i][:2]
            if name == "base" and len(joints) == 2:
                q, v = -q, -v
            bob = bodies[i + 1]
            w, u, v_y, z = bob[3:7]
            pin = (bob[0] + 2 * LENGTH * (u * z + w * v_y), bob[1] + 2 * LENGTH * (v_y * z - w * u),
                   bob[2] + LENGTH * (1 - 2 * (u**2 + v_y**2)))
            anchor = bodies[0]
            w, u, v_y, z = anchor[3:7]
            pivot = (anchor[0] + x * (1 - 2 * (v_y**2 + z**2)), anchor[1] + 2 * x * (u * v_y + w * z),
                     anchor[2] + 2 * x * (u * z - w * v_y))
            gaps.append(math.dist(pin, pivot))
            angles.append(q)
            energies.append(energy(q, v))
            work += MASS * LENGTH * acc[tick - 1] * (math.sin(q) - last_sine)
            last_sine = math.sin(q)
            excess.append(energies[-1] - work)
        metrics[name] = dict(max_gap_m=max(gaps), peak_accel_rad=max(angles[60:90]),
                             peak_brake_rad=min(angles[120:150]), final_rad=angles[-1],
                             max_law_error_rad=max(abs(q + ref) for q, ref in zip(angles, reference)),
                             peak_energy_J=max(energies), stop_energy_J=energies[149],
                             final_energy_J=energies[-1], excess_over_work_J=max(excess),
                             max_hold_gain_J=max(0, max(b - c for b, c in zip(energies[150:], energies[149:]))))
    return metrics


def verdicts(lanes):
    predictions, checks = [], []
    for lane in lanes:
        a = lane["accel_m_s2"]
        topology = lane["topology"]
        key = f'{lane["engine"]}_{topology}_{a}'
        m = lane["metrics"]
        checks.append(laws.verdict(key + "_finite", True, m["finite"], "required", m["finite"]))
        checks.append(laws.below(key + "_x", m["x_error_m"], 1e-6))
        for name, _, _ in SIDES:
            checks.append(laws.below(key + "_" + name + "_pin", m[name]["max_gap_m"], 2e-6))
        if topology == "internal":
            predictions.append(laws.near(key + "_gravity_leak", m["hold_drop_m"], laws.G * DT, .001))
            checks.append(laws.near(key + "_drop", m["max_error_m"], 210 * laws.G * DT**2, .001))
            continue
        checks.append(laws.verdict(key + "_pose", True, m["tracks"], "1 um and 1 urad", m["tracks"]))
        checks.append(laws.below(key + "_drift", m["stop_drift_m"], 1e-6))
        for name, _, _ in SIDES:
            side = m[name]
            prefix = key + "_" + name
            predictions.append(laws.below(prefix + "_pendulum", side["max_law_error_rad"], .06))
            checks.append(laws.below(prefix + "_energy_excess", side["excess_over_work_J"], 1e-5))
            checks.append(laws.below(prefix + "_hold_gain", side["max_hold_gain_J"], 1e-8))
            checks.append(laws.below(prefix + "_decay", side["final_energy_J"], .05 * side["stop_energy_J"]))
    return predictions, checks


def result(lanes, runs):
    for lane in lanes:
        lane["metrics"] = evaluate(lane["trace"], lane["accel_m_s2"])
    predictions, checks = verdicts(lanes)
    params = dict(dt_s=DT, steps=210, warmup_s=1, accel_m_s2=[2, 5], length_m=LENGTH,
                  mass_kg=MASS, inertia_kg_m2=INERTIA, damping_Nms_rad=DAMPING)
    data = gazebo_result("kinematic-internal-link", Path(__file__).stem, params,
                         dict(lanes=lanes, isaac="Isaac data pending (paused)"), predictions, checks=checks,
                         differences=["The internal SDF flag and link twist do not hold height under gravity."])
    data["engine_version"]["physics_plugin"] = list(ENGINES)
    data["run_env"]["runs"] = runs
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    before = os.getloadavg()[0] if args.frames else None
    data = result(*collect(args.frames))
    if args.frames:
        renderer = next(line.split("=", 1)[1].strip() for log in (Path.home() / ".gz").rglob("ogre2.log")
                        for line in log.read_text().splitlines() if "GL_RENDERER =" in line)
        data["run_env"].update(renderer=renderer, load_1m=[before, os.getloadavg()[0]])
    write(args.out, data)
    return 0 if data["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
