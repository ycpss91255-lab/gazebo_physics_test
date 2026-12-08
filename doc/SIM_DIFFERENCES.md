# Simulator differences

## Evidence revisions

- Isaac `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`
- Gazebo `d59dbad15f43ff590ca9001c26f795abf0a46cf9`
- MuJoCo `c973e30df5f4d86d95128ba224101f2715abbef2`
- MuJoCo R14 ROS trace and tracking chart `e2b94c33fda12235b714c6afb580c46ba312e43f`

Law verdicts apply to each engine's recorded test. Agreement describes behavior across engines. Max − min is the absolute cross-engine spread for reported numeric observations in the row's units. `missing` marks an absent matching case. N/A marks an ungraded check. A dash marks an unavailable observation, prediction, or numeric spread.

## Roll-up

| Item | Isaac | Gazebo | MuJoCo | Behavioral agreement |
|---|---|---|---|---|
| P0 | N/A | PASS | PASS | no Isaac record — Gazebo and MuJoCo agree on velocity-bearing travel and the teleport bound. |
| A-212 | FAIL | PASS | PASS | partial — Isaac high-gain undershoot and damping dependence. Hypothesis: PhysX-specific drive behavior. DART implicit spring at 1/60 s gives mg/k. |
| A-227 | PASS | PASS | PASS | agrees — common measured behavior |
| A-216 | PASS | PASS | PASS | partial — tracking improves with stiffness in all engines. Isaac uses overdamped per-degree gains and a coarser step. |
| A-219 | FAIL | PASS | PASS | partial — effort-cap stall and position stop agree. Isaac held sag and velocity clamp deviate. |
| A-189 | PASS | PASS | PASS | agrees — common measured behavior |
| B-215 | PASS | PASS | PASS | agrees — common measured behavior |
| B-218 | PASS | PASS | PASS | partial — carry and fall agree in sliding lanes. At μ=1 MuJoCo tips in some runs and Gazebo predominantly slides before falling. B-218 pitch: no Isaac record because the pinned carry trace omits payload orientation. |
| B-220 | PASS | PASS | PASS | partial — velocity-bearing push meets the law. Static pose-only Bullet Featherstone at 1 ms agrees with Isaac and MuJoCo. DART and the 60 Hz Bullet trials differ. Hypothesis: timestep-dependent solver and contact handling. |
| C-221 | PASS | PASS | PASS | partial — jointed carriage agrees. Isaac tree and spring controls are unavailable. |
| C-229 | PASS | PASS | PASS | partial — carriage and acceleration scaling agree. Isaac absolute pendulum peaks remain unexplained. |
| D1 | FAIL | PASS | PASS | partial — all push the cube and Isaac low-gain following lag differs. D1 steady contact window: no Isaac record because the pinned trace provides maxima without the matched free-control and steady contact samples needed to isolate back-off. |
| D2 | FAIL | PASS | PASS | differs — Isaac payload slips at high gain. Its finer step reduces slip at k=1e5, with substantial slip still measured at higher gain. |
| D1-viz | FAIL | PASS | PASS | partial — moving plate and command marker agree visually. Isaac pixel-gap evidence is unavailable. |
| #209 | PASS | PASS | PASS | agrees — common measured behavior |
| #94 | PASS | PASS | PASS | agrees — common measured behavior |
| C-221-artic | ERROR | N/A (informational) | PASS | differs — Isaac 6.2.0 reports a backend kinematic-target error before measuring the seam. Gazebo's impulse lane follows at 1.0 in an informational lane without a law verdict. MuJoCo's articulated weld follows with finite seam give and rigid internal links. |
| A-212-load | PASS (droop only) | PASS | PASS | agrees — measured droop meets the 2% law in all three engines. Isaac records nominal payload weight only, while the ports measure contact force. |
| planar-drive | N/A | PASS | PASS | no Isaac record — Isaac supplies a straight-command implementation, but the pinned evidence supplies no time-stamped poses or timed endpoint. Gazebo integrates the exact planar increment and the MuJoCo arc uses discrete increments (hypothesis for the observed endpoint gap). |
| planar-cmd-vel | N/A | PASS | PASS | no Isaac record — Isaac has no timed ROS tracking trace in the pinned evidence. Gazebo and MuJoCo pass their own ROS bounds. Gazebo measures vertical drift and MuJoCo measures linear and angular velocity errors. |

## Additional Isaac experiment coverage

Statuses describe the pinned physics repositories. Recorded means archived output exists. Script only and Scene only identify source without archived output. The partial OpenBase entries link primitive chassis ROS tracking in place of an OpenBase asset run.

| Item | Isaac | Gazebo | MuJoCo |
|---|---|---|---|
| verify_collision_import | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.verify-collision-import.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_collision_import.py) | missing | missing |
| verify_decomp_pocket | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.verify-decomp-pocket.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_decomp_pocket.py) | missing | missing |
| verify_import_fidelity | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.verify-import-fidelity.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_import_fidelity.py) | missing | missing |
| verify_pallet_entry_map | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.pallet-entry-map.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_pallet_entry_map.py) | missing | missing |
| verify_real_asset_collision | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.verify-real-asset-collision.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_real_asset_collision.py) | missing | missing |
| verify_real_pallet_insertion | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.verify-real-pallet-insertion.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_real_pallet_insertion.py) | missing | missing |
| verify_urdf_mesh_collision_path | [Recorded](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.verify-urdf-mesh-collision.json) · [script](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/verify_urdf_mesh_collision_path.py) | missing | missing |
| velocity_test | [Script only](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/script/velocity_test.py) | missing | missing |
| cmd_vel_planar_move | [Script only](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/script/cmd_vel_planar_move.py) | [Partial · primitive chassis ROS tracking](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/planar-cmd-vel.json) | [Partial · primitive chassis ROS tracking](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/e2b94c33fda12235b714c6afb580c46ba312e43f/test/results/planar-cmd-vel.json) |
| cmd_vel_planar_standalone | [Script only](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/script/cmd_vel_planar_standalone.py) | [Partial · primitive chassis ROS tracking](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/planar-cmd-vel.json) | [Partial · primitive chassis ROS tracking](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/e2b94c33fda12235b714c6afb580c46ba312e43f/test/results/planar-cmd-vel.json) |
| cmd_vel_planar_standalone_l2 | [Script only](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/script/cmd_vel_planar_standalone_l2.py) | [Partial · primitive chassis ROS tracking](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/planar-cmd-vel.json) | [Partial · primitive chassis ROS tracking](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/e2b94c33fda12235b714c6afb580c46ba312e43f/test/results/planar-cmd-vel.json) |
| warehouse_pushback | [Scene only](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/scene/warehouse_pushback.yaml) | missing | missing |

## P0 · Velocity semantics

Travel = plate travel − v²/(2μg), within 10%. Teleport travel < 5%.

**Agreement** no Isaac record — Gazebo and MuJoCo agree on velocity-bearing travel and the teleport bound.

Isaac has no standalone P0 recording. Gazebo uses the same free-link pose and velocity overwrite as B-215, B-218, and B-220.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| payload_travel_mu_0.2_v_0.5 | 0.9362895 · rel 0.1 | missing | 0.9365394 ✓ | 0.9355871 ✓ | 0.000952279 |
| payload_travel_mu_0.2_v_1.8 | 2.774312 · rel 0.1 | missing | 2.775212 ✓ | 2.773329 ✓ | 0.001883051 |
| payload_travel_mu_0.5_v_0.5 | 0.9745158 · rel 0.1 | missing | 0.9747657 ✓ | 0.9743191 ✓ | 0.0004465298 |
| payload_travel_mu_0.5_v_1.8 | 3.269725 · rel 0.1 | missing | 3.270625 ✓ | 3.270293 ✓ | 0.0003317238 |
| teleport_mu_0.2_v_0.5 | 0.05 · strict upper bound | missing | 0 ✓ | 2.694401e-06 ✓ | 2.694401e-06 |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | missing | 0.008357338 ✓ | 0.02537554 ✓ | 0.0170182 |
| teleport_mu_0.5_v_0.5 | 0.05 · strict upper bound | missing | 0 ✓ | 2.019701e-05 ✓ | 2.019701e-05 |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | missing | 0.01030475 ✓ | 0.02147867 ✓ | 0.01117392 |
| Law verdict | | **N/A** | **PASS** | **PASS** | |

[gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/P0.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/P0.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/P0.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/P0.md)

## A-212 · Single-joint sag

Sag = mg/k within 2%, log slope −1 ±0.02, drift ≤0.001 mm, damping spread ≤1%.

**Agreement** partial — Isaac high-gain undershoot and damping dependence. Hypothesis: PhysX-specific drive behavior. DART implicit spring at 1/60 s gives mg/k.

Isaac’s fit is −1.156. DART’s implicit spring at 1/60 s still gives mg/k. The PhysX-specific high-gain deviation has an unresolved cause.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| droop_5000 | 19.62 · rel 0.02 | 19.43232 ✓ | 19.62 ✓ | 19.62 ✓ | 0.1876758 |
| drift_5000 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| droop_10000 | 9.81 · rel 0.02 | 9.630191 ✓ | 9.81 ✓ | 9.81 ✓ | 0.1798087 |
| drift_10000 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| droop_100000 | 0.981 · rel 0.02 | 0.8564472 ✗ | 0.981 ✓ | 0.981 ✓ | 0.1245528 |
| drift_100000 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| droop_500000 | 0.1962 · rel 0.02 | 0.1175284 ✗ | 0.1962 ✓ | 0.1962 ✓ | 0.07867156 |
| drift_500000 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| droop_1000000 | 0.0981 · rel 0.02 | 0.03786683 ✗ | 0.0981 ✓ | 0.0981 ✓ | 0.06023317 |
| drift_1000000 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| slope | [-1.02, -0.98] · inclusive interval | -1.155924 ✗ | -1 ✓ | -1 ✓ | 0.1559245 |
| damping_independence | 0.000981 · upper bound and verdict | 0.07161498 ✗ | 9.436896e-13 ✓ | 1.165734e-12 ✓ | 0.07161498 |
| Law verdict | | **FAIL** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/A-212-sag.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/A-212.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/A-212.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/A-212.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/A-212.md)

## A-227 · Serial-joint sag

Sag = supported weight / k within 5%. Held joints move >1 mm and return within 0.05 mm.

**Agreement** agrees — common measured behavior

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| accumulation_ratio | 1 · rel 0.05 | 1.022879 ✓ | 1 ✓ | 1 ✓ | 0.02287937 |
| moved_joint_shortfall | 29.43 · rel 0.05 | 30.37122 ✓ | 29.43 ✓ | 29.43 ✓ | 0.9412189 |
| sag_joint_0 | 29.43 · rel 0.05 | 30.35053 ✓ | 29.43 ✓ | 29.43 ✓ | 0.9205287 |
| drift_joint_0 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| sag_joint_1 | 19.62 · rel 0.05 | 20.04693 ✓ | 19.62 ✓ | 19.62 ✓ | 0.4269326 |
| drift_joint_1 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| sag_joint_2 | 9.81 · rel 0.05 | 9.809218 ✓ | 9.81 ✓ | 9.81 ✓ | 0.0007816529 |
| drift_joint_2 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| transient_joint_1 | 1 · strict lower bound | 45.23207 ✓ | 44.34551 ✓ | 44.21755 ✓ | 1.014527 |
| residual_joint_1 | 0.05 · strict upper bound | 0.002250075 ✓ | 4.510281e-14 ✓ | 8.326673e-14 ✓ | 0.002250075 |
| transient_joint_2 | 1 · strict lower bound | 29.09824 ✓ | 29.33269 ✓ | 29.1318 ✓ | 0.234452 |
| residual_joint_2 | 0.05 · strict upper bound | 0.001909211 ✓ | 5.030698e-14 ✓ | 8.84709e-14 ✓ | 0.001909211 |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/A-227-multijoint.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/A-227.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/A-227.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/A-227.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/A-227.md)

## A-216 · Trajectory tracking

Sine RMS matches the linear ODE within 10%, with decade slope −0.5 ±0.1.

**Agreement** partial — tracking improves with stiffness in all engines. Isaac uses overdamped per-degree gains and a coarser step.

Isaac's damping ratio is 7.57 at dt = 1/60 s. Its slope describes the discretization regime.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| steady_state_28647.88975654116 | 1e-06 · strict upper bound | 5.364418e-07 ✓ | missing | missing | — |
| steady_state_286478.89756541164 | 1e-06 · strict upper bound | 2.086163e-07 ✓ | missing | missing | — |
| steady_state_2864788.9756541164 | 1e-06 · strict upper bound | 1.192093e-07 ✓ | missing | missing | — |
| rms_decreases | True · strictly decreasing | [22.92845, 3.571548, 0.07503053] ✓ | [31.00767, 9.797464, 3.028036] ✓ | [31.0101, 9.798006, 3.028183] ✓ | — |
| repeat_rms_spread_mrad | 1e-12 · strict upper bound | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| repeat_ss_spread_mrad | 1e-12 · strict upper bound | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| ode_and_scaling | None · Isaac uses overdamping and dt = 1/60 s | — N/A | missing | missing | — |
| steady_state_500 | 1e-06 · strict upper bound | missing | 3.275158e-15 ✓ | 1.998401e-15 ✓ | 1.276756e-15 |
| steady_state_5000 | 1e-06 · strict upper bound | missing | 1.110223e-15 ✓ | 1.665335e-15 ✓ | 5.551115e-16 |
| steady_state_50000 | 1e-06 · strict upper bound | missing | 3.885781e-16 ✓ | 0 ✓ | 3.885781e-16 |
| ode_rms_500 | 31.06375 · rel 0.1 | missing | 31.00767 ✓ | 31.0101 ✓ | 0.00243377 |
| ode_rms_5000 | 9.853084 · rel 0.1 | missing | 9.797464 ✓ | 9.798006 ✓ | 0.0005426385 |
| ode_rms_50000 | 3.08359 · rel 0.1 | missing | 3.028036 ✓ | 3.028183 ✓ | 0.0001475337 |
| slope · K=500 to 5000 | [-0.6, -0.4] · inclusive interval | missing | -0.5003554 ✓ | -0.5003655 ✓ | 1.003313e-05 |
| slope · K=5000 to 50000 | [-0.6, -0.4] · inclusive interval | missing | -0.5099527 ✓ | -0.5099556 ✓ | 2.893568e-06 |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/A-216-tracking.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/A-216.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/A-216.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/A-216.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/A-216.md)

## A-219 · Drive limits

Drive force = min(mg, Fmax) within 1%. Position settles and peaks within 2 mm of the upper limit.

**Agreement** partial — effort-cap stall and position stop agree. Isaac held sag and velocity clamp deviate.

Isaac deviates on hold droop. PhysX drive behavior is a hypothesis. Its reported force includes the limit reaction.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| held · cap=1e+06 N | True · must hold | True ✓ | True ✓ | True ✓ | — |
| hold_droop · cap=1e+06 N | 0.981 · rel 0.02 | 0.8564889 ✗ | 0.981 ✓ | 0.981 ✓ | 0.1245111 |
| drive_force · cap=1e+06 N | Isaac None · Isaac measured the joint reaction<br>Gazebo 98.1 · rel 0.01<br>MuJoCo 98.1 · rel 0.01 | — N/A | 98.1 ✓ | 98.1 ✓ | 0 |
| held · cap=117.72 N | True · must hold | True ✓ | True ✓ | True ✓ | — |
| hold_droop · cap=117.72 N | 0.981 · rel 0.02 | 0.8564889 ✗ | 0.981 ✓ | 0.981 ✓ | 0.1245111 |
| drive_force · cap=117.72 N | Isaac None · Isaac measured the joint reaction<br>Gazebo 98.1 · rel 0.01<br>MuJoCo 98.1 · rel 0.01 | — N/A | 98.1 ✓ | 98.1 ✓ | 0 |
| lower_limit | [-2.005, -1.995] · inclusive interval | -1.999998 ✓ | -2 ✓ | -2.000207 ✓ | 0.0002091421 |
| drive_force · cap=49.05 N | Isaac None · Isaac measured the joint reaction<br>Gazebo 49.05 · rel 0.01<br>MuJoCo 49.05 · rel 0.01 | — N/A | 49.05 ✓ | 49.05 ✓ | 4.476419e-13 |
| settled_limit | [0.498, 0.502] · inclusive interval | 0.5013219 ✓ | 0.5 ✓ | 0.5000061 ✓ | 0.001321912 |
| peak_limit | [0, 2] · inclusive interval | 1.328588 ✓ | 6.194689e-08 ✓ | 0.2838488 ✓ | 1.328587 |
| low_velocity_limit | [0, 0.315] · inclusive interval | 0.3267208 ✗ | 0.3 ✓ | missing | 0.02672076 |
| high_velocity_limit | 3.15 · strict lower bound | 69.06216 ✓ | 76.28431 ✓ | missing | 7.222148 |
| iteration_independence | Isaac [0, 0.5] · inclusive interval<br>Gazebo None · DART Dantzig is a direct solver<br>MuJoCo [0, 0.01962] · inclusive interval | 0.09807944 ✓ | — N/A | 0 ✓ | 0.09807944 |
| effort_source · cap=1e+06 N | True · required | missing | True ✓ | True ✓ | — |
| effort_source · cap=117.72 N | True · required | missing | True ✓ | True ✓ | — |
| effort_source · cap=49.05 N | True · required | missing | True ✓ | True ✓ | — |
| velocity_limit | None · MuJoCo has no joint velocity limit | missing | missing | — N/A | — |
| Law verdict | | **FAIL** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/A-219-limits.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/A-219.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/A-219.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/A-219.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/A-219.md)

## A-189 · Gain units

SI read-back equals config within 10⁻⁶ relative. Load / deflection equals stiffness within 1%.

**Agreement** agrees — common measured behavior

