import argparse
import math
import os
from pathlib import Path
from random import SystemRandom
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory
from uuid import uuid4

from common import laws, schema
from common.probe import World, box, link

GZ_EXCLUDED_ROS_DOMAINS = frozenset({73})

DT = 1 / 60
DURATION = 4
SETTLE = 1
SETTLE_CHECK = .25
PUBLISH_HZ = 10
SPAWN_HEIGHT = .1
HALF_HEIGHT = .075
HEIGHT_TOLERANCE = .002
REST_SPEED = .01
FRICTION = 0.0
CASES = (("straight", (.5, 0, 0)), ("arc", (.5, 0, .5)))


def build_world():
    world = World(DT, SETTLE + DURATION + 3)
    world.real_time_factor = 1
    world.model("chassis", link("body", .0786, geometry=box(".30 .30 .15"), mu=FRICTION)
                + '<plugin filename="gz-sim-velocity-control-system" '
                  'name="gz::sim::systems::VelocityControl"><topic>/cmd_vel</topic></plugin>',
                f"0 0 {SPAWN_HEIGHT} 0 0 0")
    world.model("ground", link("body", 1, geometry=box("300 300 .1"), mu=FRICTION),
                "0 0 -.05 0 0 0", static=True)
    world.bodies.append(dict(model="chassis", partner="ground"))
    return world


def yaw(body):
    w, x, y, z = body[3:7]
    return math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z))


def measure(rows, command, *, start, duration=DURATION, dt=DT):
    steps = round(duration / dt)
    settle_steps = max(1, round(SETTLE_CHECK / dt))
    if start < 1 or len(rows) - start < steps:
        raise RuntimeError("Gazebo did not record a complete command interval")
    settled = [bodies[0] for _, _, bodies in rows[max(0, start - settle_steps):start]]
    initial = settled[-1]
    initial_yaw = yaw(initial)
    c, s = math.cos(initial_yaw), math.sin(initial_yaw)
    trace = []
    for index, (_, _, bodies) in enumerate(rows[start:start + steps], 1):
        body = bodies[0]
        x, y, z = body[:3]
        dx, dy = x - initial[0], y - initial[1]
        pose = (c*dx + s*dy, -s*dx + c*dy, math.remainder(yaw(body) - initial_yaw, math.tau))
        t = index * dt
        expected = laws.integrate_twist((0, 0, 0), command, t, True)
        trace.append(dict(time_s=t, pose=pose, expected=expected, height_m=z,
                          height_error_m=abs(z - HALF_HEIGHT), ground_contact=bool(body[8])))
    last = trace[-1]
    return dict(command=command, command_start_sim_s=start * dt, trace=trace,
                settled_height_m=initial[2],
                settled_max_height_error_m=max(abs(body[2] - HALF_HEIGHT) for body in settled),
                settled_max_speed_mps=max(body[7] for body in settled),
                settled_contact_samples=sum(bool(body[8]) for body in settled),
                settled_samples=len(settled),
                command_contact_samples=sum(row["ground_contact"] for row in trace),
                position_error_m=math.dist(last["pose"][:2], last["expected"][:2]),
                heading_error_rad=abs(math.remainder(last["pose"][2] - last["expected"][2], math.tau)),
                max_height_error_m=max(row["height_error_m"] for row in trace))


def ground_checks(name, row):
    return [
        laws.near(f"{name} settled contact samples", row["settled_contact_samples"], row["settled_samples"], 0),
        laws.below(f"{name} settled speed", row["settled_max_speed_mps"], REST_SPEED),
        laws.below(f"{name} settled height error", row["settled_max_height_error_m"], HEIGHT_TOLERANCE),
        laws.near(f"{name} command contact samples", row["command_contact_samples"], len(row["trace"]), 0),
        laws.below(f"{name} command height error", row["max_height_error_m"], HEIGHT_TOLERANCE),
    ]


