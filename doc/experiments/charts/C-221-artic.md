# C-221 floating articulation

The Gazebo DART experiment connects a free two-link assembly to a prescribed moving anchor through a detachable fixed joint. The internal fixed joint connects the child to the base. The steering joint prescribes anchor translation at 0.5 m/s after a 1.5 s settling interval. The child mass is half the base mass.

| Engine | Base mass (kg) | Peak seam give (m) | Follow ratio | Outcome |
| --- | ---: | ---: | ---: | --- |
| Gazebo Harmonic / DART | 1 | below 0.000001 | 1.000 | Completed |
| Gazebo Harmonic / DART | 10 | below 0.000001 | 1.000 | Completed |
| Gazebo Harmonic / DART | 100 | below 0.000001 | 1.000 | Completed |
| Gazebo Harmonic / DART | 1000 | below 0.000001 | 1.000 | Completed |
| Isaac 6.0.1 | 1–1000 | N/A | N/A | Native crash |
| Isaac 6.2.0 | 1–1000 | N/A | N/A | Catchable articulation setup error |

![Anchor and articulated base travel versus time](artic-travel.png)

Gazebo samples and solver version are in [C-221-artic.json](../../../test/results/C-221-artic.json). The simulated positions of the anchor and base overlap on the chart. The Isaac outcome is documented in the [reference experiment](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e8324/src/script/exp_l2_loop_joint_boundary.py).