Isaac stores angular gains per degree. The table shows SI values after one conversion. The Isaac benchmark was stage-only.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| stored_K · revolute, K=800 · import | 800 · rel 0.0001 | 800 ✓ | missing | missing | — |
| stored_D · revolute, K=800 · import | 40 · rel 0.0001 | 40 ✓ | missing | missing | — |
| stored_K · revolute, K=800 | Isaac 800 · rel 0.0001<br>Gazebo 800 · rel 1e-06<br>MuJoCo 800 · rel 1e-06 | 800 ✓ | 800 ✓ | 800 ✓ | 4.04819e-06 |
| stored_D · revolute, K=800 | Isaac 40 · rel 0.0001<br>Gazebo 40 · rel 1e-06<br>MuJoCo 40 · rel 1e-06 | 40 ✓ | 40 ✓ | 40 ✓ | 1.163628e-06 |
| stored_K · revolute, K=180 · import | 180 · rel 0.0001 | 180 ✓ | missing | missing | — |
| stored_D · revolute, K=180 · import | 90 · rel 0.0001 | 90 ✓ | missing | missing | — |
| stored_K · revolute, K=180 | Isaac 180 · rel 0.0001<br>Gazebo 180 · rel 1e-06<br>MuJoCo 180 · rel 1e-06 | 180 ✓ | 180 ✓ | 180 ✓ | 5.008956e-06 |
| stored_D · revolute, K=180 | Isaac 90 · rel 0.0001<br>Gazebo 90 · rel 1e-06<br>MuJoCo 90 · rel 1e-06 | 90 ✓ | 90 ✓ | 90 ✓ | 2.504478e-06 |
| stored_K · prismatic, K=800 | Isaac 800 · rel 0.0001<br>Gazebo 800 · rel 1e-06<br>MuJoCo 800 · rel 1e-06 | 800 ✓ | 800 ✓ | 800 ✓ | 0 |
| effective_gain | None · Isaac benchmark was stage-only | — N/A | missing | missing | — |
| stored_D · prismatic, K=800 | 40 · rel 1e-06 | missing | 40 ✓ | 40 ✓ | 0 |
| stored_K · prismatic, K=180 | 180 · rel 1e-06 | missing | 180 ✓ | 180 ✓ | 0 |
| stored_D · prismatic, K=180 | 90 · rel 1e-06 | missing | 90 ✓ | 90 ✓ | 0 |
| effective_gain · revolute, K=800 | 800 · rel 0.01 | missing | 800 ✓ | 800 ✓ | 1.136868e-13 |
| effective_gain · revolute, K=180 | 180 · rel 0.01 | missing | 180 ✓ | 180 ✓ | 3.620962e-07 |
| effective_gain · prismatic, K=800 | 800 · rel 0.01 | missing | 800 ✓ | 800 ✓ | 1.705303e-12 |
| effective_gain · prismatic, K=180 | 180 · rel 0.01 | missing | 180 ✓ | 180 ✓ | 2.432585e-07 |
| bias_K · revolute, K=800 | 800 · rel 1e-06 | missing | missing | 800 ✓ | — |
| bias_K · revolute, K=180 | 180 · rel 1e-06 | missing | missing | 180 ✓ | — |
| bias_K · prismatic, K=800 | 800 · rel 1e-06 | missing | missing | 800 ✓ | — |
| bias_K · prismatic, K=180 | 180 · rel 1e-06 | missing | missing | 180 ✓ | — |
| range · lower bound | [-3.141593, -3.141593] · inclusive interval | missing | missing | -3.141593 ✓ | — |
| range · upper bound | [3.141593, 3.141593] · inclusive interval | missing | missing | 3.141593 ✓ | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/A-189-gain.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/A-189.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/A-189.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/A-189.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/A-189.md)

## B-215 · L2 pose tracking

Position <10⁻⁶ m, angle <10⁻⁴°, with contact on all shapes.

**Agreement** agrees — common measured behavior

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| teleport_leaf_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [6.101031e-08, 4.517745e-06, 16] ✓ | missing | missing | — |
| teleport_leaf_finite | True · finite | True ✓ | missing | missing | — |
| teleport_internal_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [1.276894e-07, 4.517745e-06, 18] ✓ | missing | missing | — |
| teleport_internal_finite | True · finite | True ✓ | missing | missing | — |
| teleport_base_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [2.403942e-07, 4.517745e-06, 40] ✓ | missing | missing | — |
| teleport_base_finite | True · finite | True ✓ | missing | missing | — |
| teleport_odd_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [4.610062e-07, 4.517745e-06, 25] ✓ | missing | missing | — |
| teleport_odd_finite | True · finite | True ✓ | missing | missing | — |
| velocity_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [1.408809e-10, 5.169769e-09, 5999] ✓ | [3.63486e-11, 7.81869e-08, 5959] ✓ | — |
| velocity_leaf_link_finite | True · finite | missing | True ✓ | True ✓ | — |
| velocity_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [1.40881e-10, 5.169767e-09, 5999] ✓ | [3.646921e-11, 6.329519e-08, 5979] ✓ | — |
| velocity_internal_link_finite | True · finite | missing | True ✓ | True ✓ | — |
| velocity_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [1.408804e-10, 7.499909e-09, 5999] ✓ | [3.665831e-11, 5.822187e-09, 5959] ✓ | — |
| velocity_base_link_finite | True · finite | missing | True ✓ | True ✓ | — |
| velocity_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [1.342608e-10, 9.326744e-09, 6000] ✓ | [3.701638e-11, 1.961018e-08, 5957] ✓ | — |
| velocity_odd_shape_finite | True · finite | missing | True ✓ | True ✓ | — |
| teleport_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [1.831027e-15, 9.174122e-14, 195] ✓ | [0, 0, 190] ✓ | — |
| teleport_leaf_link_finite | True · finite | missing | True ✓ | True ✓ | — |
| teleport_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [1.986027e-15, 9.174122e-14, 277] ✓ | [0, 0, 265] ✓ | — |
| teleport_internal_link_finite | True · finite | missing | True ✓ | True ✓ | — |
| teleport_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [2.701289e-15, 9.174122e-14, 559] ✓ | [0, 0, 557] ✓ | — |
| teleport_base_link_finite | True · finite | missing | True ✓ | True ✓ | — |
| teleport_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | missing | [5.402578e-15, 9.174122e-14, 299] ✓ | [0, 0, 298] ✓ | — |
| teleport_odd_shape_finite | True · finite | missing | True ✓ | True ✓ | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/B-215-hold.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/B-215.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/B-215.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/B-215.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/B-215.md)

## B-218 · L2 carry speed

Sliding: critical speed = √(2μgL), lag = v²/(2μg), with L = 1.1 m. At μ ≥ w/h classify sliding versus tipping.

**Agreement** partial — carry and fall agree in sliding lanes. At μ=1 MuJoCo tips in some runs and Gazebo predominantly slides before falling. B-218 pitch: no Isaac record because the pinned carry trace omits payload orientation.

At μ = 1 the payload reaches the tipping threshold. The pinned Isaac recording has no orientation or teleport control.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| critical_speed_mu_0.2 | 2.077595 · bracket within 10% | [1.8, 2.4] ✓ | [1.973715, 2.025655] ✓ | [1.921775, 1.973715] ✓ | — |
| slip_mu_0.2_v_0.6 | 0.09174312 · rel 0.1 | 0.08731968 ✓ | 0.09144327 ✓ | 0.09307056 ✓ | 0.005750876 |
| slip_mu_0.2_v_1.2 | 0.3669725 · rel 0.1 | 0.3609512 ✓ | 0.3663727 ✓ | 0.3716902 ✓ | 0.01073904 |
| slip_mu_0.2_v_1.8 | 0.8256881 · rel 0.1 | 0.8239892 ✓ | 0.8247882 ✓ | 0.8389313 ✓ | 0.01494213 |
| critical_speed_mu_0.5 | 3.284966 · bracket within 10% | [3, 3.6] ✓ | [3.038593, 3.120717] ✓ | [3.038593, 3.120717] ✓ | — |
| slip_mu_0.5_v_1.2 | 0.146789 · rel 0.1 | 0.1376059 ✓ | 0.1461895 ✓ | 0.1473432 ✓ | 0.009737263 |
| slip_mu_0.5_v_1.8 | 0.3302752 · rel 0.1 | 0.3176215 ✓ | 0.3293753 ✓ | 0.3322924 ✓ | 0.01467094 |
| slip_mu_0.5_v_2.4 | 0.587156 · rel 0.1 | 0.5723536 ✓ | 0.5859563 ✓ | 0.5913997 ✓ | 0.01904603 |
| slip_mu_0.5_v_3 | 0.9174312 · rel 0.1 | 0.9024356 ✓ | 0.9159314 ✓ | 0.9259024 ✓ | 0.02346686 |
| critical_speed_mu_1 | None · Coulomb law outside sliding regime | — N/A | — N/A | — N/A | — |
| regime_mu_1_v_0.18 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_0.6 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_1.2 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_1.8 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_2.4 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_3 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_3.6 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.5 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | tip ✓ | — |
| regime_mu_1_v_6 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| regime_mu_1_v_12 | Isaac None · pinned Isaac trace has no orientation<br>Gazebo slide or tip · pitch threshold 10°<br>MuJoCo slide or tip · pitch threshold 10° | — N/A | slide ✓ | slide ✓ | — |
| friction_monotonic | True · required | True ✓ | True ✓ | True ✓ | — |
| teleport_control | None · Isaac result contains no teleport lane | — N/A | missing | missing | — |
| bracket_width_mu_0.2 | 0.1038797 · at most 5% of critical speed | missing | 0.05193987 ✓ | 0.05193987 ✓ | 0 |
| slip_mu_0.2_v_1.7659555 | 0.79475 · rel 0.1 | missing | 0.793867 ✓ | 0.8076598 ✓ | 0.01379281 |
| slip_mu_0.2_v_1.8178954 | 0.8421875 · rel 0.1 | missing | 0.8412787 ✓ | 0.8552879 ✓ | 0.01400918 |
| slip_mu_0.2_v_1.8698353 | 0.891 · rel 0.1 | missing | 0.890065 ✓ | 0.9067582 ✓ | 0.01669321 |
| slip_mu_0.2_v_1.9217752 | 0.9411875 · rel 0.1 | missing | 0.9402267 ✓ | 0.9570161 ✓ | 0.01678938 |
| slip_mu_0.2_v_1.973715 | 0.99275 · rel 0.1 | missing | 0.9878448 ✓ | missing | — |
| bracket_width_mu_0.5 | 0.1642483 · at most 5% of critical speed | missing | 0.08212414 ✓ | 0.08212414 ✓ | 0 |
| slip_mu_0.5_v_2.7922209 | 0.79475 · rel 0.1 | missing | 0.7933541 ✓ | 0.8016781 ✓ | 0.008324036 |
| slip_mu_0.5_v_2.874345 | 0.8421875 · rel 0.1 | missing | 0.84075 ✓ | 0.8497421 ✓ | 0.008992099 |
| slip_mu_0.5_v_2.9564692 | 0.891 · rel 0.1 | missing | 0.8895219 ✓ | 0.8990631 ✓ | 0.00954126 |
| slip_mu_0.5_v_3.0385933 | 0.9411875 · rel 0.1 | missing | 0.9396684 ✓ | 0.9508996 ✓ | 0.0112312 |
| regime_mu_1_v_3.9487967 | slide or tip · pitch threshold 10° | missing | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.0649377 | slide or tip · pitch threshold 10° | missing | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.1810788 | slide or tip · pitch threshold 10° | missing | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.2972199 | slide or tip · pitch threshold 10° | missing | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.413361 | slide or tip · pitch threshold 10° | missing | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.529502 | slide or tip · pitch threshold 10° | missing | slide ✓ | tip ✓ | — |
| regime_mu_1_v_4.6456431 | slide or tip · pitch threshold 10° | missing | slide ✓ | slide ✓ | — |
| regime_mu_1_v_4.7617842 | slide or tip · pitch threshold 10° | missing | slide ✓ | slide ✓ | — |
| regime_mu_1_v_4.8779253 | slide or tip · pitch threshold 10° | missing | slide ✓ | slide ✓ | — |
| regime_mu_1_v_4.9940664 | slide or tip · pitch threshold 10° | missing | slide ✓ | slide ✓ | — |
| regime_mu_1_v_5.1102074 | slide or tip · pitch threshold 10° | missing | slide ✓ | slide ✓ | — |
| teleport_mu_0.2_v_0.6 | 0.05 · strict upper bound | missing | 0 ✓ | 2.919259e-11 ✓ | 2.919259e-11 |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | missing | 0 ✓ | 2.300682e-12 ✓ | 2.300682e-12 |
| teleport_mu_0.5_v_0.6 | 0.05 · strict upper bound | missing | 0 ✓ | 1.931901e-11 ✓ | 1.931901e-11 |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | missing | 0 ✓ | 2.128439e-12 ✓ | 2.128439e-12 |
| teleport_mu_1_v_0.6 | 0.05 · strict upper bound | missing | 0 ✓ | 3.562161e-13 ✓ | 3.562161e-13 |
| teleport_mu_1_v_1.8 | 0.05 · strict upper bound | missing | 0 ✓ | 3.955179e-14 ✓ | 3.955179e-14 |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/B-218-carry.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/B-218.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/B-218.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/B-218.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/B-218.md)

## B-220 · L2 push

Geometric push 1.2 ±0.02 m, peak speed 0.36–0.48 m/s, final height 0.15 ±0.005 m.

**Agreement** partial — velocity-bearing push meets the law. Static pose-only Bullet Featherstone at 1 ms agrees with Isaac and MuJoCo. DART and the 60 Hz Bullet trials differ. Hypothesis: timestep-dependent solver and contact handling.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| teleport_plate_error | 1e-06 · strict upper bound | 6.000596e-08 ✓ | 0 ✓ | 0 ✓ | 6.000596e-08 |
| teleport_contact_frames | 0 · strict lower bound | 182 ✓ | 1001 ✓ | 3034 ✓ | 2852 |
| teleport_cube_height | [0.145, 0.155] · inclusive interval | 0.1500006 ✓ | 0.15 ✓ | 0.1499829 ✓ | 1.767448e-05 |
| teleport_displacement | [1.18, 1.22] · inclusive interval | 1.193331 ✓ | missing | missing | — |
| teleport_peak_speed | [0.36, 0.48] · inclusive interval | 0.4000802 ✓ | missing | missing | — |
| velocity_plate_error | 1e-06 · strict upper bound | missing | 4.049185e-10 ✓ | 4.518441e-10 ✓ | 4.69256e-11 |
| velocity_contact_frames | 0 · strict lower bound | missing | 3001 ✓ | 1542 ✓ | 1459 |
| velocity_cube_height | [0.145, 0.155] · inclusive interval | missing | 0.15 ✓ | 0.1499829 ✓ | 1.706267e-05 |
| velocity_displacement | [1.18, 1.22] · inclusive interval | missing | 1.21611 ✓ | 1.215916 ✓ | 0.0001945265 |
| velocity_peak_speed | [0.36, 0.48] · inclusive interval | missing | 0.4 ✓ | 0.4580709 ✓ | 0.05807091 |
| velocity_fixed_axes | Gazebo 1e-06 · strict upper bound<br>MuJoCo 0 · rel 0 | missing | 3.825495e-12 ✓ | 0 ✓ | 3.825495e-12 |
| velocity_fixed_angle | 0.0001 · strict upper bound | missing | 3.4349e-08 ✓ | missing | — |
| teleport_fixed_axes | Gazebo 1e-06 · strict upper bound<br>MuJoCo 0 · rel 0 | missing | 0 ✓ | 0 ✓ | 0 |
| teleport_fixed_angle | 0.0001 · strict upper bound | missing | 0 ✓ | missing | — |
| plate_lock_error | 1e-06 · strict upper bound | missing | 3.825495e-12 ✓ | missing | — |
| plate_angle_error | 0.0001 · strict upper bound | missing | 3.4349e-08 ✓ | missing | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/B-220-push.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/B-220.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/B-220.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/B-220.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/B-220.md)

### B-220 pose-only engine lanes

Isaac travels 1.193331 m. MuJoCo travels 1.206658 m. The supplementary agreement band is ±5% of Isaac travel. The main law verdict grades velocity-bearing push separately.

| Gazebo configuration | Step (ms) | Carrier | Gazebo travel (m) | Δ vs Isaac (m) | Δ vs MuJoCo (m) | Agreement band |
|---|---:|---|---:|---:|---:|---|
| bullet-featherstone-1ms | 1 | static | 1.180403 | -0.01292849 | -0.02625522 | PASS |
| bullet-featherstone-1ms | 1 | dynamic | 1.679249 | 0.4859173 | 0.4725906 | FAIL |
| bullet-featherstone-60hz | 16.66667 | static | 0.09031653 | -1.103015 | -1.116341 | FAIL |
| bullet-featherstone-60hz | 16.66667 | dynamic | 0.02193475 | -1.171396 | -1.184723 | FAIL |
| dart-60hz | 16.66667 | static | 1.651874e-05 | -1.193315 | -1.206641 | FAIL |
| dart-60hz | 16.66667 | dynamic | 1.495659e-05 | -1.193316 | -1.206643 | FAIL |
| dart-240hz | 4.166667 | static | 4.165856e-06 | -1.193327 | -1.206654 | FAIL |
| dart-240hz | 4.166667 | dynamic | 9.006057e-08 | -1.193331 | -1.206658 | FAIL |
| dart-1ms | 1 | static | 2.969904e-06 | -1.193328 | -1.206655 | FAIL |
| dart-1ms | 1 | dynamic | 2.586528e-06 | -1.193329 | -1.206655 | FAIL |
| dart-025ms | 0.25 | static | 2.722467e-06 | -1.193329 | -1.206655 | FAIL |
| dart-025ms | 0.25 | dynamic | 2.10418e-06 | -1.193329 | -1.206656 | FAIL |
| dart-fcl-dantzig | 1 | static | -0.0003241381 | -1.193655 | -1.206982 | FAIL |
| dart-fcl-dantzig | 1 | dynamic | 0.0001056238 | -1.193226 | -1.206552 | FAIL |
| dart-bullet-pgs | 1 | static | 0.0009235177 | -1.192408 | -1.205734 | FAIL |
| dart-bullet-pgs | 1 | dynamic | 0.0004139739 | -1.192917 | -1.206244 | FAIL |
| dart-ode-dantzig-surface | 1 | static | 2.969904e-06 | -1.193328 | -1.206655 | FAIL |
| dart-ode-dantzig-surface | 1 | dynamic | 2.586528e-06 | -1.193329 | -1.206655 | FAIL |
| dart-dart-pgs-surface | 1 | static | 5.431516e-06 | -1.193326 | -1.206653 | FAIL |
| dart-dart-pgs-surface | 1 | dynamic | 3.724818e-06 | -1.193328 | -1.206654 | FAIL |

| DART pose-only control | Contact-normal impulse magnitude (N·s) | Peak overlap (m) |
|---|---:|---:|
| teleport | 4.90703 | 0.1 |
| nonstatic_teleport | 4.907105 | 0.1 |

[Gazebo engine sweep JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/B-220-teleport.json)

## C-221 · L2 weld

Rigid tree and loop attachment, with spring give mg/k as a control.

**Agreement** partial — jointed carriage agrees. Isaac tree and spring controls are unavailable.

