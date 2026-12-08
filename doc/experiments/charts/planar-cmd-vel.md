# Planar chassis via ROS 2 velocity commands

The free 0.30 × 0.30 × 0.15 m Gazebo chassis drops 25 mm from its spawn pose onto a flat floor. Gravity stays enabled while Gazebo VelocityControl drives the chassis. Both collision surfaces use `mu = mu2 = 0.5` and zero restitution. The box is a primitive surrogate for the Isaac OpenBase chassis and runs without local models.

A separate ROS 2 process publishes `geometry_msgs/msg/Twist` at 10 Hz on the simulation clock. After one second of settling, the bridge forwards the twist on `/cmd_vel` to Gazebo Transport. The probe checks all 15 samples from the last 0.25 s of settling and all 240 samples of the four-second command interval. Each sample must report chassis–floor contact and a center height within 2 mm of the nominal half-height of 75 mm. The height band accommodates the contact penetration measured by DART and rejects the original 25 mm hover.

| Trial | Twist (m/s, m/s, rad/s) | Settled height (mm) | Contact samples, settle / command | Max command height error (mm) | Final position error (m) | Final heading error (rad) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Straight | 0.5, 0, 0 | 73.566 | 15/15 · 240/240 | 1.419 | 0.3346 | < 0.000001 |
| Arc | 0.5, 0, 0.5 | 73.566 | 15/15 · 240/240 | 1.419 | 0.3464 | 0.02343 |

![Measured pose and chassis height versus integrated twist and nominal height](planar-cmd-vel.png)

The reference integrates the commanded body-frame twist. The straight trial ends at 1.665 m against a 2.000 m prediction. With friction at 0.5, both position errors exceed the original 25 mm tracking bound, and the arc heading error exceeds its 0.02 rad bound. The JSON preserves those failed tracking comparisons alongside the passing ground and publishing checks. Both trials recorded 40 commands, with publication intervals within 4 ns of 100 ms. [Result JSON](../../../test/results/planar-cmd-vel.json)

See the [reproduction commands](../REPRODUCE.md#planar-chassis-via-ros-2) for the experiment and 60 fps Gazebo recording.
