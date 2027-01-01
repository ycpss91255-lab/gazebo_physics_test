import argparse
import json
import math
import os
from pathlib import Path
from statistics import mean
from uuid import uuid4
import xml.etree.ElementTree as ET

from common.probe import World, box, link, profile
from common.schema import run_env
from common.visual import camera
from exp_tb3_open_loop import ENGINES, verify_engine

DT = 1/600
STEPS = 4000
WARMUP = 1200
WINDOW = 600
BAND = .25
RADIUS = .01905
ARM = .04
LIMITS = (.006, .006, .12)
WHEELS = ("left", "back", "right")
TARGETS = dict(left=[5, 0, 0], back=[0, 5, 0], right=[0, 0, 5],
               fixed_combined=[5]*3, combined=[5]*3)
GAIN = math.degrees(1000)
RIM_IZZ = 9.40333e-7
DRIVE = "implicit_velocity"


def model_path():
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    return root / "tmp/openbase-wheel-speed.sdf"


def simulate(engine, name, steps, domain, frames=None):
    if not 1 <= domain <= 101 or domain == 73 or os.environ.get("ROS_AUTOMATIC_DISCOVERY_RANGE") != "LOCALHOST":
        raise ValueError("require isolated ROS domain and LOCALHOST discovery")
    fixed = name == "fixed_combined"
    warmup = 0 if fixed else WARMUP
    model = ET.parse(model_path()).find("model")
    ET.SubElement(model, "pose").text = f"0 0 {.035 if fixed else .025} 0 0 0"
    if fixed:
        anchor = ET.SubElement(model, "joint", name="anchor", type="fixed")
        ET.SubElement(anchor, "parent").text = "world"
        ET.SubElement(anchor, "child").text = "base_link"
    world = World(DT, (steps + warmup)*DT)
    world.partition = f"openbase-{uuid4().hex}"
    world.sim_options = ("--physics-engine", f"gz-physics-{ENGINES[engine]}-plugin", "-v", "4")
    world.models.append(ET.tostring(model, encoding="unicode"))
    world.model("ground", link("body", 1, geometry=box("10 10 0.1"), mu=1),
                "0 0 -0.05 0 0 0", static=True)
    for wheel, speed in zip(WHEELS, TARGETS[name]):
        world.joints.append(dict(model="open_base", joint=wheel+"_rim_joint",
                                 target=profile(0, speed=speed, start=warmup*DT),
                                 mode=DRIVE if speed else "observe", d=GAIN, implicit_mass=RIM_IZZ))
    world.bodies.append(dict(model="open_base", link="base_link", mode="observe_twist"))
    for body in model.findall("link"):
        if body.get("name") != "base_link":
            world.bodies.append(dict(model="open_base", link=body.get("name"), partner="ground"))
    if frames:
        frames.mkdir(parents=True)
        if engine == "bullet-featherstone" and not fixed:
            eye, look = (-.15, -.43, .44), (-.15, 0, .02)
        else:
            eye, look = (.09, -.21, .23), (0, 0, .02)
        camera(world, frames, eye, look, (640, 480), .83, 60, stamped=True)
        world.camera_output = frames
    rows = world.run(timeout=1200, headless_rendering=bool(frames), env=dict(os.environ, ROS_DOMAIN_ID=str(domain)),
                     check_stdout=lambda output: verify_engine(output, engine))
    return rows[warmup:], dict(ros_domain_id=domain, gz_partition=world.partition)


def sample(joints, bodies):
    base = bodies[0]
    w, x, y, z = base[3:7]
    yaw = math.atan2(2*(w*z + x*y), 1 - 2*(y*y + z*z))
    c, s = math.cos(yaw), math.sin(yaw)
    vx, vy = base[9], base[12]
    return [*(joint[1] for joint in joints), c*vx + s*vy, c*vy - s*vx, base[15],
            base[2], int(any(body[8] for body in bodies[1:]))]