Isaac's static give is at its float32 read-back floor. Gazebo measures its fixed-link tree, detachable weld and compliant spring seam.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| stable · loop, impulse, 1 kg | True · required | True ✓ | True ✓ | True ✓ | — |
| loop_static · loop, impulse, 1 kg | 0.001 · strict upper bound | 2.384186e-08 ✓ | < 1e-6 m (readback floor) ✓ | 0.0003697498 ✓ | 0.000369726 |
| loop_follow · loop, impulse, 1 kg | [0.999, 1.001] · inclusive interval | 0.9999999 ✓ | 1 ✓ | 1.000001 ✓ | 1.362603e-06 |
| stable · loop, impulse, 10 kg | True · required | True ✓ | True ✓ | True ✓ | — |
| loop_static · loop, impulse, 10 kg | 0.001 · strict upper bound | 2.384186e-08 ✓ | < 1e-6 m (readback floor) ✓ | 0.0003679867 ✓ | 0.0003679629 |
| loop_follow · loop, impulse, 10 kg | [0.999, 1.001] · inclusive interval | 0.9999999 ✓ | 1 ✓ | 1 ✓ | 2.419355e-07 |
| stable · loop, impulse, 100 kg | True · required | True ✓ | True ✓ | True ✓ | — |
| loop_static · loop, impulse, 100 kg | 0.001 · strict upper bound | 2.384186e-08 ✓ | < 1e-6 m (readback floor) ✓ | 0.000368011 ✓ | 0.0003679872 |
| loop_follow · loop, impulse, 100 kg | [0.999, 1.001] · inclusive interval | 0.9999999 ✓ | 1 ✓ | 1 ✓ | 1.323571e-07 |
| stable · loop, impulse, 1000 kg | True · required | True ✓ | True ✓ | True ✓ | — |
| loop_static · loop, impulse, 1000 kg | 0.001 · strict upper bound | 2.384186e-08 ✓ | < 1e-6 m (readback floor) ✓ | 0.0003682573 ✓ | 0.0003682335 |
| loop_follow · loop, impulse, 1000 kg | [0.999, 1.001] · inclusive interval | 0.9999999 ✓ | 1 ✓ | 1 ✓ | 1.205211e-07 |
| loop_mass_independence_default | Isaac 1e-06 · strict upper bound<br>MuJoCo 2 · upper bound | 2.384186e-08 ✓ | missing | 1.006876 ✓ | 1.006876 |
| tree | None · Articulation variant failed in the backend | — N/A | missing | missing | — |
| spring_control | None · No spring control recorded | — N/A | missing | missing | — |
| stable · tree, impulse, 1 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, impulse, 1 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, impulse, 1 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, impulse, 1 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · tree, impulse, 10 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, impulse, 10 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, impulse, 10 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, impulse, 10 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · tree, impulse, 100 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, impulse, 100 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, impulse, 100 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, impulse, 100 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · tree, impulse, 1000 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, impulse, 1000 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, impulse, 1000 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, impulse, 1000 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · spring_control, impulse, 1 kg | True · required | missing | True ✓ | True ✓ | — |
| spring · spring_control, impulse, 1 kg | 0.000981 · rel 0.05 | missing | 0.0009807643 ✓ | 0.000981 ✓ | 2.357493e-07 |
| stable · spring_control, impulse, 10 kg | True · required | missing | True ✓ | True ✓ | — |
| spring · spring_control, impulse, 10 kg | 0.00981 · rel 0.05 | missing | 0.009809209 ✓ | 0.00981 ✓ | 7.90891e-07 |
| stable · spring_control, impulse, 100 kg | True · required | missing | True ✓ | True ✓ | — |
| spring · spring_control, impulse, 100 kg | 0.0981 · rel 0.05 | missing | 0.09809718 ✓ | 0.09809093 ✓ | 6.24664e-06 |
| stable · loop, ramp, 1 kg | True · required | missing | True ✓ | True ✓ | — |
| loop_static · loop, ramp, 1 kg | 0.001 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 0.0003697498 ✓ | — |
| loop_follow · loop, ramp, 1 kg | [0.999, 1.001] · inclusive interval | missing | 1 ✓ | 1.000001 ✓ | 1.267998e-06 |
| stable · loop, ramp, 10 kg | True · required | missing | True ✓ | True ✓ | — |
| loop_static · loop, ramp, 10 kg | 0.001 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 0.0003679867 ✓ | — |
| loop_follow · loop, ramp, 10 kg | [0.999, 1.001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 1.291921e-07 |
| stable · loop, ramp, 100 kg | True · required | missing | True ✓ | True ✓ | — |
| loop_static · loop, ramp, 100 kg | 0.001 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 0.000368011 ✓ | — |
| loop_follow · loop, ramp, 100 kg | [0.999, 1.001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 1.323611e-08 |
| stable · loop, ramp, 1000 kg | True · required | missing | True ✓ | True ✓ | — |
| loop_static · loop, ramp, 1000 kg | 0.001 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 0.0003682573 ✓ | — |
| loop_follow · loop, ramp, 1000 kg | [0.999, 1.001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 1.249215e-09 |
| stable · tree, ramp, 1 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, ramp, 1 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, ramp, 1 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, ramp, 1 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · tree, ramp, 10 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, ramp, 10 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, ramp, 10 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, ramp, 10 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · tree, ramp, 100 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, ramp, 100 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, ramp, 100 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, ramp, 100 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · tree, ramp, 1000 kg | True · required | missing | True ✓ | True ✓ | — |
| tree_static · tree, ramp, 1000 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_motion · tree, ramp, 1000 kg | 1e-06 · strict upper bound | missing | < 1e-6 m (readback floor) ✓ | 1.110223e-16 ✓ | — |
| tree_follow · tree, ramp, 1000 kg | [0.9999, 1.0001] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| stable · spring_control, ramp, 1 kg | True · required | missing | True ✓ | True ✓ | — |
| spring · spring_control, ramp, 1 kg | 0.000981 · rel 0.05 | missing | 0.0009807643 ✓ | 0.000981 ✓ | 2.357493e-07 |
| stable · spring_control, ramp, 10 kg | True · required | missing | True ✓ | True ✓ | — |
| spring · spring_control, ramp, 10 kg | 0.00981 · rel 0.05 | missing | 0.009809209 ✓ | 0.00981 ✓ | 7.90891e-07 |
| stable · spring_control, ramp, 100 kg | True · required | missing | True ✓ | True ✓ | — |
| spring · spring_control, ramp, 100 kg | 0.0981 · rel 0.05 | missing | 0.09809718 ✓ | 0.09809093 ✓ | 6.24664e-06 |
| loop_mass_independence_impulse | 1e-06 · strict upper bound | missing | 0 ✓ | missing | — |
| loop_mass_independence_ramp | 1e-06 · strict upper bound | missing | 0 ✓ | missing | — |
| spring_monotonic_impulse | True · required | missing | True ✓ | missing | — |
| spring_monotonic_ramp | True · required | missing | True ✓ | missing | — |
| stable · loop, stiff, 1 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff, 1 kg | 0.001 · strict upper bound | missing | missing | 4.052512e-07 ✓ | — |
| loop_follow · loop, stiff, 1 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff, 10 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff, 10 kg | 0.001 · strict upper bound | missing | missing | 4.007875e-07 ✓ | — |
| loop_follow · loop, stiff, 10 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff, 100 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff, 100 kg | 0.001 · strict upper bound | missing | missing | 4.003768e-07 ✓ | — |
| loop_follow · loop, stiff, 100 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff, 1000 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff, 1000 kg | 0.001 · strict upper bound | missing | missing | 4.006924e-07 ✓ | — |
| loop_follow · loop, stiff, 1000 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff_ramp, 1 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff_ramp, 1 kg | 0.001 · strict upper bound | missing | missing | 4.052512e-07 ✓ | — |
| loop_follow · loop, stiff_ramp, 1 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff_ramp, 10 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff_ramp, 10 kg | 0.001 · strict upper bound | missing | missing | 4.007875e-07 ✓ | — |
| loop_follow · loop, stiff_ramp, 10 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff_ramp, 100 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff_ramp, 100 kg | 0.001 · strict upper bound | missing | missing | 4.003768e-07 ✓ | — |
| loop_follow · loop, stiff_ramp, 100 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| stable · loop, stiff_ramp, 1000 kg | True · required | missing | missing | True ✓ | — |
| loop_static · loop, stiff_ramp, 1000 kg | 0.001 · strict upper bound | missing | missing | 4.006924e-07 ✓ | — |
| loop_follow · loop, stiff_ramp, 1000 kg | [0.999, 1.001] · inclusive interval | missing | missing | 1 ✓ | — |
| loop_mass_independence_default_ramp | 2 · upper bound | missing | missing | 1.006876 ✓ | — |
| loop_mass_independence_stiff | 1e-06 · strict upper bound | missing | missing | 4.05078e-07 ✓ | — |
| loop_mass_independence_stiff_ramp | 1e-06 · strict upper bound | missing | missing | 4.05078e-07 ✓ | — |
| spring_monotonic_default | True · required | missing | missing | True ✓ | — |
| spring_monotonic_default_ramp | True · required | missing | missing | True ✓ | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/C-221-seam.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/C-221.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/C-221.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/C-221.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/C-221.md)

## C-229 · L2 base and arm

Jointed arm follows and matches the driven-pendulum ODE. The unjointed arm stays.

**Agreement** partial — carriage and acceleration scaling agree. Isaac absolute pendulum peaks remain unexplained.

Isaac's absolute joint-angle peaks are unexplained. The 6.0.1 unjointed trace provides the hierarchy reference.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| follow · K=1000, acceleration=2 m/s² | [0.9999, 1.0001] · inclusive interval | 1 ✓ | 1 ✓ | 1 ✓ | 4.768372e-07 |
| ride · K=1000, acceleration=2 m/s² | 1e-05 · strict upper bound | 7.292039e-07 ✓ | 7.989588e-07 ✓ | 0 ✓ | 7.989588e-07 |
| residual · K=1000, acceleration=2 m/s² | 0.0001 · strict upper bound | 2.060003e-06 ✓ | 9.552226e-23 ✓ | 5.255572e-26 ✓ | 2.060003e-06 |
| stable · K=1000, acceleration=2 m/s² | True · required | True ✓ | True ✓ | True ✓ | — |
| peak · K=1000, acceleration=2 m/s² | Isaac None · Absolute Isaac peak unexplained<br>Gazebo 0.001587541 · rel 0.1<br>MuJoCo 0.001587541 · rel 0.1 | — N/A | 0.001587539 ✓ | 0.001587544 ✓ | 5.453641e-09 |
| follow · K=1000, acceleration=5 m/s² | [0.9999, 1.0001] · inclusive interval | 1 ✓ | 1 ✓ | 1 ✓ | 3.814697e-07 |
| ride · K=1000, acceleration=5 m/s² | 1e-05 · strict upper bound | 1.432436e-06 ✓ | 7.929789e-07 ✓ | 0 ✓ | 1.432436e-06 |
| residual · K=1000, acceleration=5 m/s² | 0.0001 · strict upper bound | 4.769853e-06 ✓ | 2.388041e-22 ✓ | 1.357221e-25 ✓ | 4.769853e-06 |
| stable · K=1000, acceleration=5 m/s² | True · required | True ✓ | True ✓ | True ✓ | — |
| peak · K=1000, acceleration=5 m/s² | Isaac None · Absolute Isaac peak unexplained<br>Gazebo 0.003968852 · rel 0.1<br>MuJoCo 0.003968852 · rel 0.1 | — N/A | 0.003968821 ✓ | 0.003968835 ✓ | 1.36522e-08 |
| follow · K=10000, acceleration=2 m/s² | [0.9999, 1.0001] · inclusive interval | 1 ✓ | 1.000001 ✓ | 1 ✓ | 5.037699e-07 |
| ride · K=10000, acceleration=2 m/s² | 1e-05 · strict upper bound | 7.884736e-07 ✓ | 7.656703e-07 ✓ | 0 ✓ | 7.884736e-07 |
| residual · K=10000, acceleration=2 m/s² | 0.0001 · strict upper bound | 6.162441e-07 ✓ | 3.236986e-57 ✓ | 1.012059e-68 ✓ | 6.162441e-07 |
| stable · K=10000, acceleration=2 m/s² | True · required | True ✓ | True ✓ | True ✓ | — |
| peak · K=10000, acceleration=2 m/s² | Isaac None · Absolute Isaac peak unexplained<br>Gazebo 0.0001598745 · rel 0.1<br>MuJoCo 0.0001598745 · rel 0.1 | — N/A | 0.0001598745 ✓ | 0.0001599499 ✓ | 7.532863e-08 |
| follow · K=10000, acceleration=5 m/s² | [0.9999, 1.0001] · inclusive interval | 1 ✓ | 1 ✓ | 1 ✓ | 3.814697e-07 |
| ride · K=10000, acceleration=5 m/s² | 1e-05 · strict upper bound | 1.819067e-06 ✓ | 7.924921e-07 ✓ | 0 ✓ | 1.819067e-06 |
| residual · K=10000, acceleration=5 m/s² | 0.0001 · strict upper bound | 2.198674e-06 ✓ | 8.092465e-57 ✓ | 2.528695e-68 ✓ | 2.198674e-06 |
| stable · K=10000, acceleration=5 m/s² | True · required | True ✓ | True ✓ | True ✓ | — |
| peak · K=10000, acceleration=5 m/s² | Isaac None · Absolute Isaac peak unexplained<br>Gazebo 0.0003996863 · rel 0.1<br>MuJoCo 0.0003996863 · rel 0.1 | — N/A | 0.0003996863 ✓ | 0.0003998746 ✓ | 1.883222e-07 |
| acceleration_ratio · K=1000 | [2.4, 2.6] · inclusive interval | 2.499714 ✓ | 2.499984 ✓ | 2.499984 ✓ | 0.0002690894 |
| acceleration_ratio · K=10000 | [2.4, 2.6] · inclusive interval | 2.499962 ✓ | 2.5 ✓ | 2.5 ✓ | 3.739523e-05 |
| independent_follow | 0.01 · strict upper bound | 7.754818e-25 ✓ | 0 ✓ | 0 ✓ | 7.754818e-25 |
| nested_freejoint_rejected | True · required | missing | missing | True ✓ | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/C-229-basecarry.json) · [isaac hierarchy JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.l2-basecarry.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/C-229.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/C-229.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/C-229.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/C-229.md)

## D1 · L2.5 push

Following lag 2v√(m/k), contact back-off F/k, cube travel 1.2 m.

**Agreement** partial — all push the cube and Isaac low-gain following lag differs. D1 steady contact window: no Isaac record because the pinned trace provides maxima without the matched free-control and steady contact samples needed to isolate back-off.

Isaac’s low-gain lag differs and its maxima cannot establish the steady contact increment.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| control_lag · noFF, K=10000, D=200 | 8 · rel 0.03 | 3.887446 ✗ | 8 ✓ | 8 ✓ | 4.112554 |
| cube_travel · noFF, K=10000, D=200 | [1.18, 1.22] · inclusive interval | 1.207127 ✓ | 1.208346 ✓ | 1.209037 ✓ | 0.001909823 |
| cube_height · noFF, K=10000, D=200 | [0.145, 0.155] · inclusive interval | 0.15 ✓ | 0.15 ✓ | 0.1499829 ✓ | 1.707844e-05 |
| backoff · noFF, K=10000, D=200 | Isaac None · No steady-window contact back-off<br>Gazebo [0.416925, 0.564075] · inclusive interval<br>MuJoCo [0.423725, 0.573275] · inclusive interval | — N/A | 0.4904934 ✓ | 0.5456279 ✓ | 0.05513446 |
| control_lag · noFF, K=100000, D=632.455532 | 2.529822 · rel 0.03 | 2.397858 ✗ | 2.529817 ✓ | 2.529822 ✓ | 0.1319643 |
| cube_travel · noFF, K=100000, D=632.455532 | [1.18, 1.22] · inclusive interval | 1.200133 ✓ | 1.213781 ✓ | 1.214115 ✓ | 0.01398153 |
| cube_height · noFF, K=100000, D=632.455532 | [0.145, 0.155] · inclusive interval | 0.15 ✓ | 0.15 ✓ | 0.1499829 ✓ | 1.707844e-05 |
| backoff · noFF, K=100000, D=632.455532 | Isaac None · No steady-window contact back-off<br>Gazebo [0.0416925, 0.0564075] · inclusive interval<br>MuJoCo [0.0423725, 0.0573275] · inclusive interval | — N/A | 0.04904826 ✓ | 0.05309409 ✓ | 0.00404583 |
| control_lag · noFF, K=1e+06, D=2000 | 0.8 · rel 0.03 | 0.7999196 ✓ | 0.8 ✓ | 0.8 ✓ | 8.040499e-05 |
| cube_travel · noFF, K=1e+06, D=2000 | [1.18, 1.22] · inclusive interval | 1.199998 ✓ | 1.215525 ✓ | 1.2151 ✓ | 0.01552687 |
| cube_height · noFF, K=1e+06, D=2000 | [0.145, 0.155] · inclusive interval | 0.1499999 ✓ | 0.15 ✓ | 0.1499829 ✓ | 1.707238e-05 |
| backoff · noFF, K=1e+06, D=2000 | Isaac None · No steady-window contact back-off<br>Gazebo [0.00416925, 0.00564075] · inclusive interval<br>MuJoCo [0.00423725, 0.00573275] · inclusive interval | — N/A | 0.004904835 ✓ | 0.005245314 ✓ | 0.0003404795 |
| control_lag · noFF, K=1e+07, D=6324.55532 | 0.2529822 · rel 0.03 | 0.2531401 ✓ | 0.2529822 ✓ | 0.2529822 ✓ | 0.0001579188 |
| cube_travel · noFF, K=1e+07, D=6324.55532 | [1.18, 1.22] · inclusive interval | 1.2004 ✓ | 1.216058 ✓ | 1.217293 ✓ | 0.01689328 |
| cube_height · noFF, K=1e+07, D=6324.55532 | [0.145, 0.155] · inclusive interval | 0.1499996 ✓ | 0.15 ✓ | 0.1499829 ✓ | 1.707245e-05 |
| backoff · noFF, K=1e+07, D=6324.55532 | Isaac None · No steady-window contact back-off<br>Gazebo [0.0002905, 0.0006905] · inclusive interval<br>MuJoCo [0.0002985, 0.0006985] · inclusive interval | — N/A | 0.0004904838 ✓ | 0.0006074156 ✓ | 0.0001169319 |
| stable · noFF, K=10000, D=200 | True · required | missing | True ✓ | True ✓ | — |
| stable · FF, K=10000, D=200 | True · required | missing | True ✓ | True ✓ | — |
| control_lag · FF, K=10000, D=200 | 0.08 · strict upper bound | missing | 1.391266e-12 ✓ | 1.280377e-12 ✓ | 1.10889e-13 |
| cube_travel · FF, K=10000, D=200 | [1.18, 1.22] · inclusive interval | missing | 1.21562 ✓ | 1.215706 ✓ | 8.629616e-05 |
| cube_height · FF, K=10000, D=200 | [0.145, 0.155] · inclusive interval | missing | 0.15 ✓ | 0.1499829 ✓ | 1.706267e-05 |
| backoff · FF, K=10000, D=200 | Gazebo [0.416925, 0.564075] · inclusive interval<br>MuJoCo [0.423725, 0.573275] · inclusive interval | missing | 0.4904751 ✓ | 0.5456358 ✓ | 0.05516066 |
| stable · noFF, K=100000, D=632.455532 | True · required | missing | True ✓ | True ✓ | — |
| stable · FF, K=100000, D=632.455532 | True · required | missing | True ✓ | True ✓ | — |
| control_lag · FF, K=100000, D=632.455532 | 0.02529822 · strict upper bound | missing | 5.569037e-06 ✓ | 1.871017e-12 ✓ | 5.569035e-06 |
| cube_travel · FF, K=100000, D=632.455532 | [1.18, 1.22] · inclusive interval | missing | 1.216242 ✓ | 1.216102 ✓ | 0.000139426 |
| cube_height · FF, K=100000, D=632.455532 | [0.145, 0.155] · inclusive interval | missing | 0.15 ✓ | 0.1499829 ✓ | 1.707149e-05 |
| backoff · FF, K=100000, D=632.455532 | Gazebo [0.0416925, 0.0564075] · inclusive interval<br>MuJoCo [0.0423725, 0.0573275] · inclusive interval | missing | 0.04904826 ✓ | 0.05309185 ✓ | 0.004043584 |
| stable · noFF, K=1e+06, D=2000 | True · required | missing | True ✓ | True ✓ | — |
| stable · FF, K=1e+06, D=2000 | True · required | missing | True ✓ | True ✓ | — |
| control_lag · FF, K=1e+06, D=2000 | 0.008 · strict upper bound | missing | 1.435607e-12 ✓ | 1.363906e-12 ✓ | 7.170138e-14 |
| cube_travel · FF, K=1e+06, D=2000 | [1.18, 1.22] · inclusive interval | missing | 1.216285 ✓ | 1.215342 ✓ | 0.000943015 |
| cube_height · FF, K=1e+06, D=2000 | [0.145, 0.155] · inclusive interval | missing | 0.15 ✓ | 0.1499829 ✓ | 1.707238e-05 |
| backoff · FF, K=1e+06, D=2000 | Gazebo [0.00416925, 0.00564075] · inclusive interval<br>MuJoCo [0.00423725, 0.00573275] · inclusive interval | missing | 0.004904835 ✓ | 0.005242429 ✓ | 0.0003375936 |
| stable · noFF, K=1e+07, D=6324.55532 | True · required | missing | True ✓ | True ✓ | — |
| stable · FF, K=1e+07, D=6324.55532 | True · required | missing | True ✓ | True ✓ | — |
| control_lag · FF, K=1e+07, D=6324.55532 | 0.002529822 · strict upper bound | missing | 1.708195e-13 ✓ | 1.696464e-12 ✓ | 1.525645e-12 |
| cube_travel · FF, K=1e+07, D=6324.55532 | [1.18, 1.22] · inclusive interval | missing | 1.216311 ✓ | 1.217547 ✓ | 0.001235755 |
| cube_height · FF, K=1e+07, D=6324.55532 | [0.145, 0.155] · inclusive interval | missing | 0.15 ✓ | 0.1499829 ✓ | 1.707245e-05 |
| backoff · FF, K=1e+07, D=6324.55532 | Gazebo [0.0002905, 0.0006905] · inclusive interval<br>MuJoCo [0.0002985, 0.0006985] · inclusive interval | missing | 0.0004904838 ✓ | 0.0006073647 ✓ | 0.0001168809 |
| slope_noFF | [-1.1, -0.9] · inclusive interval | missing | -1.000002 ✓ | -0.9865506 ✓ | 0.01345184 |
| slope_FF | [-1.1, -0.9] · inclusive interval | missing | -0.9999976 ✓ | -0.9865855 ✓ | 0.0134121 |
| Law verdict | | **FAIL** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/D1-l25-push.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/D1.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/D1.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/D1.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/D1.md)

