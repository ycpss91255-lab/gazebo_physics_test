"""Measure closed-loop wheel speed on the local Jetbot conversion."""

import argparse
import cmath
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import secrets
from statistics import fmean, pstdev
from uuid import uuid4
import xml.etree.ElementTree as ET

from common.probe import World, box, joint, link, profile
from common.schema import run_env

HZ, SETTLE, DURATION = 240, 1, 80
TARGET, LIMIT, LAG, ARMATURE = 10., .3, .05, .1
BAND, FLOOR = (12, 30), .01
GAINS = ((.005, .02), (.5, 2.))


def spectrum(speed, bins):
    window = [.5 - .5 * math.cos(math.tau * i / (len(speed) - 1)) for i in range(len(speed))]
    weight = sum(window)
    center = math.fsum(x * w for x, w in zip(speed, window)) / weight
    signal = [(x - center) * w for x, w in zip(speed, window)]
    return [2 * abs(sum(x * cmath.exp(-2j * math.pi * k * i / len(speed))
                        for i, x in enumerate(signal))) / weight for k in bins]


def summarize(trace, ki):
    speed = [fmean(pair) for pair in trace]
    bins = range(math.ceil(DURATION / BAND[1]), math.floor(DURATION / BAND[0]) + 1)
    amplitudes = spectrum(speed, bins)
    peak = max(amplitudes)
    period = DURATION / bins[amplitudes.index(peak)] if peak >= FLOOR else None
    radius = BAND[0] * HZ // 2
    peaks = [(i + 1) / HZ for i in range(radius, len(speed) - radius)
             if peak >= .5 and speed[i] > TARGET and speed[i-1] < speed[i] >= speed[i+1]
             and speed[i] == max(speed[i-radius:i+radius+1])]
    spacing = (peaks[-1] - peaks[0]) / (len(peaks) - 1) if len(peaks) > 1 else None
    prediction = math.tau * math.sqrt(ARMATURE / ki)
    windows = {}
    for start, end in ((10, 15), (60, 80)):
        wheels = list(zip(*trace[start*HZ:end*HZ]))
        windows[f"{start}_{end}s"] = dict(error_rad_s=[fmean(w) - TARGET for w in wheels],
                                          std_rad_s=[pstdev(w) for w in wheels])
    return dict(windows=windows, band_amplitude_rad_s=peak, band_period_s=period,
                oscillation=period is not None, peak_times_s=peaks, spacing_s=spacing,
                prediction_s=prediction, period_error_s=spacing - prediction if spacing else None)


def make_world(path, engine, n, kp, ki, frames=None):
    world = World(1 / (HZ * n), SETTLE + DURATION)
    plugin = "dartsim" if engine == "dart" else engine
    world.sim_options = ("--physics-engine", f"gz-physics-{plugin}-plugin")
    world.partition = f"jetbot-{uuid4().hex}"
    model = ET.parse(path).getroot()
    model.append(ET.fromstring(link("anchor", 1)))
    model.append(ET.fromstring("""
        <joint name="mount" type="fixed"><parent>world</parent><child>anchor</child></joint>"""))
    for name, parent, axis in (("travel", "anchor", "1 0 0"), ("heave", "travel", "0 0 1")):
        model.append(ET.fromstring(link(name, .001, inertia=1e-6, gravity=False)))
        model.append(ET.fromstring(joint(name + "_joint", parent, name, axis)))
    model.append(ET.fromstring(link("roll_stage", .001, inertia=1e-6, gravity=False)))
    model.append(ET.fromstring(joint("roll", "heave", "roll_stage", "1 0 0", "revolute")))
    model.append(ET.fromstring(joint("pitch", "roll_stage", "chassis", "0 1 0", "revolute")))
    for uri in model.findall(".//mesh/uri"):
        mesh = path.parent / uri.text
        if not mesh.is_file():
            raise FileNotFoundError(mesh)
        uri.text = mesh.resolve().as_uri()
    for side in ("left", "right"):
        wheel = model.find(f"link[@name='{side}_wheel']")
        for axis, factor in zip(("ixx", "iyy", "izz"), (.5, 1, .5)):
            element = wheel.find(f"inertial/inertia/{axis}")
            element.text = str(float(element.text) + factor * ARMATURE)
        world.joints.append(dict(model="jetbot", joint=side + "_wheel_joint", mode="velocity_pi",
                                 target=profile(0, start=SETTLE), target_velocity=TARGET,
                                 effort=LIMIT, lag=LAG, substeps=n, kp=kp, ki=ki))
        world.bodies.append(dict(model="jetbot", link=side + "_wheel", partner="ground"))
    ground = ET.fromstring(link("body", 1, geometry=box("100 100 .1")))
    for collision in model.findall(".//collision") + ground.findall("collision"):
        for surface in collision.findall("surface"):
            collision.remove(surface)
        collision.append(ET.fromstring("""<surface><friction>
            <ode><mu>1</mu><mu2>1</mu2></ode>
            <bullet><friction>1</friction><friction2>1</friction2></bullet>
            <torsional><coefficient>0</coefficient></torsional>
            </friction></surface>"""))
    if frames:
        attach_camera(world, model, ground, frames.resolve())
    world.model("ground", ET.tostring(ground, encoding="unicode"), "0 0 -.05 0 0 0", static=True)
    world.models.append(ET.tostring(model, encoding="unicode"))
    return world


