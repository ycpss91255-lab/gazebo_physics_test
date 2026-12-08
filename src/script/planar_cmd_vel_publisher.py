import sys

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.qos import qos_profile_sensor_data
from rosgraph_msgs.msg import Clock


def main(path, dt, settle, duration, rate, vx, vy, wz):
    step_ns = float(dt) * 1e9
    next_step = round(float(settle) / float(dt))
    command_steps = round(float(duration) / float(dt))
    period_steps = round(1 / (float(rate) * float(dt)))
    end_step = None
    message = Twist()
    message.linear.x, message.linear.y, message.angular.z = map(float, (vx, vy, wz))
    rclpy.init(args=[])
    try:
        node = rclpy.create_node("planar_cmd_vel_publisher")
        publisher = node.create_publisher(Twist, "/cmd_vel", 10)
        with open(path, "w", buffering=1) as stamps:
            def on_clock(clock):
                nonlocal next_step, end_step
                stamp = clock.clock.sec * 1_000_000_000 + clock.clock.nanosec
                step = round(stamp / step_ns)
                if step < next_step or not publisher.get_subscription_count():
                    return
                if end_step is None:
                    end_step = step + command_steps
                    next_step = step
                if step < end_step:
                    publisher.publish(message)
                    stamps.write(f"{stamp}\n")
                    next_step += ((step - next_step) // period_steps + 1) * period_steps
                else:
                    publisher.publish(Twist())
                    node.destroy_subscription(clock_subscription)

            clock_subscription = node.create_subscription(Clock, "/clock", on_clock, qos_profile_sensor_data)
            try:
                rclpy.spin(node)
            except ExternalShutdownException:
                pass
            finally:
                node.destroy_node()
    finally:
        rclpy.try_shutdown()


if __name__ == "__main__":
    main(*sys.argv[1:])