## D2 · L2.5 delivery

Payload lag <1 mm. Carrier follows the loaded ODE.

**Agreement** differs — Isaac payload slips at high gain. Its finer step reduces slip at k=1e5, with substantial slip still measured at higher gain.

Isaac’s fine-step control reduces payload lag at 1e5 and 1e6 N/m, while lag grows at 1e7 N/m. Fine-step evidence.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| payload_lag · noFF, K=10000, D=200 | 1 · strict upper bound | 0.02711036 ✓ | 0.0001136173 ✓ | 2.031264e-09 ✓ | 0.02711036 |
| riding · noFF, K=10000, D=200 | 0.45 · strict lower bound | 0.8000018 ✓ | 0.8 ✓ | 0.7999999 ✓ | 1.92515e-06 |
| settle · noFF, K=10000, D=200 | 0.001 · strict upper bound | 0.002761682 ✗ | 7.993606e-12 ✓ | 1.687539e-10 ✓ | 0.002761682 |
| carrier · noFF, K=10000, D=200 | Isaac None · ODE reference was not measured<br>Gazebo 37.42783 · rel 0.1<br>MuJoCo 37.42343 · rel 0.1 | — N/A | 37.42053 ✓ | 37.43512 ✓ | 0.01459506 |
| payload_lag · noFF, K=100000, D=632.455532 | 1 · strict upper bound | 153.8777 ✗ | 0.0005487696 ✓ | 5.096013e-08 ✓ | 153.8777 |
| riding · noFF, K=100000, D=632.455532 | 0.45 · strict lower bound | 0.8000068 ✓ | 0.8 ✓ | 0.7999999 ✓ | 6.93194e-06 |
| settle · noFF, K=100000, D=632.455532 | 0.001 · strict upper bound | 0.001629194 ✗ | 7.993606e-12 ✓ | 1.776357e-12 ✓ | 0.001629194 |
| carrier · noFF, K=100000, D=632.455532 | Isaac None · ODE reference was not measured<br>Gazebo 11.85136 · rel 0.1<br>MuJoCo 11.85115 · rel 0.1 | — N/A | 11.85059 ✓ | 11.85204 ✓ | 0.001448409 |
| payload_lag · noFF, K=1e+06, D=2000 | 1 · strict upper bound | 203.5892 ✗ | 0.0002887719 ✓ | 4.493383e-08 ✓ | 203.5892 |
| riding · noFF, K=1e+06, D=2000 | 0.45 · strict lower bound | 0.8000069 ✓ | 0.8 ✓ | 0.7999999 ✓ | 7.051149e-06 |
| settle · noFF, K=1e+06, D=2000 | 0.001 · strict upper bound | 0.0006278356 ✓ | 6.217249e-12 ✓ | 7.105427e-12 ✓ | 0.0006278356 |
| carrier · noFF, K=1e+06, D=2000 | Isaac None · ODE reference was not measured<br>Gazebo 3.749278 · rel 0.1<br>MuJoCo 3.749234 · rel 0.1 | — N/A | 3.749205 ✓ | 3.74935 ✓ | 0.0001449364 |
| payload_lag · noFF, K=1e+07, D=6324.55532 | 1 · strict upper bound | 198.1573 ✗ | 0.0002292843 ✓ | 5.159784e-08 ✓ | 198.1573 |
| riding · noFF, K=1e+07, D=6324.55532 | 0.45 · strict lower bound | 0.8000018 ✓ | 0.8 ✓ | 0.7999999 ✓ | 1.92515e-06 |
| settle · noFF, K=1e+07, D=6324.55532 | 0.001 · strict upper bound | 0.0002503395 ✓ | 0 ✓ | 7.993606e-12 ✓ | 0.0002503395 |
| carrier · noFF, K=1e+07, D=6324.55532 | Isaac None · ODE reference was not measured<br>Gazebo 1.185783 · rel 0.1<br>MuJoCo 1.185778 · rel 0.1 | — N/A | 1.185775 ✓ | 1.185789 ✓ | 1.447233e-05 |
| monotonic_noFF | True · required | True ✓ | True ✓ | True ✓ | — |
| payload_lag · FF, K=10000, D=200 | 1 · strict upper bound | missing | 0.0001375451 ✓ | 1.706191e-09 ✓ | 0.0001375434 |
| riding · FF, K=10000, D=200 | 0.45 · strict lower bound | missing | 0.8 ✓ | 0.7999999 ✓ | 1.152798e-07 |
| settle · FF, K=10000, D=200 | 0.001 · strict upper bound | missing | 7.993606e-12 ✓ | 2.069456e-10 ✓ | 1.98952e-10 |
| carrier · FF, K=10000, D=200 | 0.1629633 · rel 0.1 | missing | 0.1528732 ✓ | 0.1568501 ✓ | 0.003976965 |
| payload_lag · FF, K=100000, D=632.455532 | 1 · strict upper bound | missing | 0.0002222961 ✓ | 1.815987e-07 ✓ | 0.0002221145 |
| riding · FF, K=100000, D=632.455532 | 0.45 · strict lower bound | missing | 0.8 ✓ | 0.7999999 ✓ | 1.241088e-07 |
| settle · FF, K=100000, D=632.455532 | 0.001 · strict upper bound | missing | 7.993606e-12 ✓ | 8.881784e-13 ✓ | 7.105427e-12 |
| carrier · FF, K=100000, D=632.455532 | 0.01629633 · rel 0.1 | missing | 0.01528729 ✓ | 0.01580201 ✓ | 0.0005147154 |
| payload_lag · FF, K=1e+06, D=2000 | 1 · strict upper bound | missing | 0.0002179384 ✓ | 4.511413e-08 ✓ | 0.0002178932 |
| riding · FF, K=1e+06, D=2000 | 0.45 · strict lower bound | missing | 0.8 ✓ | 0.7999999 ✓ | 1.249917e-07 |
| settle · FF, K=1e+06, D=2000 | 0.001 · strict upper bound | missing | 0 ✓ | 7.105427e-12 ✓ | 7.105427e-12 |
| carrier · FF, K=1e+06, D=2000 | 0.001629633 · rel 0.1 | missing | 0.001528732 ✓ | 0.001659228 ✓ | 0.0001304967 |
| payload_lag · FF, K=1e+07, D=6324.55532 | 1 · strict upper bound | missing | 7.928689e-05 ✓ | 5.173195e-08 ✓ | 7.923516e-05 |
| riding · FF, K=1e+07, D=6324.55532 | 0.45 · strict lower bound | missing | 0.8 ✓ | 0.7999999 ✓ | 1.250799e-07 |
| settle · FF, K=1e+07, D=6324.55532 | 0.001 · strict upper bound | missing | 7.993606e-12 ✓ | 7.993606e-12 ✓ | 0 |
| carrier · FF, K=1e+07, D=6324.55532 | 0.0001629633 · rel 0.1 | missing | 0.0001528726 ✓ | 0.0001783377 ✓ | 2.546502e-05 |
| monotonic_FF | True · required | missing | True ✓ | True ✓ | — |
| stable · noFF, K=10000, D=200 | True · required | missing | missing | True ✓ | — |
| stable · noFF, K=100000, D=632.455532 | True · required | missing | missing | True ✓ | — |
| stable · noFF, K=1e+06, D=2000 | True · required | missing | missing | True ✓ | — |
| stable · noFF, K=1e+07, D=6324.55532 | True · required | missing | missing | True ✓ | — |
| stable · FF, K=10000, D=200 | True · required | missing | missing | True ✓ | — |
| stable · FF, K=100000, D=632.455532 | True · required | missing | missing | True ✓ | — |
| stable · FF, K=1e+06, D=2000 | True · required | missing | missing | True ✓ | — |
| stable · FF, K=1e+07, D=6324.55532 | True · required | missing | missing | True ✓ | — |
| Law verdict | | **FAIL** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/D2-l25-carry.json) · [isaac fine-step JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.l25-dynamic-carry-finedt.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/D2.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/D2.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/D2.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/D2.md)

## D1-viz · D1 visualization

Frame statistics, steady following lag and visible reference gap.

**Agreement** partial — moving plate and command marker agree visually. Isaac pixel-gap evidence is unavailable.

