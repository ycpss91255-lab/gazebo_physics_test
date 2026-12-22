# Planar chassis via ROS 2 velocity commands

The 0.30 × 0.30 × 0.15 m box drops 25 mm onto a flat floor under gravity. After one second a separate ROS 2 process publishes 40 twists at 10 Hz over four simulated seconds. Gazebo VelocityControl drives the free chassis through the ROS bridge. The probe checks contact and center height during the last 0.25 s of settling and throughout motion.

The box approximates OpenBase without requiring a local model. Isaac's standalone planar test sets the pose kinematically, and the other OpenBase script frees the wheel drives. Sliding a box with friction 0.5 instead removed about 0.0818 m/s per 60 Hz step (μgΔt), leaving only 1.665 m of straight travel. Both surfaces now use `mu = mu2 = 0` with zero restitution. This preserves normal contact and isolates velocity tracking from sliding drag.

| Trial | Forward / yaw rate | Contact samples, settle / command | Final position error | Final heading error | Isaac |
| --- | --- | ---: | ---: | ---: | --- |
| Straight | 0.5 m/s, 0 rad/s | 15/15 · 240/240 | 8.33 mm | < 0.000001 rad | Isaac data pending (paused) |
| Arc | 0.5 m/s, 0.5 rad/s | 15/15 · 240/240 | 14.71 mm | 0.00833 rad | Isaac data pending (paused) |

![Position and heading errors against integrated twist, plus chassis height over time](planar-cmd-vel.png)

All four tracking laws and 14 checks pass. Straight travel reaches 1.99167 m against 2.000 m predicted, consistent with one step of command latency. The dashed lines mark the 25 mm and 20 mrad error limits and the nominal 75 mm height. Shading shows the ±2 mm height tolerance. Both trials settled at 73.566 mm, stayed within 1.420 mm of nominal during motion and recorded publication intervals within 4 ns of 100 ms.

No archived Isaac planar trace is available. Gazebo Sim 8.11.0 with DART ran on a local WSL2 workstation (NUCs offline). The host GPU was NVIDIA GeForce RTX 5070 Ti. The recording container used the software renderer `llvmpipe (LLVM 20.1.2, 256 bits)`.

[Result JSON](../../../test/results/planar-cmd-vel.json) · [60 fps recording proof](../../../test/results/planar-cmd-vel-video.json) · [Reproduction commands](../REPRODUCE.md#planar-chassis-via-ros-2)
