# Planar chassis via ROS 2 velocity commands

The chassis is a free, gravity-disabled rigid body running Gazebo's VelocityControl system. The ROS 2 bridge forwards `geometry_msgs/msg/Twist` on `/cmd_vel` to Gazebo Transport. Each trial publishes a fixed body-frame twist at 40 Hz. The probe samples the next four seconds of motion from the first moving physics sample and compares the measured pose with continuous SE(2) integration.

| Trial | Forward velocity (m/s) | Angular velocity (rad/s) | Final position error (m) | Final heading error (rad) | Maximum height drift (m) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Straight | 0.5 | 0 | 0.00000008 | 0 | 0 |
| Arc | 0.5 | 0.5 | 0.007012 | 0.00000008 | 0 |

![Predicted and measured trajectories](planar-cmd-vel.png)

Build the probe and source ROS 2 Jazzy inside the Gazebo test image. Use an isolated `ROS_DOMAIN_ID` when running on a shared host.

```sh
python3 src/script/exp_planar_cmd_vel.py --out test/results/planar-cmd-vel.json
python3 src/script/record_law_videos.py --out .demo-artifacts/planar --item planar-cmd-vel
```

The [raw result](../../../test/results/planar-cmd-vel.json) includes sampled and expected poses. The arc error is consistent with applying the body-frame velocity at the step start on a 60 Hz physics grid.