The Isaac source is a 6.0.1 render trace. Compare command, plate, cube and image luminance at the recorded ticks.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| gap | None · Historical Isaac trace has no calibrated pixel edges | — N/A | missing | missing | — |
| frame_checks | None · Historical Isaac trace has no full image statistics | — N/A | missing | missing | — |
| contact_lag | None · Historical Isaac trace has no synchronized contact measurement | — N/A | missing | missing | — |
| sample_time · K=10000, t=0.000000000 s | Isaac 1 · rel 1e-08<br>MuJoCo 0 · rel 1e-08 | 1 ✓ | missing | 0 ✓ | 1 |
| sample_time · K=10000, t=0.233333333 s | 1.233333 · rel 1e-08 | 1.233333 ✓ | missing | missing | — |
| sample_time · K=10000, t=0.450000000 s | 1.45 · rel 1e-08 | 1.45 ✓ | missing | missing | — |
| sample_time · K=10000, t=0.683333333 s | 1.683333 · rel 1e-08 | 1.683333 ✓ | missing | missing | — |
| lag · K=10000, t=0.683333333 s | 8 · rel 0.03 | 4.977934 ✗ | missing | missing | — |
| sample_time · K=10000, t=0.900000000 s | 1.9 · rel 1e-08 | 1.9 ✓ | missing | missing | — |
| lag · K=10000, t=0.900000000 s | 8 · rel 0.03 | 4.977927 ✗ | missing | missing | — |
| sample_time · K=10000, t=1.133333333 s | 2.133333 · rel 1e-08 | 2.133333 ✓ | missing | missing | — |
| lag · K=10000, t=1.133333333 s | 8 · rel 0.03 | 4.977927 ✗ | missing | missing | — |
| sample_time · K=10000, t=1.350000000 s | 2.35 · rel 1e-08 | 2.35 ✓ | missing | missing | — |
| lag · K=10000, t=1.350000000 s | 8 · rel 0.03 | 4.978158 ✗ | missing | missing | — |
| sample_time · K=10000, t=1.583333333 s | 2.583333 · rel 1e-08 | 2.583333 ✓ | missing | missing | — |
| lag · K=10000, t=1.583333333 s | 8 · rel 0.03 | 4.978247 ✗ | missing | missing | — |
| sample_time · K=10000, t=1.800000000 s | 2.8 · rel 1e-08 | 2.8 ✓ | missing | missing | — |
| lag · K=10000, t=1.800000000 s | 8 · rel 0.03 | 4.978211 ✗ | missing | missing | — |
| sample_time · K=10000, t=2.033333333 s | 3.033333 · rel 1e-08 | 3.033333 ✓ | missing | missing | — |
| sample_time · K=10000, t=2.250000000 s | 3.25 · rel 1e-08 | 3.25 ✓ | missing | missing | — |
| sample_time · K=10000, t=2.483333333 s | 3.483333 · rel 1e-08 | 3.483333 ✓ | missing | missing | — |
| sample_time · K=10000, t=2.700000000 s | 3.7 · rel 1e-08 | 3.7 ✓ | missing | missing | — |
| sample_time · K=10000, t=2.933333333 s | 3.933333 · rel 1e-08 | 3.933333 ✓ | missing | missing | — |
| sample_time · K=10000, t=3.150000000 s | 4.15 · rel 1e-08 | 4.15 ✓ | missing | missing | — |
| sample_time · K=10000, t=3.383333333 s | 4.383333 · rel 1e-08 | 4.383333 ✓ | missing | missing | — |
| sample_time · K=10000, t=3.600000000 s | 4.6 · rel 1e-08 | 4.6 ✓ | missing | missing | — |
| sample_time · K=10000, t=3.833333333 s | 4.833333 · rel 1e-08 | 4.833333 ✓ | missing | missing | — |
| sample_time · K=10000, t=4.050000000 s | 5.05 · rel 1e-08 | 5.05 ✓ | missing | missing | — |
| sample_time · K=10000, t=4.283333333 s | 5.283333 · rel 1e-08 | 5.283333 ✓ | missing | missing | — |
| sample_time · K=10000, t=4.500000000 s | 5.5 · rel 1e-08 | 5.5 ✓ | missing | missing | — |
| sample_time · K=10000, t=4.733333333 s | 5.733333 · rel 1e-08 | 5.733333 ✓ | missing | missing | — |
| sample_time · K=10000, t=4.950000000 s | 5.95 · rel 1e-08 | 5.95 ✓ | missing | missing | — |
| sample_time · K=10000, t=5.183333333 s | 6.183333 · rel 1e-08 | 6.183333 ✓ | missing | missing | — |
| sample_time · K=10000, t=5.400000000 s | 6.4 · rel 1e-08 | 6.4 ✓ | missing | missing | — |
| sample_time · K=10000, t=5.633333333 s | 6.633333 · rel 1e-08 | 6.633333 ✓ | missing | missing | — |
| sample_time · K=10000, t=5.850000000 s | 6.85 · rel 1e-08 | 6.85 ✓ | missing | missing | — |
| sample_time · K=10000, t=6.083333333 s | 7.083333 · rel 1e-08 | 7.083333 ✓ | missing | missing | — |
| sample_time · K=10000, t=6.300000000 s | 7.3 · rel 1e-08 | 7.3 ✓ | missing | missing | — |
| sample_time · K=10000, t=6.533333333 s | 7.533333 · rel 1e-08 | 7.533333 ✓ | missing | missing | — |
| sample_time · K=10000, t=6.750000000 s | 7.75 · rel 1e-08 | 7.75 ✓ | missing | missing | — |
| sample_time · K=10000, t=6.983333333 s | 7.983333 · rel 1e-08 | 7.983333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=0.000000000 s | Isaac 1 · rel 1e-08<br>MuJoCo 0 · rel 1e-08 | 1 ✓ | missing | 0 ✓ | 1 |
| sample_time · K=1e+06, t=0.233333333 s | 1.233333 · rel 1e-08 | 1.233333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=0.450000000 s | 1.45 · rel 1e-08 | 1.45 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=0.683333333 s | 1.683333 · rel 1e-08 | 1.683333 ✓ | missing | missing | — |
| lag · K=1e+06, t=0.683333333 s | 0.8 · rel 0.03 | 0.0006779035 ✗ | missing | missing | — |
| sample_time · K=1e+06, t=0.900000000 s | 1.9 · rel 1e-08 | 1.9 ✓ | missing | missing | — |
| lag · K=1e+06, t=0.900000000 s | 0.8 · rel 0.03 | 0.0006711483 ✗ | missing | missing | — |
| sample_time · K=1e+06, t=1.133333333 s | 2.133333 · rel 1e-08 | 2.133333 ✓ | missing | missing | — |
| lag · K=1e+06, t=1.133333333 s | 0.8 · rel 0.03 | 0.0006707509 ✗ | missing | missing | — |
| sample_time · K=1e+06, t=1.350000000 s | 2.35 · rel 1e-08 | 2.35 ✓ | missing | missing | — |
| lag · K=1e+06, t=1.350000000 s | 0.8 · rel 0.03 | 0.0006937981 ✗ | missing | missing | — |
| sample_time · K=1e+06, t=1.583333333 s | 2.583333 · rel 1e-08 | 2.583333 ✓ | missing | missing | — |
| lag · K=1e+06, t=1.583333333 s | 0.8 · rel 0.03 | 0.0006635984 ✗ | missing | missing | — |
| sample_time · K=1e+06, t=1.800000000 s | 2.8 · rel 1e-08 | 2.8 ✓ | missing | missing | — |
| lag · K=1e+06, t=1.800000000 s | 0.8 · rel 0.03 | 0.0006866455 ✗ | missing | missing | — |
| sample_time · K=1e+06, t=2.033333333 s | 3.033333 · rel 1e-08 | 3.033333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=2.250000000 s | 3.25 · rel 1e-08 | 3.25 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=2.483333333 s | 3.483333 · rel 1e-08 | 3.483333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=2.700000000 s | 3.7 · rel 1e-08 | 3.7 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=2.933333333 s | 3.933333 · rel 1e-08 | 3.933333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=3.150000000 s | 4.15 · rel 1e-08 | 4.15 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=3.383333333 s | 4.383333 · rel 1e-08 | 4.383333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=3.600000000 s | 4.6 · rel 1e-08 | 4.6 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=3.833333333 s | 4.833333 · rel 1e-08 | 4.833333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=4.050000000 s | 5.05 · rel 1e-08 | 5.05 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=4.283333333 s | 5.283333 · rel 1e-08 | 5.283333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=4.500000000 s | 5.5 · rel 1e-08 | 5.5 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=4.733333333 s | 5.733333 · rel 1e-08 | 5.733333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=4.950000000 s | 5.95 · rel 1e-08 | 5.95 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=5.183333333 s | 6.183333 · rel 1e-08 | 6.183333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=5.400000000 s | 6.4 · rel 1e-08 | 6.4 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=5.633333333 s | 6.633333 · rel 1e-08 | 6.633333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=5.850000000 s | 6.85 · rel 1e-08 | 6.85 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=6.083333333 s | 7.083333 · rel 1e-08 | 7.083333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=6.300000000 s | 7.3 · rel 1e-08 | 7.3 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=6.533333333 s | 7.533333 · rel 1e-08 | 7.533333 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=6.750000000 s | 7.75 · rel 1e-08 | 7.75 ✓ | missing | missing | — |
| sample_time · K=1e+06, t=6.983333333 s | 7.983333 · rel 1e-08 | 7.983333 ✓ | missing | missing | — |
| mean_lum · K=10000, t=0.009000000 s | [12, 245] · inclusive interval | missing | 150.2264 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.009000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.009000000 s | 10 · inclusive interval | missing | 23.9365 ✓ | missing | — |
| lum_span · K=10000, t=0.009000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.009000000 s | 0.009 · rel 1e-08 | missing | 0.009 ✓ | missing | — |
| mean_lum · K=10000, t=0.153000000 s | [12, 245] · inclusive interval | missing | 149.8874 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.153000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.153000000 s | 10 · inclusive interval | missing | 24.72325 ✓ | missing | — |
| lum_span · K=10000, t=0.153000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.153000000 s | 0.153 · rel 1e-08 | missing | 0.153 ✓ | missing | — |
| mean_lum · K=10000, t=0.329000000 s | [12, 245] · inclusive interval | missing | 149.8849 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.329000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.329000000 s | 10 · inclusive interval | missing | 24.7265 ✓ | missing | — |
| lum_span · K=10000, t=0.329000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.329000000 s | 0.329 · rel 1e-08 | missing | 0.329 ✓ | missing | — |
| mean_lum · K=10000, t=0.489000000 s | [12, 245] · inclusive interval | missing | 149.8856 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.489000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.489000000 s | 10 · inclusive interval | missing | 24.72576 ✓ | missing | — |
| lum_span · K=10000, t=0.489000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.489000000 s | 0.489 · rel 1e-08 | missing | 0.489 ✓ | missing | — |
| mean_lum · K=10000, t=0.649000000 s | [12, 245] · inclusive interval | missing | 149.886 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.649000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.649000000 s | 10 · inclusive interval | missing | 24.72511 ✓ | missing | — |
| lum_span · K=10000, t=0.649000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.649000000 s | 0.649 · rel 1e-08 | missing | 0.649 ✓ | missing | — |
| lag · K=10000, t=0.649000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=0.649000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=0.809000000 s | [12, 245] · inclusive interval | missing | 148.3486 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.809000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.809000000 s | 10 · inclusive interval | missing | 31.82643 ✓ | missing | — |
| lum_span · K=10000, t=0.809000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.809000000 s | 0.809 · rel 1e-08 | missing | 0.809 ✓ | missing | — |
| lag · K=10000, t=0.809000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=0.809000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=0.969000000 s | [12, 245] · inclusive interval | missing | 145.8582 ✓ | missing | — |
| nonblack_frac · K=10000, t=0.969000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=0.969000000 s | 10 · inclusive interval | missing | 40.50413 ✓ | missing | — |
| lum_span · K=10000, t=0.969000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=0.969000000 s | 0.969 · rel 1e-08 | missing | 0.969 ✓ | missing | — |
| lag · K=10000, t=0.969000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=0.969000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=1.129000000 s | [12, 245] · inclusive interval | missing | 144.0325 ✓ | missing | — |
| nonblack_frac · K=10000, t=1.129000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=1.129000000 s | 10 · inclusive interval | missing | 46.23923 ✓ | missing | — |
| lum_span · K=10000, t=1.129000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=1.129000000 s | 1.129 · rel 1e-08 | missing | 1.129 ✓ | missing | — |
| lag · K=10000, t=1.129000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=1.129000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=1.289000000 s | [12, 245] · inclusive interval | missing | 142.1832 ✓ | missing | — |
| nonblack_frac · K=10000, t=1.289000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=1.289000000 s | 10 · inclusive interval | missing | 51.04224 ✓ | missing | — |
| lum_span · K=10000, t=1.289000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=1.289000000 s | 1.289 · rel 1e-08 | missing | 1.289 ✓ | missing | — |
| lag · K=10000, t=1.289000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=1.289000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=1.449000000 s | [12, 245] · inclusive interval | missing | 140.3474 ✓ | missing | — |
| nonblack_frac · K=10000, t=1.449000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=1.449000000 s | 10 · inclusive interval | missing | 52.07789 ✓ | missing | — |
| lum_span · K=10000, t=1.449000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=1.449000000 s | 1.449 · rel 1e-08 | missing | 1.449 ✓ | missing | — |
| lag · K=10000, t=1.449000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=1.449000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=1.609000000 s | [12, 245] · inclusive interval | missing | 138.4948 ✓ | missing | — |
| nonblack_frac · K=10000, t=1.609000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=1.609000000 s | 10 · inclusive interval | missing | 52.09002 ✓ | missing | — |
| lum_span · K=10000, t=1.609000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=1.609000000 s | 1.609 · rel 1e-08 | missing | 1.609 ✓ | missing | — |
| lag · K=10000, t=1.609000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=1.609000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=1.769000000 s | [12, 245] · inclusive interval | missing | 137.4952 ✓ | missing | — |
| nonblack_frac · K=10000, t=1.769000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=1.769000000 s | 10 · inclusive interval | missing | 52.09495 ✓ | missing | — |
| lum_span · K=10000, t=1.769000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=1.769000000 s | 1.769 · rel 1e-08 | missing | 1.769 ✓ | missing | — |
| lag · K=10000, t=1.769000000 s | 8 · rel 0.03 | missing | 8 ✓ | missing | — |
| gap · K=10000, t=1.769000000 s | [10.95048, 14.95048] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=1.929000000 s | [12, 245] · inclusive interval | missing | 138.3277 ✓ | missing | — |
| nonblack_frac · K=10000, t=1.929000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=1.929000000 s | 10 · inclusive interval | missing | 52.14058 ✓ | missing | — |
| lum_span · K=10000, t=1.929000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=1.929000000 s | 1.929 · rel 1e-08 | missing | 1.929 ✓ | missing | — |
| mean_lum · K=10000, t=2.089000000 s | [12, 245] · inclusive interval | missing | 139.5251 ✓ | missing | — |
| nonblack_frac · K=10000, t=2.089000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=2.089000000 s | 10 · inclusive interval | missing | 52.09472 ✓ | missing | — |
| lum_span · K=10000, t=2.089000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=2.089000000 s | 2.089 · rel 1e-08 | missing | 2.089 ✓ | missing | — |
| mean_lum · K=10000, t=2.249000000 s | [12, 245] · inclusive interval | missing | 139.5132 ✓ | 128.4072 ✓ | 11.10604 |
| nonblack_frac · K=10000, t=2.249000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | 1 ✓ | 0 |
| channel_std · K=10000, t=2.249000000 s | 10 · inclusive interval | missing | 52.09748 ✓ | 56.28492 ✓ | 4.187438 |
| lum_span · K=10000, t=2.249000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | 153 ✓ | 34 |
| sample_time · K=10000, t=2.249000000 s | 2.249 · rel 1e-08 | missing | 2.249 ✓ | 2.249 ✓ | 0 |
| mean_lum · K=10000, t=2.409000000 s | [12, 245] · inclusive interval | missing | 139.514 ✓ | missing | — |
| nonblack_frac · K=10000, t=2.409000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=2.409000000 s | 10 · inclusive interval | missing | 52.09752 ✓ | missing | — |
| lum_span · K=10000, t=2.409000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=2.409000000 s | 2.409 · rel 1e-08 | missing | 2.409 ✓ | missing | — |
| mean_lum · K=10000, t=2.569000000 s | [12, 245] · inclusive interval | missing | 139.5162 ✓ | missing | — |
| nonblack_frac · K=10000, t=2.569000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=2.569000000 s | 10 · inclusive interval | missing | 52.09689 ✓ | missing | — |
| lum_span · K=10000, t=2.569000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=2.569000000 s | 2.569 · rel 1e-08 | missing | 2.569 ✓ | missing | — |
| contact · K=10000, t=2.569000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=2.569000000 s | 8.4905 · rel 0.03 | missing | 8.490398 ✓ | missing | — |
| gap · K=10000, t=2.569000000 s | [11.74434, 15.74434] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=2.729000000 s | [12, 245] · inclusive interval | missing | 139.5161 ✓ | missing | — |
| nonblack_frac · K=10000, t=2.729000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=2.729000000 s | 10 · inclusive interval | missing | 52.09688 ✓ | missing | — |
| lum_span · K=10000, t=2.729000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=2.729000000 s | 2.729 · rel 1e-08 | missing | 2.729 ✓ | missing | — |
| contact · K=10000, t=2.729000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=2.729000000 s | 8.4905 · rel 0.03 | missing | 8.49048 ✓ | missing | — |
| gap · K=10000, t=2.729000000 s | [11.74448, 15.74448] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=2.889000000 s | [12, 245] · inclusive interval | missing | 139.5175 ✓ | missing | — |
| nonblack_frac · K=10000, t=2.889000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=2.889000000 s | 10 · inclusive interval | missing | 52.09657 ✓ | missing | — |
| lum_span · K=10000, t=2.889000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=2.889000000 s | 2.889 · rel 1e-08 | missing | 2.889 ✓ | missing | — |
| contact · K=10000, t=2.889000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=2.889000000 s | 8.4905 · rel 0.03 | missing | 8.490496 ✓ | missing | — |
| gap · K=10000, t=2.889000000 s | [11.7445, 15.7445] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=3.049000000 s | [12, 245] · inclusive interval | missing | 139.5166 ✓ | missing | — |
| nonblack_frac · K=10000, t=3.049000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=3.049000000 s | 10 · inclusive interval | missing | 52.09679 ✓ | missing | — |
| lum_span · K=10000, t=3.049000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=3.049000000 s | 3.049 · rel 1e-08 | missing | 3.049 ✓ | missing | — |
| contact · K=10000, t=3.049000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=3.049000000 s | 8.4905 · rel 0.03 | missing | 8.490499 ✓ | missing | — |
| gap · K=10000, t=3.049000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=3.209000000 s | [12, 245] · inclusive interval | missing | 139.5154 ✓ | missing | — |
| nonblack_frac · K=10000, t=3.209000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=3.209000000 s | 10 · inclusive interval | missing | 52.09714 ✓ | missing | — |
| lum_span · K=10000, t=3.209000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=3.209000000 s | 3.209 · rel 1e-08 | missing | 3.209 ✓ | missing | — |
| contact · K=10000, t=3.209000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=3.209000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=3.209000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=3.369000000 s | [12, 245] · inclusive interval | missing | 139.5134 ✓ | missing | — |
| nonblack_frac · K=10000, t=3.369000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=3.369000000 s | 10 · inclusive interval | missing | 52.0976 ✓ | missing | — |
| lum_span · K=10000, t=3.369000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=3.369000000 s | 3.369 · rel 1e-08 | missing | 3.369 ✓ | missing | — |
| contact · K=10000, t=3.369000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=3.369000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=3.369000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=3.529000000 s | [12, 245] · inclusive interval | missing | 139.5152 ✓ | missing | — |
| nonblack_frac · K=10000, t=3.529000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=3.529000000 s | 10 · inclusive interval | missing | 52.09716 ✓ | missing | — |
| lum_span · K=10000, t=3.529000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=3.529000000 s | 3.529 · rel 1e-08 | missing | 3.529 ✓ | missing | — |
| contact · K=10000, t=3.529000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=3.529000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=3.529000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=3.689000000 s | [12, 245] · inclusive interval | missing | 139.5172 ✓ | missing | — |
| nonblack_frac · K=10000, t=3.689000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=3.689000000 s | 10 · inclusive interval | missing | 52.09659 ✓ | missing | — |
| lum_span · K=10000, t=3.689000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=3.689000000 s | 3.689 · rel 1e-08 | missing | 3.689 ✓ | missing | — |
| contact · K=10000, t=3.689000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=3.689000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=3.689000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=3.849000000 s | [12, 245] · inclusive interval | missing | 139.5169 ✓ | missing | — |
| nonblack_frac · K=10000, t=3.849000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=3.849000000 s | 10 · inclusive interval | missing | 52.09665 ✓ | missing | — |
| lum_span · K=10000, t=3.849000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=3.849000000 s | 3.849 · rel 1e-08 | missing | 3.849 ✓ | missing | — |
| contact · K=10000, t=3.849000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=3.849000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=3.849000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.009000000 s | [12, 245] · inclusive interval | missing | 139.5162 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.009000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.009000000 s | 10 · inclusive interval | missing | 52.09693 ✓ | missing | — |
| lum_span · K=10000, t=4.009000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.009000000 s | 4.009 · rel 1e-08 | missing | 4.009 ✓ | missing | — |
| contact · K=10000, t=4.009000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.009000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.009000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.169000000 s | [12, 245] · inclusive interval | missing | 139.5153 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.169000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.169000000 s | 10 · inclusive interval | missing | 52.09712 ✓ | missing | — |
| lum_span · K=10000, t=4.169000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.169000000 s | 4.169 · rel 1e-08 | missing | 4.169 ✓ | missing | — |
| contact · K=10000, t=4.169000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.169000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.169000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.345000000 s | [12, 245] · inclusive interval | missing | 139.5154 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.345000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.345000000 s | 10 · inclusive interval | missing | 52.09715 ✓ | missing | — |
| lum_span · K=10000, t=4.345000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.345000000 s | 4.345 · rel 1e-08 | missing | 4.345 ✓ | missing | — |
| contact · K=10000, t=4.345000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.345000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.345000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.505000000 s | [12, 245] · inclusive interval | missing | 139.5153 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.505000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.505000000 s | 10 · inclusive interval | missing | 52.09712 ✓ | missing | — |
| lum_span · K=10000, t=4.505000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.505000000 s | 4.505 · rel 1e-08 | missing | 4.505 ✓ | missing | — |
| contact · K=10000, t=4.505000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.505000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.505000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.665000000 s | [12, 245] · inclusive interval | missing | 139.5177 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.665000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.665000000 s | 10 · inclusive interval | missing | 52.0965 ✓ | missing | — |
| lum_span · K=10000, t=4.665000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.665000000 s | 4.665 · rel 1e-08 | missing | 4.665 ✓ | missing | — |
| contact · K=10000, t=4.665000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.665000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.665000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.825000000 s | [12, 245] · inclusive interval | missing | 139.5177 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.825000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.825000000 s | 10 · inclusive interval | missing | 52.09648 ✓ | missing | — |
| lum_span · K=10000, t=4.825000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.825000000 s | 4.825 · rel 1e-08 | missing | 4.825 ✓ | missing | — |
| contact · K=10000, t=4.825000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.825000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.825000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=10000, t=4.985000000 s | [12, 245] · inclusive interval | missing | 139.5139 ✓ | missing | — |
| nonblack_frac · K=10000, t=4.985000000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=10000, t=4.985000000 s | 10 · inclusive interval | missing | 52.09737 ✓ | missing | — |
| lum_span · K=10000, t=4.985000000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=10000, t=4.985000000 s | 4.985 · rel 1e-08 | missing | 4.985 ✓ | missing | — |
| contact · K=10000, t=4.985000000 s | True · required | missing | True ✓ | missing | — |
| lag · K=10000, t=4.985000000 s | 8.4905 · rel 0.03 | missing | 8.4905 ✓ | missing | — |
| gap · K=10000, t=4.985000000 s | [11.74451, 15.74451] · inclusive interval | missing | 13 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.008700000 s | [12, 245] · inclusive interval | missing | 150.3871 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.008700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.008700000 s | 10 · inclusive interval | missing | 23.63242 ✓ | missing | — |
| lum_span · K=1e+06, t=0.008700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.008700000 s | 0.0087 · rel 1e-08 | missing | 0.0087 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.152700000 s | [12, 245] · inclusive interval | missing | 150.3878 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.152700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.152700000 s | 10 · inclusive interval | missing | 23.63156 ✓ | missing | — |
| lum_span · K=1e+06, t=0.152700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.152700000 s | 0.1527 · rel 1e-08 | missing | 0.1527 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.328700000 s | [12, 245] · inclusive interval | missing | 150.3895 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.328700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.328700000 s | 10 · inclusive interval | missing | 23.62923 ✓ | missing | — |
| lum_span · K=1e+06, t=0.328700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.328700000 s | 0.3287 · rel 1e-08 | missing | 0.3287 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.488700000 s | [12, 245] · inclusive interval | missing | 150.3896 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.488700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.488700000 s | 10 · inclusive interval | missing | 23.62885 ✓ | missing | — |
| lum_span · K=1e+06, t=0.488700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.488700000 s | 0.4887 · rel 1e-08 | missing | 0.4887 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.648700000 s | [12, 245] · inclusive interval | missing | 150.3911 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.648700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.648700000 s | 10 · inclusive interval | missing | 23.62659 ✓ | missing | — |
| lum_span · K=1e+06, t=0.648700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.648700000 s | 0.6487 · rel 1e-08 | missing | 0.6487 ✓ | missing | — |
| lag · K=1e+06, t=0.648700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=0.648700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.808700000 s | [12, 245] · inclusive interval | missing | 148.8595 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.808700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.808700000 s | 10 · inclusive interval | missing | 31.02992 ✓ | missing | — |
| lum_span · K=1e+06, t=0.808700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.808700000 s | 0.8087 · rel 1e-08 | missing | 0.8087 ✓ | missing | — |
| lag · K=1e+06, t=0.808700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=0.808700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=0.968700000 s | [12, 245] · inclusive interval | missing | 146.3589 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=0.968700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=0.968700000 s | 10 · inclusive interval | missing | 39.96187 ✓ | missing | — |
| lum_span · K=1e+06, t=0.968700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=0.968700000 s | 0.9687 · rel 1e-08 | missing | 0.9687 ✓ | missing | — |
| lag · K=1e+06, t=0.968700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=0.968700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=1.128700000 s | [12, 245] · inclusive interval | missing | 144.5318 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=1.128700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=1.128700000 s | 10 · inclusive interval | missing | 45.82599 ✓ | missing | — |
| lum_span · K=1e+06, t=1.128700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=1.128700000 s | 1.1287 · rel 1e-08 | missing | 1.1287 ✓ | missing | — |
| lag · K=1e+06, t=1.128700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=1.128700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=1.288700000 s | [12, 245] · inclusive interval | missing | 142.6946 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=1.288700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=1.288700000 s | 10 · inclusive interval | missing | 50.72096 ✓ | missing | — |
| lum_span · K=1e+06, t=1.288700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=1.288700000 s | 1.2887 · rel 1e-08 | missing | 1.2887 ✓ | missing | — |
| lag · K=1e+06, t=1.288700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=1.288700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=1.448700000 s | [12, 245] · inclusive interval | missing | 140.8501 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=1.448700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=1.448700000 s | 10 · inclusive interval | missing | 51.9746 ✓ | missing | — |
| lum_span · K=1e+06, t=1.448700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=1.448700000 s | 1.4487 · rel 1e-08 | missing | 1.4487 ✓ | missing | — |
| lag · K=1e+06, t=1.448700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=1.448700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=1.608700000 s | [12, 245] · inclusive interval | missing | 139.0083 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=1.608700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=1.608700000 s | 10 · inclusive interval | missing | 51.98663 ✓ | missing | — |
| lum_span · K=1e+06, t=1.608700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=1.608700000 s | 1.6087 · rel 1e-08 | missing | 1.6087 ✓ | missing | — |
| lag · K=1e+06, t=1.608700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=1.608700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=1.768700000 s | [12, 245] · inclusive interval | missing | 138.0121 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=1.768700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=1.768700000 s | 10 · inclusive interval | missing | 51.98895 ✓ | missing | — |
| lum_span · K=1e+06, t=1.768700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=1.768700000 s | 1.7687 · rel 1e-08 | missing | 1.7687 ✓ | missing | — |
| lag · K=1e+06, t=1.768700000 s | 0.8 · rel 0.03 | missing | 0.8 ✓ | missing | — |
| gap · K=1e+06, t=1.768700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=1.928700000 s | [12, 245] · inclusive interval | missing | 138.8352 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=1.928700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=1.928700000 s | 10 · inclusive interval | missing | 52.01886 ✓ | missing | — |
| lum_span · K=1e+06, t=1.928700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=1.928700000 s | 1.9287 · rel 1e-08 | missing | 1.9287 ✓ | missing | — |
| mean_lum · K=1e+06, t=2.088700000 s | [12, 245] · inclusive interval | missing | 139.9418 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=2.088700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=2.088700000 s | 10 · inclusive interval | missing | 52.01813 ✓ | missing | — |
| lum_span · K=1e+06, t=2.088700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=2.088700000 s | 2.0887 · rel 1e-08 | missing | 2.0887 ✓ | missing | — |
| mean_lum · K=1e+06, t=2.248700000 s | [12, 245] · inclusive interval | missing | 139.9414 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=2.248700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=2.248700000 s | 10 · inclusive interval | missing | 52.01814 ✓ | missing | — |
| lum_span · K=1e+06, t=2.248700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=2.248700000 s | 2.2487 · rel 1e-08 | missing | 2.2487 ✓ | missing | — |
| mean_lum · K=1e+06, t=2.408700000 s | [12, 245] · inclusive interval | missing | 139.9439 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=2.408700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=2.408700000 s | 10 · inclusive interval | missing | 52.01749 ✓ | missing | — |
| lum_span · K=1e+06, t=2.408700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=2.408700000 s | 2.4087 · rel 1e-08 | missing | 2.4087 ✓ | missing | — |
| mean_lum · K=1e+06, t=2.568700000 s | [12, 245] · inclusive interval | missing | 139.9462 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=2.568700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=2.568700000 s | 10 · inclusive interval | missing | 52.01688 ✓ | missing | — |
| lum_span · K=1e+06, t=2.568700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=2.568700000 s | 2.5687 · rel 1e-08 | missing | 2.5687 ✓ | missing | — |
| contact · K=1e+06, t=2.568700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=2.568700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=2.568700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=2.728700000 s | [12, 245] · inclusive interval | missing | 139.9423 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=2.728700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=2.728700000 s | 10 · inclusive interval | missing | 52.0179 ✓ | missing | — |
| lum_span · K=1e+06, t=2.728700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=2.728700000 s | 2.7287 · rel 1e-08 | missing | 2.7287 ✓ | missing | — |
| contact · K=1e+06, t=2.728700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=2.728700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=2.728700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=2.888700000 s | [12, 245] · inclusive interval | missing | 139.9419 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=2.888700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=2.888700000 s | 10 · inclusive interval | missing | 52.018 ✓ | missing | — |
| lum_span · K=1e+06, t=2.888700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=2.888700000 s | 2.8887 · rel 1e-08 | missing | 2.8887 ✓ | missing | — |
| contact · K=1e+06, t=2.888700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=2.888700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=2.888700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=3.048700000 s | [12, 245] · inclusive interval | missing | 139.942 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=3.048700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=3.048700000 s | 10 · inclusive interval | missing | 52.01803 ✓ | missing | — |
| lum_span · K=1e+06, t=3.048700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=3.048700000 s | 3.0487 · rel 1e-08 | missing | 3.0487 ✓ | missing | — |
| contact · K=1e+06, t=3.048700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=3.048700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=3.048700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=3.208700000 s | [12, 245] · inclusive interval | missing | 139.9423 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=3.208700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=3.208700000 s | 10 · inclusive interval | missing | 52.01797 ✓ | missing | — |
| lum_span · K=1e+06, t=3.208700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=3.208700000 s | 3.2087 · rel 1e-08 | missing | 3.2087 ✓ | missing | — |
| contact · K=1e+06, t=3.208700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=3.208700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=3.208700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=3.368700000 s | [12, 245] · inclusive interval | missing | 139.9425 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=3.368700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=3.368700000 s | 10 · inclusive interval | missing | 52.0178 ✓ | missing | — |
| lum_span · K=1e+06, t=3.368700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=3.368700000 s | 3.3687 · rel 1e-08 | missing | 3.3687 ✓ | missing | — |
| contact · K=1e+06, t=3.368700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=3.368700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=3.368700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=3.528700000 s | [12, 245] · inclusive interval | missing | 139.9452 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=3.528700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=3.528700000 s | 10 · inclusive interval | missing | 52.01708 ✓ | missing | — |
| lum_span · K=1e+06, t=3.528700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=3.528700000 s | 3.5287 · rel 1e-08 | missing | 3.5287 ✓ | missing | — |
| contact · K=1e+06, t=3.528700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=3.528700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=3.528700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=3.688700000 s | [12, 245] · inclusive interval | missing | 139.9451 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=3.688700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=3.688700000 s | 10 · inclusive interval | missing | 52.01721 ✓ | missing | — |
| lum_span · K=1e+06, t=3.688700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=3.688700000 s | 3.6887 · rel 1e-08 | missing | 3.6887 ✓ | missing | — |
| contact · K=1e+06, t=3.688700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=3.688700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=3.688700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=3.848700000 s | [12, 245] · inclusive interval | missing | 139.9407 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=3.848700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=3.848700000 s | 10 · inclusive interval | missing | 52.01832 ✓ | missing | — |
| lum_span · K=1e+06, t=3.848700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=3.848700000 s | 3.8487 · rel 1e-08 | missing | 3.8487 ✓ | missing | — |
| contact · K=1e+06, t=3.848700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=3.848700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=3.848700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.008700000 s | [12, 245] · inclusive interval | missing | 139.941 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.008700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.008700000 s | 10 · inclusive interval | missing | 52.01829 ✓ | missing | — |
| lum_span · K=1e+06, t=4.008700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.008700000 s | 4.0087 · rel 1e-08 | missing | 4.0087 ✓ | missing | — |
| contact · K=1e+06, t=4.008700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.008700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.008700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.184700000 s | [12, 245] · inclusive interval | missing | 139.944 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.184700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.184700000 s | 10 · inclusive interval | missing | 52.01745 ✓ | missing | — |
| lum_span · K=1e+06, t=4.184700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.184700000 s | 4.1847 · rel 1e-08 | missing | 4.1847 ✓ | missing | — |
| contact · K=1e+06, t=4.184700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.184700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.184700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.344700000 s | [12, 245] · inclusive interval | missing | 139.9444 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.344700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.344700000 s | 10 · inclusive interval | missing | 52.01737 ✓ | missing | — |
| lum_span · K=1e+06, t=4.344700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.344700000 s | 4.3447 · rel 1e-08 | missing | 4.3447 ✓ | missing | — |
| contact · K=1e+06, t=4.344700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.344700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.344700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.504700000 s | [12, 245] · inclusive interval | missing | 139.944 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.504700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.504700000 s | 10 · inclusive interval | missing | 52.01747 ✓ | missing | — |
| lum_span · K=1e+06, t=4.504700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.504700000 s | 4.5047 · rel 1e-08 | missing | 4.5047 ✓ | missing | — |
| contact · K=1e+06, t=4.504700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.504700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.504700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.664700000 s | [12, 245] · inclusive interval | missing | 139.9431 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.664700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.664700000 s | 10 · inclusive interval | missing | 52.01769 ✓ | missing | — |
| lum_span · K=1e+06, t=4.664700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.664700000 s | 4.6647 · rel 1e-08 | missing | 4.6647 ✓ | missing | — |
| contact · K=1e+06, t=4.664700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.664700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.664700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.824700000 s | [12, 245] · inclusive interval | missing | 139.9421 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.824700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.824700000 s | 10 · inclusive interval | missing | 52.01798 ✓ | missing | — |
| lum_span · K=1e+06, t=4.824700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.824700000 s | 4.8247 · rel 1e-08 | missing | 4.8247 ✓ | missing | — |
| contact · K=1e+06, t=4.824700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.824700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.824700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=1e+06, t=4.984700000 s | [12, 245] · inclusive interval | missing | 139.9406 ✓ | missing | — |
| nonblack_frac · K=1e+06, t=4.984700000 s | [0.5, 1] · inclusive interval | missing | 1 ✓ | missing | — |
| channel_std · K=1e+06, t=4.984700000 s | 10 · inclusive interval | missing | 52.01834 ✓ | missing | — |
| lum_span · K=1e+06, t=4.984700000 s | [40, 255] · inclusive interval | missing | 119 ✓ | missing | — |
| sample_time · K=1e+06, t=4.984700000 s | 4.9847 · rel 1e-08 | missing | 4.9847 ✓ | missing | — |
| contact · K=1e+06, t=4.984700000 s | True · required | missing | True ✓ | missing | — |
| lag · K=1e+06, t=4.984700000 s | 0.804905 · rel 0.03 | missing | 0.804905 ✓ | missing | — |
| gap · K=1e+06, t=4.984700000 s | [-1, 2] · inclusive interval | missing | 1 ✓ | missing | — |
| mean_lum · K=10000, t=0.000000000 s | [12, 245] · inclusive interval | missing | missing | 128.5975 ✓ | — |
| nonblack_frac · K=10000, t=0.000000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.000000000 s | 10 · inclusive interval | missing | missing | 56.25159 ✓ | — |
| lum_span · K=10000, t=0.000000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| mean_lum · K=10000, t=0.161000000 s | [12, 245] · inclusive interval | missing | missing | 128.5716 ✓ | — |
| nonblack_frac · K=10000, t=0.161000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.161000000 s | 10 · inclusive interval | missing | missing | 56.24117 ✓ | — |
| lum_span · K=10000, t=0.161000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=0.161000000 s | 0.161 · rel 1e-08 | missing | missing | 0.161 ✓ | — |
| mean_lum · K=10000, t=0.321000000 s | [12, 245] · inclusive interval | missing | missing | 128.5595 ✓ | — |
| nonblack_frac · K=10000, t=0.321000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.321000000 s | 10 · inclusive interval | missing | missing | 56.23985 ✓ | — |
| lum_span · K=10000, t=0.321000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=0.321000000 s | 0.321 · rel 1e-08 | missing | missing | 0.321 ✓ | — |
| mean_lum · K=10000, t=0.482000000 s | [12, 245] · inclusive interval | missing | missing | 128.5478 ✓ | — |
| nonblack_frac · K=10000, t=0.482000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.482000000 s | 10 · inclusive interval | missing | missing | 56.23676 ✓ | — |
| lum_span · K=10000, t=0.482000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=0.482000000 s | 0.482 · rel 1e-08 | missing | missing | 0.482 ✓ | — |
| mean_lum · K=10000, t=0.643000000 s | [12, 245] · inclusive interval | missing | missing | 128.5353 ✓ | — |
| nonblack_frac · K=10000, t=0.643000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.643000000 s | 10 · inclusive interval | missing | missing | 56.23496 ✓ | — |
| lum_span · K=10000, t=0.643000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=0.643000000 s | 0.643 · rel 1e-08 | missing | missing | 0.643 ✓ | — |
| lag · K=10000, t=0.643000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=0.643000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=0.803000000 s | [12, 245] · inclusive interval | missing | missing | 128.524 ✓ | — |
| nonblack_frac · K=10000, t=0.803000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.803000000 s | 10 · inclusive interval | missing | missing | 56.23324 ✓ | — |
| lum_span · K=10000, t=0.803000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=0.803000000 s | 0.803 · rel 1e-08 | missing | missing | 0.803 ✓ | — |
| lag · K=10000, t=0.803000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=0.803000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=0.964000000 s | [12, 245] · inclusive interval | missing | missing | 128.5126 ✓ | — |
| nonblack_frac · K=10000, t=0.964000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=0.964000000 s | 10 · inclusive interval | missing | missing | 56.23221 ✓ | — |
| lum_span · K=10000, t=0.964000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=0.964000000 s | 0.964 · rel 1e-08 | missing | missing | 0.964 ✓ | — |
| lag · K=10000, t=0.964000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=0.964000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=1.125000000 s | [12, 245] · inclusive interval | missing | missing | 128.5001 ✓ | — |
| nonblack_frac · K=10000, t=1.125000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=1.125000000 s | 10 · inclusive interval | missing | missing | 56.23137 ✓ | — |
| lum_span · K=10000, t=1.125000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=1.125000000 s | 1.125 · rel 1e-08 | missing | missing | 1.125 ✓ | — |
| lag · K=10000, t=1.125000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=1.125000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=1.285000000 s | [12, 245] · inclusive interval | missing | missing | 128.4888 ✓ | — |
| nonblack_frac · K=10000, t=1.285000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=1.285000000 s | 10 · inclusive interval | missing | missing | 56.2301 ✓ | — |
| lum_span · K=10000, t=1.285000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=1.285000000 s | 1.285 · rel 1e-08 | missing | missing | 1.285 ✓ | — |
| lag · K=10000, t=1.285000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=1.285000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=1.446000000 s | [12, 245] · inclusive interval | missing | missing | 128.47 ✓ | — |
| nonblack_frac · K=10000, t=1.446000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=1.446000000 s | 10 · inclusive interval | missing | missing | 56.23713 ✓ | — |
| lum_span · K=10000, t=1.446000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=1.446000000 s | 1.446 · rel 1e-08 | missing | missing | 1.446 ✓ | — |
| lag · K=10000, t=1.446000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=1.446000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=1.606000000 s | [12, 245] · inclusive interval | missing | missing | 128.4386 ✓ | — |
| nonblack_frac · K=10000, t=1.606000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=1.606000000 s | 10 · inclusive interval | missing | missing | 56.23661 ✓ | — |
| lum_span · K=10000, t=1.606000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=1.606000000 s | 1.606 · rel 1e-08 | missing | missing | 1.606 ✓ | — |
| lag · K=10000, t=1.606000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=1.606000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=1.767000000 s | [12, 245] · inclusive interval | missing | missing | 128.441 ✓ | — |
| nonblack_frac · K=10000, t=1.767000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=1.767000000 s | 10 · inclusive interval | missing | missing | 56.24382 ✓ | — |
| lum_span · K=10000, t=1.767000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=1.767000000 s | 1.767 · rel 1e-08 | missing | missing | 1.767 ✓ | — |
| lag · K=10000, t=1.767000000 s | 8 · rel 0.03 | missing | missing | 8 ✓ | — |
| gap · K=10000, t=1.767000000 s | [11.77976, 15.77976] · inclusive interval | missing | missing | 13 ✓ | — |
| mean_lum · K=10000, t=1.928000000 s | [12, 245] · inclusive interval | missing | missing | 128.4003 ✓ | — |
| nonblack_frac · K=10000, t=1.928000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=1.928000000 s | 10 · inclusive interval | missing | missing | 56.26895 ✓ | — |
| lum_span · K=10000, t=1.928000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=1.928000000 s | 1.928 · rel 1e-08 | missing | missing | 1.928 ✓ | — |
| mean_lum · K=10000, t=2.088000000 s | [12, 245] · inclusive interval | missing | missing | 128.3805 ✓ | — |
| nonblack_frac · K=10000, t=2.088000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=2.088000000 s | 10 · inclusive interval | missing | missing | 56.28483 ✓ | — |
| lum_span · K=10000, t=2.088000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=10000, t=2.088000000 s | 2.088 · rel 1e-08 | missing | missing | 2.088 ✓ | — |
| mean_lum · K=10000, t=2.410000000 s | [12, 245] · inclusive interval | missing | missing | 128.4328 ✓ | — |
| nonblack_frac · K=10000, t=2.410000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=2.410000000 s | 10 · inclusive interval | missing | missing | 56.28661 ✓ | — |
| lum_span · K=10000, t=2.410000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=2.410000000 s | 2.41 · rel 1e-08 | missing | missing | 2.41 ✓ | — |
| mean_lum · K=10000, t=2.570000000 s | [12, 245] · inclusive interval | missing | missing | 128.4403 ✓ | — |
| nonblack_frac · K=10000, t=2.570000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=2.570000000 s | 10 · inclusive interval | missing | missing | 56.28713 ✓ | — |
| lum_span · K=10000, t=2.570000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=2.570000000 s | 2.57 · rel 1e-08 | missing | missing | 2.57 ✓ | — |
| contact · K=10000, t=2.570000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=2.570000000 s | 8.4985 · rel 0.03 | missing | missing | 8.511431 ✓ | — |
| gap · K=10000, t=2.570000000 s | [12.66068, 16.66068] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=2.731000000 s | [12, 245] · inclusive interval | missing | missing | 128.4309 ✓ | — |
| nonblack_frac · K=10000, t=2.731000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=2.731000000 s | 10 · inclusive interval | missing | missing | 56.28314 ✓ | — |
| lum_span · K=10000, t=2.731000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=2.731000000 s | 2.731 · rel 1e-08 | missing | missing | 2.731 ✓ | — |
| contact · K=10000, t=2.731000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=2.731000000 s | 8.4985 · rel 0.03 | missing | missing | 8.571312 ✓ | — |
| gap · K=10000, t=2.731000000 s | [12.76383, 16.76383] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=2.892000000 s | [12, 245] · inclusive interval | missing | missing | 128.4184 ✓ | — |
| nonblack_frac · K=10000, t=2.892000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=2.892000000 s | 10 · inclusive interval | missing | missing | 56.28437 ✓ | — |
| lum_span · K=10000, t=2.892000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=2.892000000 s | 2.892 · rel 1e-08 | missing | missing | 2.892 ✓ | — |
| contact · K=10000, t=2.892000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=2.892000000 s | 8.4985 · rel 0.03 | missing | missing | 8.536373 ✓ | — |
| gap · K=10000, t=2.892000000 s | [12.70364, 16.70364] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=3.052000000 s | [12, 245] · inclusive interval | missing | missing | 128.4055 ✓ | — |
| nonblack_frac · K=10000, t=3.052000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=3.052000000 s | 10 · inclusive interval | missing | missing | 56.28625 ✓ | — |
| lum_span · K=10000, t=3.052000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=3.052000000 s | 3.052 · rel 1e-08 | missing | missing | 3.052 ✓ | — |
| contact · K=10000, t=3.052000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=3.052000000 s | 8.4985 · rel 0.03 | missing | missing | 8.556657 ✓ | — |
| gap · K=10000, t=3.052000000 s | [12.73858, 16.73858] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=3.213000000 s | [12, 245] · inclusive interval | missing | missing | 128.3892 ✓ | — |
| nonblack_frac · K=10000, t=3.213000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=3.213000000 s | 10 · inclusive interval | missing | missing | 56.29011 ✓ | — |
| lum_span · K=10000, t=3.213000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=3.213000000 s | 3.213 · rel 1e-08 | missing | missing | 3.213 ✓ | — |
| contact · K=10000, t=3.213000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=3.213000000 s | 8.4985 · rel 0.03 | missing | missing | 8.565455 ✓ | — |
| gap · K=10000, t=3.213000000 s | [12.75374, 16.75374] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=3.374000000 s | [12, 245] · inclusive interval | missing | missing | 128.376 ✓ | — |
| nonblack_frac · K=10000, t=3.374000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=3.374000000 s | 10 · inclusive interval | missing | missing | 56.29895 ✓ | — |
| lum_span · K=10000, t=3.374000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=3.374000000 s | 3.374 · rel 1e-08 | missing | missing | 3.374 ✓ | — |
| contact · K=10000, t=3.374000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=3.374000000 s | 8.4985 · rel 0.03 | missing | missing | 8.534201 ✓ | — |
| gap · K=10000, t=3.374000000 s | [12.6999, 16.6999] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=3.534000000 s | [12, 245] · inclusive interval | missing | missing | 128.3467 ✓ | — |
| nonblack_frac · K=10000, t=3.534000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=3.534000000 s | 10 · inclusive interval | missing | missing | 56.30281 ✓ | — |
| lum_span · K=10000, t=3.534000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=3.534000000 s | 3.534 · rel 1e-08 | missing | missing | 3.534 ✓ | — |
| contact · K=10000, t=3.534000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=3.534000000 s | 8.4985 · rel 0.03 | missing | missing | 8.53075 ✓ | — |
| gap · K=10000, t=3.534000000 s | [12.69396, 16.69396] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=3.695000000 s | [12, 245] · inclusive interval | missing | missing | 128.3162 ✓ | — |
| nonblack_frac · K=10000, t=3.695000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=3.695000000 s | 10 · inclusive interval | missing | missing | 56.30415 ✓ | — |
| lum_span · K=10000, t=3.695000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=3.695000000 s | 3.695 · rel 1e-08 | missing | missing | 3.695 ✓ | — |
| contact · K=10000, t=3.695000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=3.695000000 s | 8.4985 · rel 0.03 | missing | missing | 8.532915 ✓ | — |
| gap · K=10000, t=3.695000000 s | [12.69769, 16.69769] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=3.855000000 s | [12, 245] · inclusive interval | missing | missing | 128.2907 ✓ | — |
| nonblack_frac · K=10000, t=3.855000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=3.855000000 s | 10 · inclusive interval | missing | missing | 56.30654 ✓ | — |
| lum_span · K=10000, t=3.855000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=3.855000000 s | 3.855 · rel 1e-08 | missing | missing | 3.855 ✓ | — |
| contact · K=10000, t=3.855000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=3.855000000 s | 8.4985 · rel 0.03 | missing | missing | 8.549744 ✓ | — |
| gap · K=10000, t=3.855000000 s | [12.72667, 16.72667] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.016000000 s | [12, 245] · inclusive interval | missing | missing | 128.2672 ✓ | — |
| nonblack_frac · K=10000, t=4.016000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.016000000 s | 10 · inclusive interval | missing | missing | 56.30771 ✓ | — |
| lum_span · K=10000, t=4.016000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.016000000 s | 4.016 · rel 1e-08 | missing | missing | 4.016 ✓ | — |
| contact · K=10000, t=4.016000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.016000000 s | 8.4985 · rel 0.03 | missing | missing | 8.500053 ✓ | — |
| gap · K=10000, t=4.016000000 s | [12.64108, 16.64108] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.177000000 s | [12, 245] · inclusive interval | missing | missing | 128.2407 ✓ | — |
| nonblack_frac · K=10000, t=4.177000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.177000000 s | 10 · inclusive interval | missing | missing | 56.30962 ✓ | — |
| lum_span · K=10000, t=4.177000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.177000000 s | 4.177 · rel 1e-08 | missing | missing | 4.177 ✓ | — |
| contact · K=10000, t=4.177000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.177000000 s | 8.4985 · rel 0.03 | missing | missing | 8.525202 ✓ | — |
| gap · K=10000, t=4.177000000 s | [12.6844, 16.6844] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.337000000 s | [12, 245] · inclusive interval | missing | missing | 128.2047 ✓ | — |
| nonblack_frac · K=10000, t=4.337000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.337000000 s | 10 · inclusive interval | missing | missing | 56.30987 ✓ | — |
| lum_span · K=10000, t=4.337000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.337000000 s | 4.337 · rel 1e-08 | missing | missing | 4.337 ✓ | — |
| contact · K=10000, t=4.337000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.337000000 s | 8.4985 · rel 0.03 | missing | missing | 8.545122 ✓ | — |
| gap · K=10000, t=4.337000000 s | [12.71871, 16.71871] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.498000000 s | [12, 245] · inclusive interval | missing | missing | 128.1524 ✓ | — |
| nonblack_frac · K=10000, t=4.498000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.498000000 s | 10 · inclusive interval | missing | missing | 56.30819 ✓ | — |
| lum_span · K=10000, t=4.498000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.498000000 s | 4.498 · rel 1e-08 | missing | missing | 4.498 ✓ | — |
| contact · K=10000, t=4.498000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.498000000 s | 8.4985 · rel 0.03 | missing | missing | 8.579123 ✓ | — |
| gap · K=10000, t=4.498000000 s | [12.77728, 16.77728] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.659000000 s | [12, 245] · inclusive interval | missing | missing | 128.0927 ✓ | — |
| nonblack_frac · K=10000, t=4.659000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.659000000 s | 10 · inclusive interval | missing | missing | 56.30784 ✓ | — |
| lum_span · K=10000, t=4.659000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.659000000 s | 4.659 · rel 1e-08 | missing | missing | 4.659 ✓ | — |
| contact · K=10000, t=4.659000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.659000000 s | 8.4985 · rel 0.03 | missing | missing | 8.573997 ✓ | — |
| gap · K=10000, t=4.659000000 s | [12.76845, 16.76845] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.819000000 s | [12, 245] · inclusive interval | missing | missing | 128.0431 ✓ | — |
| nonblack_frac · K=10000, t=4.819000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.819000000 s | 10 · inclusive interval | missing | missing | 56.31026 ✓ | — |
| lum_span · K=10000, t=4.819000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.819000000 s | 4.819 · rel 1e-08 | missing | missing | 4.819 ✓ | — |
| contact · K=10000, t=4.819000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.819000000 s | 8.4985 · rel 0.03 | missing | missing | 8.583345 ✓ | — |
| gap · K=10000, t=4.819000000 s | [12.78455, 16.78455] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=10000, t=4.980000000 s | [12, 245] · inclusive interval | missing | missing | 128.0206 ✓ | — |
| nonblack_frac · K=10000, t=4.980000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=10000, t=4.980000000 s | 10 · inclusive interval | missing | missing | 56.31163 ✓ | — |
| lum_span · K=10000, t=4.980000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=10000, t=4.980000000 s | 4.98 · rel 1e-08 | missing | missing | 4.98 ✓ | — |
| contact · K=10000, t=4.980000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=10000, t=4.980000000 s | 8.4985 · rel 0.03 | missing | missing | 8.52011 ✓ | — |
| gap · K=10000, t=4.980000000 s | [12.67563, 16.67563] · inclusive interval | missing | missing | 14 ✓ | — |
| mean_lum · K=1e+06, t=0.000000000 s | [12, 245] · inclusive interval | missing | missing | 128.5975 ✓ | — |
| nonblack_frac · K=1e+06, t=0.000000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.000000000 s | 10 · inclusive interval | missing | missing | 56.25159 ✓ | — |
| lum_span · K=1e+06, t=0.000000000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| mean_lum · K=1e+06, t=0.160600000 s | [12, 245] · inclusive interval | missing | missing | 128.5702 ✓ | — |
| nonblack_frac · K=1e+06, t=0.160600000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.160600000 s | 10 · inclusive interval | missing | missing | 56.24064 ✓ | — |
| lum_span · K=1e+06, t=0.160600000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=0.160600000 s | 0.1606 · rel 1e-08 | missing | missing | 0.1606 ✓ | — |
| mean_lum · K=1e+06, t=0.321300000 s | [12, 245] · inclusive interval | missing | missing | 128.5582 ✓ | — |
| nonblack_frac · K=1e+06, t=0.321300000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.321300000 s | 10 · inclusive interval | missing | missing | 56.23919 ✓ | — |
| lum_span · K=1e+06, t=0.321300000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=0.321300000 s | 0.3213 · rel 1e-08 | missing | missing | 0.3213 ✓ | — |
| mean_lum · K=1e+06, t=0.481900000 s | [12, 245] · inclusive interval | missing | missing | 128.5464 ✓ | — |
| nonblack_frac · K=1e+06, t=0.481900000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.481900000 s | 10 · inclusive interval | missing | missing | 56.23638 ✓ | — |
| lum_span · K=1e+06, t=0.481900000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=0.481900000 s | 0.4819 · rel 1e-08 | missing | missing | 0.4819 ✓ | — |
| mean_lum · K=1e+06, t=0.642600000 s | [12, 245] · inclusive interval | missing | missing | 128.5343 ✓ | — |
| nonblack_frac · K=1e+06, t=0.642600000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.642600000 s | 10 · inclusive interval | missing | missing | 56.2346 ✓ | — |
| lum_span · K=1e+06, t=0.642600000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=0.642600000 s | 0.6426 · rel 1e-08 | missing | missing | 0.6426 ✓ | — |
| lag · K=1e+06, t=0.642600000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=0.642600000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=0.803200000 s | [12, 245] · inclusive interval | missing | missing | 128.5221 ✓ | — |
| nonblack_frac · K=1e+06, t=0.803200000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.803200000 s | 10 · inclusive interval | missing | missing | 56.23251 ✓ | — |
| lum_span · K=1e+06, t=0.803200000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=0.803200000 s | 0.8032 · rel 1e-08 | missing | missing | 0.8032 ✓ | — |
| lag · K=1e+06, t=0.803200000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=0.803200000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=0.963900000 s | [12, 245] · inclusive interval | missing | missing | 128.5106 ✓ | — |
| nonblack_frac · K=1e+06, t=0.963900000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=0.963900000 s | 10 · inclusive interval | missing | missing | 56.23257 ✓ | — |
| lum_span · K=1e+06, t=0.963900000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=0.963900000 s | 0.9639 · rel 1e-08 | missing | missing | 0.9639 ✓ | — |
| lag · K=1e+06, t=0.963900000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=0.963900000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=1.124500000 s | [12, 245] · inclusive interval | missing | missing | 128.4989 ✓ | — |
| nonblack_frac · K=1e+06, t=1.124500000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=1.124500000 s | 10 · inclusive interval | missing | missing | 56.23068 ✓ | — |
| lum_span · K=1e+06, t=1.124500000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=1.124500000 s | 1.1245 · rel 1e-08 | missing | missing | 1.1245 ✓ | — |
| lag · K=1e+06, t=1.124500000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=1.124500000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=1.285200000 s | [12, 245] · inclusive interval | missing | missing | 128.4873 ✓ | — |
| nonblack_frac · K=1e+06, t=1.285200000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=1.285200000 s | 10 · inclusive interval | missing | missing | 56.2304 ✓ | — |
| lum_span · K=1e+06, t=1.285200000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=1.285200000 s | 1.2852 · rel 1e-08 | missing | missing | 1.2852 ✓ | — |
| lag · K=1e+06, t=1.285200000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=1.285200000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=1.445800000 s | [12, 245] · inclusive interval | missing | missing | 128.4677 ✓ | — |
| nonblack_frac · K=1e+06, t=1.445800000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=1.445800000 s | 10 · inclusive interval | missing | missing | 56.23658 ✓ | — |
| lum_span · K=1e+06, t=1.445800000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=1.445800000 s | 1.4458 · rel 1e-08 | missing | missing | 1.4458 ✓ | — |
| lag · K=1e+06, t=1.445800000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=1.445800000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=1.606500000 s | [12, 245] · inclusive interval | missing | missing | 128.4344 ✓ | — |
| nonblack_frac · K=1e+06, t=1.606500000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=1.606500000 s | 10 · inclusive interval | missing | missing | 56.23603 ✓ | — |
| lum_span · K=1e+06, t=1.606500000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=1.606500000 s | 1.6065 · rel 1e-08 | missing | missing | 1.6065 ✓ | — |
| lag · K=1e+06, t=1.606500000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=1.606500000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=1.767100000 s | [12, 245] · inclusive interval | missing | missing | 128.4411 ✓ | — |
| nonblack_frac · K=1e+06, t=1.767100000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=1.767100000 s | 10 · inclusive interval | missing | missing | 56.2446 ✓ | — |
| lum_span · K=1e+06, t=1.767100000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=1.767100000 s | 1.7671 · rel 1e-08 | missing | missing | 1.7671 ✓ | — |
| lag · K=1e+06, t=1.767100000 s | 0.8 · rel 0.03 | missing | missing | 0.8 ✓ | — |
| gap · K=1e+06, t=1.767100000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=1.927700000 s | [12, 245] · inclusive interval | missing | missing | 128.3948 ✓ | — |
| nonblack_frac · K=1e+06, t=1.927700000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=1.927700000 s | 10 · inclusive interval | missing | missing | 56.27165 ✓ | — |
| lum_span · K=1e+06, t=1.927700000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=1.927700000 s | 1.9277 · rel 1e-08 | missing | missing | 1.9277 ✓ | — |
| mean_lum · K=1e+06, t=2.088400000 s | [12, 245] · inclusive interval | missing | missing | 128.3823 ✓ | — |
| nonblack_frac · K=1e+06, t=2.088400000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=2.088400000 s | 10 · inclusive interval | missing | missing | 56.28459 ✓ | — |
| lum_span · K=1e+06, t=2.088400000 s | [40, 255] · inclusive interval | missing | missing | 152 ✓ | — |
| sample_time · K=1e+06, t=2.088400000 s | 2.0884 · rel 1e-08 | missing | missing | 2.0884 ✓ | — |
| mean_lum · K=1e+06, t=2.249000000 s | [12, 245] · inclusive interval | missing | missing | 128.4114 ✓ | — |
| nonblack_frac · K=1e+06, t=2.249000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=2.249000000 s | 10 · inclusive interval | missing | missing | 56.28447 ✓ | — |
| lum_span · K=1e+06, t=2.249000000 s | [40, 255] · inclusive interval | missing | missing | 173 ✓ | — |
| sample_time · K=1e+06, t=2.249000000 s | 2.249 · rel 1e-08 | missing | missing | 2.249 ✓ | — |
| mean_lum · K=1e+06, t=2.409700000 s | [12, 245] · inclusive interval | missing | missing | 128.435 ✓ | — |
| nonblack_frac · K=1e+06, t=2.409700000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=2.409700000 s | 10 · inclusive interval | missing | missing | 56.28565 ✓ | — |
| lum_span · K=1e+06, t=2.409700000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=2.409700000 s | 2.4097 · rel 1e-08 | missing | missing | 2.4097 ✓ | — |
| mean_lum · K=1e+06, t=2.570300000 s | [12, 245] · inclusive interval | missing | missing | 128.4377 ✓ | — |
| nonblack_frac · K=1e+06, t=2.570300000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=2.570300000 s | 10 · inclusive interval | missing | missing | 56.2875 ✓ | — |
| lum_span · K=1e+06, t=2.570300000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=2.570300000 s | 2.5703 · rel 1e-08 | missing | missing | 2.5703 ✓ | — |
| contact · K=1e+06, t=2.570300000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=2.570300000 s | 0.804985 · rel 0.03 | missing | missing | 0.8023361 ✓ | — |
| gap · K=1e+06, t=2.570300000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=2.731000000 s | [12, 245] · inclusive interval | missing | missing | 128.4289 ✓ | — |
| nonblack_frac · K=1e+06, t=2.731000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=2.731000000 s | 10 · inclusive interval | missing | missing | 56.28229 ✓ | — |
| lum_span · K=1e+06, t=2.731000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=2.731000000 s | 2.731 · rel 1e-08 | missing | missing | 2.731 ✓ | — |
| contact · K=1e+06, t=2.731000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=2.731000000 s | 0.804985 · rel 0.03 | missing | missing | 0.8031471 ✓ | — |
| gap · K=1e+06, t=2.731000000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=2.891600000 s | [12, 245] · inclusive interval | missing | missing | 128.4164 ✓ | — |
| nonblack_frac · K=1e+06, t=2.891600000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=2.891600000 s | 10 · inclusive interval | missing | missing | 56.28321 ✓ | — |
| lum_span · K=1e+06, t=2.891600000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=2.891600000 s | 2.8916 · rel 1e-08 | missing | missing | 2.8916 ✓ | — |
| contact · K=1e+06, t=2.891600000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=2.891600000 s | 0.804985 · rel 0.03 | missing | missing | 0.8021758 ✓ | — |
| gap · K=1e+06, t=2.891600000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=3.052300000 s | [12, 245] · inclusive interval | missing | missing | 128.4036 ✓ | — |
| nonblack_frac · K=1e+06, t=3.052300000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=3.052300000 s | 10 · inclusive interval | missing | missing | 56.28592 ✓ | — |
| lum_span · K=1e+06, t=3.052300000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=3.052300000 s | 3.0523 · rel 1e-08 | missing | missing | 3.0523 ✓ | — |
| contact · K=1e+06, t=3.052300000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=3.052300000 s | 0.804985 · rel 0.03 | missing | missing | 0.8133017 ✓ | — |
| gap · K=1e+06, t=3.052300000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=3.212900000 s | [12, 245] · inclusive interval | missing | missing | 128.3862 ✓ | — |
| nonblack_frac · K=1e+06, t=3.212900000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=3.212900000 s | 10 · inclusive interval | missing | missing | 56.29224 ✓ | — |
| lum_span · K=1e+06, t=3.212900000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=3.212900000 s | 3.2129 · rel 1e-08 | missing | missing | 3.2129 ✓ | — |
| contact · K=1e+06, t=3.212900000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=3.212900000 s | 0.804985 · rel 0.03 | missing | missing | 0.8013981 ✓ | — |
| gap · K=1e+06, t=3.212900000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=3.373500000 s | [12, 245] · inclusive interval | missing | missing | 128.3712 ✓ | — |
| nonblack_frac · K=1e+06, t=3.373500000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=3.373500000 s | 10 · inclusive interval | missing | missing | 56.2986 ✓ | — |
| lum_span · K=1e+06, t=3.373500000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=3.373500000 s | 3.3735 · rel 1e-08 | missing | missing | 3.3735 ✓ | — |
| contact · K=1e+06, t=3.373500000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=3.373500000 s | 0.804985 · rel 0.03 | missing | missing | 0.804082 ✓ | — |
| gap · K=1e+06, t=3.373500000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=3.534200000 s | [12, 245] · inclusive interval | missing | missing | 128.3428 ✓ | — |
| nonblack_frac · K=1e+06, t=3.534200000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=3.534200000 s | 10 · inclusive interval | missing | missing | 56.30389 ✓ | — |
| lum_span · K=1e+06, t=3.534200000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=3.534200000 s | 3.5342 · rel 1e-08 | missing | missing | 3.5342 ✓ | — |
| contact · K=1e+06, t=3.534200000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=3.534200000 s | 0.804985 · rel 0.03 | missing | missing | 0.8024099 ✓ | — |
| gap · K=1e+06, t=3.534200000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=3.694800000 s | [12, 245] · inclusive interval | missing | missing | 128.3137 ✓ | — |
| nonblack_frac · K=1e+06, t=3.694800000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=3.694800000 s | 10 · inclusive interval | missing | missing | 56.30264 ✓ | — |
| lum_span · K=1e+06, t=3.694800000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=3.694800000 s | 3.6948 · rel 1e-08 | missing | missing | 3.6948 ✓ | — |
| contact · K=1e+06, t=3.694800000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=3.694800000 s | 0.804985 · rel 0.03 | missing | missing | 0.8040242 ✓ | — |
| gap · K=1e+06, t=3.694800000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=3.855500000 s | [12, 245] · inclusive interval | missing | missing | 128.287 ✓ | — |
| nonblack_frac · K=1e+06, t=3.855500000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=3.855500000 s | 10 · inclusive interval | missing | missing | 56.30706 ✓ | — |
| lum_span · K=1e+06, t=3.855500000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=3.855500000 s | 3.8555 · rel 1e-08 | missing | missing | 3.8555 ✓ | — |
| contact · K=1e+06, t=3.855500000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=3.855500000 s | 0.804985 · rel 0.03 | missing | missing | 0.8024249 ✓ | — |
| gap · K=1e+06, t=3.855500000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.016100000 s | [12, 245] · inclusive interval | missing | missing | 128.2642 ✓ | — |
| nonblack_frac · K=1e+06, t=4.016100000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.016100000 s | 10 · inclusive interval | missing | missing | 56.30713 ✓ | — |
| lum_span · K=1e+06, t=4.016100000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.016100000 s | 4.0161 · rel 1e-08 | missing | missing | 4.0161 ✓ | — |
| contact · K=1e+06, t=4.016100000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.016100000 s | 0.804985 · rel 0.03 | missing | missing | 0.8021543 ✓ | — |
| gap · K=1e+06, t=4.016100000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.176800000 s | [12, 245] · inclusive interval | missing | missing | 128.2377 ✓ | — |
| nonblack_frac · K=1e+06, t=4.176800000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.176800000 s | 10 · inclusive interval | missing | missing | 56.30902 ✓ | — |
| lum_span · K=1e+06, t=4.176800000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.176800000 s | 4.1768 · rel 1e-08 | missing | missing | 4.1768 ✓ | — |
| contact · K=1e+06, t=4.176800000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.176800000 s | 0.804985 · rel 0.03 | missing | missing | 0.8023977 ✓ | — |
| gap · K=1e+06, t=4.176800000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.337400000 s | [12, 245] · inclusive interval | missing | missing | 128.1985 ✓ | — |
| nonblack_frac · K=1e+06, t=4.337400000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.337400000 s | 10 · inclusive interval | missing | missing | 56.3093 ✓ | — |
| lum_span · K=1e+06, t=4.337400000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.337400000 s | 4.3374 · rel 1e-08 | missing | missing | 4.3374 ✓ | — |
| contact · K=1e+06, t=4.337400000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.337400000 s | 0.804985 · rel 0.03 | missing | missing | 0.8041711 ✓ | — |
| gap · K=1e+06, t=4.337400000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.498100000 s | [12, 245] · inclusive interval | missing | missing | 128.1452 ✓ | — |
| nonblack_frac · K=1e+06, t=4.498100000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.498100000 s | 10 · inclusive interval | missing | missing | 56.30799 ✓ | — |
| lum_span · K=1e+06, t=4.498100000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.498100000 s | 4.4981 · rel 1e-08 | missing | missing | 4.4981 ✓ | — |
| contact · K=1e+06, t=4.498100000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.498100000 s | 0.804985 · rel 0.03 | missing | missing | 0.8022705 ✓ | — |
| gap · K=1e+06, t=4.498100000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.658700000 s | [12, 245] · inclusive interval | missing | missing | 128.0831 ✓ | — |
| nonblack_frac · K=1e+06, t=4.658700000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.658700000 s | 10 · inclusive interval | missing | missing | 56.30899 ✓ | — |
| lum_span · K=1e+06, t=4.658700000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.658700000 s | 4.6587 · rel 1e-08 | missing | missing | 4.6587 ✓ | — |
| contact · K=1e+06, t=4.658700000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.658700000 s | 0.804985 · rel 0.03 | missing | missing | 0.8097494 ✓ | — |
| gap · K=1e+06, t=4.658700000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.819400000 s | [12, 245] · inclusive interval | missing | missing | 128.0391 ✓ | — |
| nonblack_frac · K=1e+06, t=4.819400000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.819400000 s | 10 · inclusive interval | missing | missing | 56.3104 ✓ | — |
| lum_span · K=1e+06, t=4.819400000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.819400000 s | 4.8194 · rel 1e-08 | missing | missing | 4.8194 ✓ | — |
| contact · K=1e+06, t=4.819400000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.819400000 s | 0.804985 · rel 0.03 | missing | missing | 0.8092133 ✓ | — |
| gap · K=1e+06, t=4.819400000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| mean_lum · K=1e+06, t=4.980000000 s | [12, 245] · inclusive interval | missing | missing | 128.018 ✓ | — |
| nonblack_frac · K=1e+06, t=4.980000000 s | [0.5, 1] · inclusive interval | missing | missing | 1 ✓ | — |
| channel_std · K=1e+06, t=4.980000000 s | 10 · inclusive interval | missing | missing | 56.31131 ✓ | — |
| lum_span · K=1e+06, t=4.980000000 s | [40, 255] · inclusive interval | missing | missing | 175 ✓ | — |
| sample_time · K=1e+06, t=4.980000000 s | 4.98 · rel 1e-08 | missing | missing | 4.98 ✓ | — |
| contact · K=1e+06, t=4.980000000 s | True · required | missing | missing | True ✓ | — |
| lag · K=1e+06, t=4.980000000 s | 0.804985 · rel 0.03 | missing | missing | 0.8022752 ✓ | — |
| gap · K=1e+06, t=4.980000000 s | [-1, 2] · inclusive interval | missing | missing | 1 ✓ | — |
| Law verdict | | **FAIL** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.l25-viz-trace.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/D1-viz.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/D1-viz.md) · [gazebo video](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/artifacts/D1-side-by-side.mp4) · [gazebo frame](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/artifacts/D1-10000-08.png) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/D1-viz.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/D1-viz.md) · [mujoco video](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/artifacts/D1-viz.mp4) · [mujoco frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/artifacts/D1-frames/D1-1e+04-00.png)

