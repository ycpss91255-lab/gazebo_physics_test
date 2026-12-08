import argparse
import math
import os
import signal
from pathlib import Path
import subprocess
from threading import Event, Thread
from uuid import uuid4

from common import laws, schema
from common.probe import World, box, link

DT = 1 / 60
DURATION = 4
CASES = (("straight", (.5, 0, 0)), ("arc", (.5, 0, .5)))


def build_world():
    world = World(DT, DURATION + 4)
    world.real_time_factor = 1
    world.model("chassis", link("body", .0786, gravity=False, geometry=box(".30 .30 .15"))
                + '<plugin filename="gz-sim-velocity-control-system" '
                  'name="gz::sim::systems::VelocityControl"><topic>/cmd_vel</topic></plugin>',
                "0 0 .1 0 0 0")
    world.bodies.append(dict(model="chassis"))
    return world


def measure(rows, command, duration=DURATION, dt=DT):
    start = next((i for i, (_, _, bodies) in enumerate(rows) if bodies[0][7] > .01), None)
    steps = round(duration / dt)
    if start is None or start == 0 or len(rows) - start < steps:
        raise RuntimeError("Gazebo did not record a complete command interval")
    initial = rows[start - 1][2][0]
    trace = []
    for index, (_, _, bodies) in enumerate(rows[start:start + steps], 1):
        x, y, z, w, qx, qy, qz, *_ = bodies[0]
        yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz))
        pose = (x - initial[0], y - initial[1], yaw)
        t = index * dt
        expected = laws.integrate_twist((0, 0, 0), command, t, True)
        trace.append(dict(time_s=t, pose=pose, expected=expected,
                          height_error_m=abs(z - initial[2])))
    last = trace[-1]
    return dict(command=command, trace=trace,
                position_error_m=math.dist(last["pose"][:2], last["expected"][:2]),
                heading_error_rad=abs(last["pose"][2] - last["expected"][2]),
                max_height_error_m=max(row["height_error_m"] for row in trace))


def run_case(command, world=None):
    import rclpy
    from geometry_msgs.msg import Twist

    world = build_world() if world is None else world
    env = dict(os.environ, GZ_PARTITION=f"planar-{uuid4().hex}")
    world.partition = env["GZ_PARTITION"]
    message = Twist()
    message.linear.x, message.linear.y, message.angular.z = map(float, command)
    context = rclpy.Context()
    rclpy.init(context=context)
    node = rclpy.create_node("planar_experiment", context=context)
    publisher = node.create_publisher(Twist, "/cmd_vel", 10)
    stop = Event()

    def send():
        while not stop.wait(.025):
            publisher.publish(message)

    bridge = subprocess.Popen(
        ["ros2", "run", "ros_gz_bridge", "parameter_bridge",
         "/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist"], env=env, start_new_session=True,
    )
    worker = Thread(target=send)
    worker.start()
    try:
        return measure(world.run(), command)
    finally:
        stop.set()
        worker.join()
        os.killpg(bridge.pid, signal.SIGTERM)
        try:
            bridge.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(bridge.pid, signal.SIGKILL)
            bridge.wait()
        node.destroy_node()
        context.shutdown()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    measurements = [dict(case=name, **run_case(command)) for name, command in CASES]
    verdicts = []
    for row in measurements:
        name = row["case"]
        verdicts.extend([
            laws.below(f"{name} position", row["position_error_m"], .025),
            laws.below(f"{name} heading", row["heading_error_rad"], .02),
            laws.below(f"{name} height", row["max_height_error_m"], 1e-6),
        ])
    result = schema.gazebo_result("planar-cmd-vel", "exp_planar_cmd_vel",
                                 dict(dt_s=DT, duration_s=DURATION), dict(cases=measurements), verdicts)
    schema.write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