def predict(speeds):
    left, back, right = speeds
    return [RADIUS*(2*back-left-right)/3, RADIUS*(right-left)/math.sqrt(3),
            RADIUS*sum(speeds)/(ARM*3)]


def measure(name, rows):
    target = TARGETS[name]
    trace = [[round(value, 9) for value in sample(joints, bodies)] for _, joints, bodies in rows]
    columns = list(zip(*trace))
    wheels = [mean(col[-WINDOW:]) for col in columns[:3]]
    twist = [mean(col[-WINDOW:]) for col in columns[3:6]]
    settling = []
    for speed, values in zip(target, columns):
        if speed:
            last = max((i for i, v in enumerate(values, 1) if abs(v-speed) > BAND), default=0)
            settling.append((last+1)/600 if last < STEPS else None)
    laws = {}
    if name != "fixed_combined":
        for key, speeds in (("nominal", target), ("readback", wheels)):
            prediction = predict(speeds)
            error = [v-p for v, p in zip(twist, prediction)]
            laws[key] = {"prediction": prediction, "error": error,
                         "pass": all(abs(e) <= t for e, t in zip(error, LIMITS))}
    contact = mean(columns[7])
    return dict(target_radps=target, wheel_mean_radps=wheels, mean_body_twist=twist,
                settling_s=settling, attained=all(t is not None and t <= (STEPS-WINDOW+1)/600
                                                for t in settling),
                wheel_floor_contact_fraction=contact,
                contact_pass=contact == 0 if name == "fixed_combined" else contact > .95,
                laws=laws, trace=trace)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    if not model_path().is_file():
        print("openbase-wheel-speed: needs local models (tmp/openbase-wheel-speed.sdf)")
        return
    env = run_env()
    env.pop("gz_partition", None)
    domain = int(env.pop("ros_domain_id", "0"))
    if not 1 <= domain <= 92 or domain <= 73 <= domain+9:
        parser.error("use LOCALHOST and ten available consecutive domains in 1..101 excluding 73")
    env["worlds"] = {}
    engines = {key: dict(plugin=ENGINES[key], cases={}) for key in ENGINES}
    env["load_1m_before"] = os.getloadavg()[0]
    for name in TARGETS:
        for engine, data in engines.items():
            label = engine+"-"+name
            print(label, flush=True)
            directory = args.frames.resolve()/label if args.frames and "combined" in name else None
            rows, settings = simulate(engine, name, STEPS, domain, directory)
            case = measure(name, rows)
            data["cases"][name] = case
            print(case["wheel_mean_radps"], case["settling_s"], case["mean_body_twist"], flush=True)
            env["worlds"][label] = settings
            domain += 1
    env["load_1m_after"] = os.getloadavg()[0]
    if args.frames:
        log = Path.home() / ".gz/rendering/ogre2.log"
        env["renderer"] = next(line.split("GL_RENDERER = ")[1] for line in log.read_text().splitlines()
                               if "GL_RENDERER = " in line)
    save(args.out, env, engines)


def save(path, env, engines):
    versions = {key: env[key] for key in ("gz_sim", "gz_physics")}
    params = dict(dt_s=DT, steps=STEPS, grounded_warmup_steps=WARMUP, window_steps=WINDOW,
                  wheel_order=WHEELS, wheel_units="rad/s", radius_m=RADIUS, arm_m=ARM,
                  settling_band_radps=BAND, twist_tolerance=LIMITS,
                  drive_mode=DRIVE, implicit_mass_kg_m2=RIM_IZZ, gain_nm_s_per_rad=GAIN,
                  trace_columns=[*WHEELS, "vx_mps", "vy_mps", "yaw_radps", "height_m", "wheel_contact"])
    path.parent.mkdir(parents=True, exist_ok=True)
    result = dict(isaac="Isaac data pending (paused)", engine_version=versions, run_env=env, params=params, engines=engines)
    encoded = json.dumps(result, separators=(",", ":"), allow_nan=False).replace("],[", "],\n[")
    path.write_text(encoded+"\n")


if __name__ == "__main__":
    main()