## #209 · Visual and metric acceptance

Scene inventory, pose, dimensions, projection and frame statistics.

**Agreement** agrees — common measured behavior

Ogre2 scene ambient substitutes for the Isaac dome. Colour and luminance depend on the renderer.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| inventory | True · required | True ✓ | True ✓ | True ✓ | — |
| pose_base | [0, 0.002] · inclusive interval | 0 ✓ | 0 ✓ | 0 ✓ | 0 |
| dims_base | [0, 0.01] · inclusive interval | 1.192093e-08 ✓ | 0 ✓ | 0 ✓ | 1.192093e-08 |
| ndc_base | True · required | True ✓ | True ✓ | True ✓ | — |
| mean_lum | [12, 245] · inclusive interval | 147.2198 ✓ | 161.9856 ✓ | 88.74539 ✓ | 73.24017 |
| nonblack_frac | [0.5, 1] · inclusive interval | 1 ✓ | 1 ✓ | 0.5986198 ✓ | 0.4013802 |
| channel_std | 10 · inclusive interval | 32.83087 ✓ | 26.73142 ✓ | 84.10057 ✓ | 57.36915 |
| lum_span | [40, 255] · inclusive interval | 177.6798 ✓ | 137 ✓ | 221.8068 ✓ | 84.8068 |
| pose_mast | [0, 0.002] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| dims_mast | [0, 0.01] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| ndc_mast | True · required | missing | True ✓ | True ✓ | — |
| pose_fork_left | [0, 0.002] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| dims_fork_left | [0, 0.01] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| ndc_fork_left | True · required | missing | True ✓ | True ✓ | — |
| pose_fork_right | [0, 0.002] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| dims_fork_right | [0, 0.01] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| ndc_fork_right | True · required | missing | True ✓ | True ✓ | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/209-visual-metric.json) · [isaac frame](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/visual_metric_frame.png) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/209.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/209.md) · [gazebo frame](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/artifacts/209-frame.png) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/209.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/209.md) · [mujoco frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/artifacts/209-frame.png)