def stop_process(process):
    if process.poll() is None:
        os.killpg(process.pid, signal.SIGTERM)
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()


def run_case(command, domain=None):
    if domain is None:
        rng = SystemRandom()
        domain = rng.randint(1, 101)
        while domain in GZ_EXCLUDED_ROS_DOMAINS:
            domain = rng.randint(1, 101)
    elif int(domain) in GZ_EXCLUDED_ROS_DOMAINS:
        raise ValueError(f"ROS_DOMAIN_ID={domain} is excluded")
    world = build_world()
    env = dict(os.environ, ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
               GZ_PARTITION=f"planar-{uuid4().hex}")
    world.partition = env["GZ_PARTITION"]
    jazzy = ["bash", "-ec", 'source /opt/ros/jazzy/setup.bash && exec "$@"', "bash"]
    bridge = subprocess.Popen(
        [*jazzy, "ros2", "run", "ros_gz_bridge", "parameter_bridge",
         "/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist", "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
         "--ros-args", "--log-level", "warn"], env=env, start_new_session=True,
    )
    try:
        with TemporaryDirectory(prefix="planar-publisher-") as directory:
            stamps_path = Path(directory) / "stamps"
            publisher = subprocess.Popen(
                [*jazzy, sys.executable, str(Path(__file__).with_name("planar_cmd_vel_publisher.py")),
                 str(stamps_path), str(DT), str(SETTLE), str(DURATION), str(PUBLISH_HZ), *map(str, command)],
                env=env, start_new_session=True,
            )
            try:
                rows = world.run(env=env)
            finally:
                stop_process(publisher)
            stamps = [int(stamp) for stamp in stamps_path.read_text().splitlines()] if stamps_path.exists() else []
    finally:
        stop_process(bridge)
    if not stamps:
        raise RuntimeError("No /cmd_vel publications recorded")
    start = round(stamps[0] / (1e9 * DT))
    return dict(**measure(rows, command, start=start), publish_sim_time_ns=stamps,
                run_env=dict(ros_domain_id=domain, gz_partition=world.partition))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    available = [domain for domain in range(1, 102) if domain not in GZ_EXCLUDED_ROS_DOMAINS]
    domains = SystemRandom().sample(available, len(CASES))
    measurements = [dict(case=name, **run_case(command, domain))
                    for (name, command), domain in zip(CASES, domains)]
    environments = {row["case"]: row.pop("run_env") for row in measurements}
    checks = []
    tracking_laws = []
    for row in measurements:
        name = row["case"]
        checks.extend(ground_checks(name, row))
        stamps = row["publish_sim_time_ns"]
        checks.extend([
            laws.near(f"{name} command publications", len(stamps), DURATION * PUBLISH_HZ, 0),
            laws.below(f"{name} maximum publication period error",
                       max((abs((b - a) / 1e9 - 1 / PUBLISH_HZ) for a, b in zip(stamps, stamps[1:])), default=0),
                       DT + 1e-9),
        ])
        tracking_laws.extend([
            laws.below(f"{name} position", row["position_error_m"], .025),
            laws.below(f"{name} heading", row["heading_error_rad"], .02),
        ])
    result = schema.gazebo_result(
        "planar-cmd-vel", "exp_planar_cmd_vel",
        dict(dt_s=DT, duration_s=DURATION, settle_s=SETTLE, settle_check_s=SETTLE_CHECK,
             publish_hz=PUBLISH_HZ, spawn_height_m=SPAWN_HEIGHT, half_height_m=HALF_HEIGHT,
             height_tolerance_m=HEIGHT_TOLERANCE, ground_mu=FRICTION, chassis_mu=FRICTION),
        dict(cases=measurements, isaac="Isaac data pending (paused)"), tracking_laws, checks=checks,
    )
    result["run_env"].update(cases=environments, ros_automatic_discovery_range="LOCALHOST")
    schema.write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