def attach_camera(world, model, ground, frames):
    from common.visual import camera

    ET.SubElement(ground.find("visual"), "material").extend([
        ET.fromstring(f"<{k}>.6 .64 .7 1</{k}>") for k in ("ambient", "diffuse")])
    frames.mkdir(parents=True)
    camera(world, frames, (.28, -.42, .20), (0, 0, .048), (640, 360), .92, 60, stamped=True)
    scene = ET.fromstring("<root>" + world.systems.pop() + "</root>")
    mount = scene.find("model")
    scene.remove(mount)
    sensor = mount.find("link/sensor")
    sensor.append(mount.find("pose"))
    model.find("link[@name='chassis']").append(sensor)
    world.systems.extend(ET.tostring(node, encoding="unicode") for node in scene)
    world.camera_output = frames
    world.real_time_factor = .5
    for i in range(140):
        ground.append(ET.fromstring(f"""<visual name="stripe{i}">
            <pose>{i*.25} 0 .0501 0 0 0</pose>
            <geometry>{box(".008 4 .0001")}</geometry>
            <material><ambient>.1 .15 .2 1</ambient><diffuse>.1 .15 .2 1</diffuse></material></visual>"""))


def measure(world, n):
    rows = world.run(headless_rendering=bool(world.camera_output), timeout=1800)
    if any(step != i for i, (step, *_) in enumerate(rows, 1)):
        raise ValueError("Missing physics steps")
    trace = [[round(w[1], 8) for w in joints]
             for _, joints, _ in rows[(SETTLE * HZ + 1) * n - 1::n]]
    if len(trace) != HZ * DURATION or not all(math.isfinite(x) for pair in trace for x in pair):
        raise ValueError("Invalid velocity trace")
    rate = HZ * n
    loads = []
    for second in range(SETTLE, SETTLE + DURATION):
        samples = rows[second*rate:(second+1)*rate]
        loads.append([fmean(bodies[i][11] for _, _, bodies in samples) for i in (0, 1)])
    return trace, loads


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    parser.add_argument("--require-models", action="store_true")
    args = parser.parse_args(argv)
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    path = root / "tmp/gazebo_physics_test-182/jetbot.sdf"
    if not path.is_file():
        print("jetbot-240hz: needs local models (converted Jetbot 4.2)")
        return int(args.require_models)
    os.environ["ROS_AUTOMATIC_DISCOVERY_RANGE"] = "LOCALHOST"
    env = run_env()
    env["cases"] = []
    env["load1_before"] = os.getloadavg()[0]
    result = dict(run_env=env, model_sha256=sha256(path.read_bytes()).hexdigest(),
                  params=dict(target_rad_s=TARGET, control_hz=HZ, settle_s=SETTLE, duration_s=DURATION,
                              torque_limit_Nm=LIMIT, lag_s=LAG, caster_mu=1, armature_kg_m2=ARMATURE,
                              period_band_s=BAND, floor_rad_s=FLOOR),
                  isaac=dict(ros_error_rad_s=-1.16, approximate_period_s=20,
                             raw_trace="Isaac data pending (paused)"),
                  trace_columns=["left_rad_s", "right_rad_s"], measurements=[])
    domains = set(range(1, 102)) - {73, int(os.environ.get("ROS_DOMAIN_ID", 0))}
    for engine in ("dart", "bullet-featherstone"):
        for n in (1, 10):
            for kp, ki in GAINS:
                domain = secrets.choice(sorted(domains))
                domains.remove(domain)
                os.environ["ROS_DOMAIN_ID"] = str(domain)
                frames = args.frames if not result["measurements"] else None
                world = make_world(path, engine, n, kp, ki, frames)
                env["cases"].append(dict(ros_domain_id=domain, gz_partition=world.partition))
                print(engine, n, kp, flush=True)
                trace, loads = measure(world, n)
                metrics = summarize(trace, ki)
                print(metrics, flush=True)
                result["measurements"].append(dict(engine=engine, substeps=n, physics_hz=HZ*n,
                                                   kp=kp, ki=ki, metrics=metrics,
                                                   mean_normal_force_N_by_second=loads, trace=trace))
    env["load1_after"] = os.getloadavg()[0]
    if args.frames:
        logs = (Path.home() / ".gz").rglob("*.log")
        renderers = {line.split("=", 1)[1].strip() for log in logs
                     for line in log.read_text(errors="replace").splitlines()
                     if "GL_RENDERER" in line and "=" in line}
        env["renderer"], = renderers
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