## #94 · Model A primitive stability

Rigid chassis tracking, bounded clutter, settling and pallet engagement.

**Agreement** agrees — common measured behavior

The primitive fixed-link assembly models the unavailable Isaac USD. The pallet mass is assumed to be 15 kg.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| track_pos_max_m | Isaac 0.0001 · strict upper bound<br>Gazebo 1e-06 · strict upper bound<br>MuJoCo 1e-06 · strict upper bound | 2.639164e-07 ✓ | 5.489476e-12 ✓ | 1.171777e-07 ✓ | 2.639109e-07 |
| track_ang_max_deg | Isaac 0.01 · strict upper bound<br>Gazebo 0.0001 · strict upper bound<br>MuJoCo 0.0001 · strict upper bound | 3.415095e-06 ✓ | 3.560581e-09 ✓ | 4.517917e-07 ✓ | 3.411534e-06 |
| z_drift_m | 1e-06 · strict upper bound | 0 ✓ | 0 ✓ | 2.522863e-09 ✓ | 2.522863e-09 |
| roll_max_deg | 1e-06 · strict upper bound | 0 ✓ | 0 ✓ | 2.984683e-08 ✓ | 2.984683e-08 |
| pitch_max_deg | 1e-06 · strict upper bound | 0 ✓ | 0 ✓ | 7.798688e-08 ✓ | 7.798688e-08 |
| pallet | 0.05 · strict upper bound | 2.958593e-05 ✓ | 0.0003007161 ✓ | 1.002783e-11 ✓ | 0.0003007161 |
| light_a | 0.05 · strict upper bound | 0 ✓ | 4.169046e-05 ✓ | 1.63471e-10 ✓ | 4.169046e-05 |
| light_b | 0.05 · strict upper bound | 0 ✓ | 0.0016357 ✓ | 1.634315e-10 ✓ | 0.0016357 |
| medium_a | 0.05 · strict upper bound | 0 ✓ | 5.759221e-06 ✓ | 1.287972e-10 ✓ | 5.759221e-06 |
| heavy_backstop | 0.05 · strict upper bound | 0 ✓ | 0.004517256 ✓ | 9.609626e-11 ✓ | 0.004517256 |
| baffle_wall | 0.05 · strict upper bound | 0 ✓ | 1.22902e-07 ✓ | 1.444568e-11 ✓ | 1.22902e-07 |
| drop_a | 0.05 · strict upper bound | 0 ✓ | 8.55568e-06 ✓ | 1.347243e-10 ✓ | 8.55568e-06 |
| drop_b | 0.05 · strict upper bound | 0 ✓ | 1.111537e-06 ✓ | 1.347582e-10 ✓ | 1.111537e-06 |
| drop_c | 0.05 · strict upper bound | 0 ✓ | 1.111857e-06 ✓ | 1.516655e-10 ✓ | 1.111857e-06 |
| max_abs_coord | [0, 1000] · inclusive interval | 6.962605 ✓ | 6.751676 ✓ | 6.890888 ✓ | 0.2109281 |
| pallet_displacement | 0.5 · strict lower bound | 4.805449 ✓ | 4.691094 ✓ | 4.762207 ✓ | 0.1143547 |
| stable | True · required | True ✓ | True ✓ | True ✓ | — |
| Law verdict | | **PASS** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/94-modela-stability.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/94.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/94.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/94.json) · [mujoco line charts](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/doc/experiments/charts/94.md)

## C-221-artic · Articulated seam at 60 Hz

Stable follow ratio near 1, with rigid internal links.

**Agreement** differs — Isaac 6.2.0 reports a backend kinematic-target error before measuring the seam. Gazebo's impulse lane follows at 1.0 in an informational lane without a law verdict. MuJoCo's articulated weld follows with finite seam give and rigid internal links.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| backend execution | measured articulated seam · complete run | Exception: Failed to set rigid body kinematic targets in backend ✗ | missing | missing | — |
| follow ratio at 1 kg | 1 · rel 0.001 | missing | 1 ✓ | 1 ✓ | 9.545871e-10 |
| static seam give at 1 kg (m) | None · observational | missing | 0 N/A | 0.0006510874 N/A | 0.0006510874 |
| follow ratio at 10 kg | 1 · rel 0.001 | missing | 1 ✓ | 1 ✓ | 2.341605e-11 |
| static seam give at 10 kg (m) | None · observational | missing | 0 N/A | 0.0006490466 N/A | 0.0006490466 |
| follow ratio at 100 kg | 1 · rel 0.001 | missing | 1 ✓ | 1 ✓ | 3.660861e-11 |
| static seam give at 100 kg (m) | None · observational | missing | 0 N/A | 0.0006489093 N/A | 0.0006489093 |
| follow ratio at 1000 kg | 1 · rel 0.001 | missing | 1 ✓ | 1 ✓ | 3.191891e-13 |
| static seam give at 1000 kg (m) | None · observational | missing | 0 N/A | 0.0006496287 N/A | 0.0006496287 |
| acceptance | None · Informational Isaac-matched lane | missing | — N/A | missing | — |
| stable_and_follows | — | missing | missing | — ✓ | — |
| rigid_internal_link | — | missing | missing | — ✓ | — |
| Law verdict | | **ERROR** | **N/A (informational)** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/C-221-artic.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/C-221-artic.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/C-221-artic.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/C-221-artic.json)

## A-212-load · Load precision (#184)

Droop = (10.1 kg)g/k and mean contact force = (10 kg)g, both within 2%.

**Agreement** agrees — measured droop meets the 2% law in all three engines. Isaac records nominal payload weight only, while the ports measure contact force.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| droop_100000 | 0.99081 · rel 0.02 | 0.9923756 ✓ | 0.99081 ✓ | 0.99081 ✓ | 0.001565612 |
| droop_5000 | 19.8162 · rel 0.02 | 19.72141 ✓ | 19.8162 ✓ | 19.8162 ✓ | 0.0947933 |
| contact_force_100000 | 98.1 · rel 0.02 | missing | 98.1 ✓ | 98.1 ✓ | 2.842171e-14 |
| contact_force_5000 | 98.1 · rel 0.02 | missing | 98.1 ✓ | 98.1 ✓ | 1.421085e-14 |
| Law verdict | | **PASS (droop only)** | **PASS** | **PASS** | |

[isaac JSON](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/test/.reval-6.2.0/184-precision-load.json) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/A-212-load.json) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/A-212-load.json)

## planar-drive · Planar chassis twist

Integrate the world-frame straight and body-frame arc twists for four seconds at 60 Hz. Position error ≤ 1 cm, heading error ≤ 1 µrad.

**Agreement** no Isaac record — Isaac supplies a straight-command implementation, but the pinned evidence supplies no time-stamped poses or timed endpoint. Gazebo integrates the exact planar increment and the MuJoCo arc uses discrete increments (hypothesis for the observed endpoint gap).

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| world_translation_position_error_m | [0, 0.01] · inclusive interval | missing | 3.333334e-10 ✓ | 0 ✓ | 3.333334e-10 |
| world_translation_heading_error_rad | [0, 1e-06] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| world_translation_linear_error_mps | [0, 1e-06] · inclusive interval | missing | 2.05e-08 ✓ | 0 ✓ | 2.05e-08 |
| world_translation_angular_error_radps | [0, 1e-06] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| body_arc_position_error_m | [0, 0.01] · inclusive interval | missing | 3.333327e-10 ✓ | 0.007012265 ✓ | 0.007012265 |
| body_arc_heading_error_rad | [0, 1e-06] · inclusive interval | missing | 3.416667e-10 ✓ | 0 ✓ | 3.416667e-10 |
| body_arc_linear_error_mps | [0, 1e-06] · inclusive interval | missing | 2.049996e-08 ✓ | 0 ✓ | 2.049996e-08 |
| body_arc_angular_error_radps | [0, 1e-06] · inclusive interval | missing | 2.05e-08 ✓ | 5.551115e-17 ✓ | 2.05e-08 |
| Law verdict | | **N/A** | **PASS** | **PASS** | |

[isaac command source](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/script/cmd_vel_planar_standalone_l2.py) · [gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/planar-drive.json) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/c973e30df5f4d86d95128ba224101f2715abbef2/test/results/planar-drive.json)

## planar-cmd-vel · Planar chassis ROS command path

Track the straight and arc ROS commands at 60 Hz for four seconds and apply each engine’s recorded bounds for position, heading, and its additional observables.

**Agreement** no Isaac record — Isaac has no timed ROS tracking trace in the pinned evidence. Gazebo and MuJoCo pass their own ROS bounds. Gazebo measures vertical drift and MuJoCo measures linear and angular velocity errors.

| Measurement | Law prediction · tolerance | Isaac | Gazebo | MuJoCo | Max − min |
|---|---|---|---|---|---|
| straight position | Gazebo 0.025 · strict upper bound<br>MuJoCo [0, 0.01] · inclusive interval | missing | 8e-08 ✓ | 0 ✓ | 8e-08 |
| straight heading | Gazebo 0.02 · strict upper bound<br>MuJoCo [0, 1e-06] · inclusive interval | missing | 0 ✓ | 0 ✓ | 0 |
| straight height | 1e-06 · strict upper bound | missing | 0 ✓ | missing | — |
| arc position | Gazebo 0.025 · strict upper bound<br>MuJoCo [0, 0.01] · inclusive interval | missing | 0.007012332 ✓ | 0.007012265 ✓ | 6.691719e-08 |
| arc heading | Gazebo 0.02 · strict upper bound<br>MuJoCo [0, 1e-06] · inclusive interval | missing | 8e-08 ✓ | 0 ✓ | 8e-08 |
| arc height | 1e-06 · strict upper bound | missing | 0 ✓ | missing | — |
| world_translation_linear_error_mps | [0, 1e-06] · inclusive interval | missing | missing | 0 ✓ | — |
| world_translation_angular_error_radps | [0, 1e-06] · inclusive interval | missing | missing | 0 ✓ | — |
| body_arc_linear_error_mps | [0, 1e-06] · inclusive interval | missing | missing | 0 ✓ | — |
| body_arc_angular_error_radps | [0, 1e-06] · inclusive interval | missing | missing | 5.551115e-17 ✓ | — |
| Law verdict | | **N/A** | **PASS** | **PASS** | |

[gazebo JSON](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/test/results/planar-cmd-vel.json) · [gazebo line charts](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/d59dbad15f43ff590ca9001c26f795abf0a46cf9/doc/experiments/charts/planar-cmd-vel.md) · [mujoco JSON](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/e2b94c33fda12235b714c6afb580c46ba312e43f/test/results/planar-cmd-vel.json) · [MuJoCo line chart](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/e2b94c33fda12235b714c6afb580c46ba312e43f/doc/experiments/charts/planar-cmd-vel.svg)
