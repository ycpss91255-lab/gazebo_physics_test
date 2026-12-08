# Round-one physics comparison

Isaac Sim 6.2.0 and Gazebo Harmonic were graded with the same laws.
Isaac recording revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Recording host AMD Ryzen 9 5950X, x86-64 Linux.

## P0 · Velocity semantics

Travel = plate travel − v²/(2μg), within 10%. Teleport travel < 5%.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `b78b2d7d5f9d07f3712f52db0dd24bc7c4c580a7`, recorded 2026-12-08T00:35:01.415581+00:00.

[Gazebo result](../test/results/P0.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| payload_travel_mu_0.2_v_0.5 | 0.9362895 · rel 0.1 | — | 0.9365394 (Δ +0.02669%) ✓ |
| payload_travel_mu_0.2_v_1.8 | 2.774312 · rel 0.1 | — | 2.775212 (Δ +0.03244%) ✓ |
| payload_travel_mu_0.5_v_0.5 | 0.9745158 · rel 0.1 | — | 0.9747657 (Δ +0.02564%) ✓ |
| payload_travel_mu_0.5_v_1.8 | 3.269725 · rel 0.1 | — | 3.270625 (Δ +0.02752%) ✓ |
| teleport_mu_0.2_v_0.5 | 0.05 · strict upper bound | — | 0 (Δ -0.05) ✓ |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | — | 0.008357338 (Δ -0.04164) ✓ |
| teleport_mu_0.5_v_0.5 | 0.05 · strict upper bound | — | 0 (Δ -0.05) ✓ |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | — | 0.01030475 (Δ -0.0397) ✓ |
| **Law pass** | | **N/A (no recording)** | **PASS** |

Isaac has no standalone P0 recording. Gazebo uses the same free-link pose and velocity overwrite as B-215, B-218, and B-220.

## A-212 · Single-joint sag

Sag = mg/k within 2%, log slope −1 ±0.02, drift ≤0.001 mm, damping spread ≤1%.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, recorded 2026-12-08T00:19:36.416980+00:00.

[Gazebo result](../test/results/A-212.json) · [Isaac recording](../test/isaac_ref/A-212-sag.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| droop_5000 | 19.62 · rel 0.02 | — | 19.62 (Δ +5.507e-12%) ✓ |
| drift_5000 | [0, 0.001] · inclusive interval | — | 0 ✓ |
| droop_10000 | 9.81 · rel 0.02 | — | 9.81 (Δ +8.327e-12%) ✓ |
| drift_10000 | [0, 0.001] · inclusive interval | — | 0 ✓ |
| droop_100000 | 0.981 · rel 0.02 | — | 0.981 (Δ +2.929e-11%) ✓ |
| drift_100000 | [0, 0.001] · inclusive interval | — | 0 ✓ |
| droop_500000 | 0.1962 · rel 0.02 | — | 0.1962 (Δ +1.594e-10%) ✓ |
| drift_500000 | [0, 0.001] · inclusive interval | — | 0 ✓ |
| droop_1000000 | 0.0981 · rel 0.02 | — | 0.0981 (Δ +2.726e-10%) ✓ |
| drift_1000000 | [0, 0.001] · inclusive interval | — | 0 ✓ |
| slope | [-1.02, -0.98] · inclusive interval | -1.155924 ✗ | -1 ✓ |
| damping_independence | 0.000981 · upper bound and verdict | 0.07161498 (Δ +0.07063) ✗ | 9.436896e-13 (Δ -0.000981) ✓ |
| droop_5000.0 | 19.62 · rel 0.02 | 19.43232 (Δ -0.9566%) ✓ | — |
| drift_5000.0 | [0, 0.001] · inclusive interval | 0 ✓ | — |
| droop_10000.0 | 9.81 · rel 0.02 | 9.630191 (Δ -1.833%) ✓ | — |
| drift_10000.0 | [0, 0.001] · inclusive interval | 0 ✓ | — |
| droop_100000.0 | 0.981 · rel 0.02 | 0.8564472 (Δ -12.7%) ✗ | — |
| drift_100000.0 | [0, 0.001] · inclusive interval | 0 ✓ | — |
| droop_500000.0 | 0.1962 · rel 0.02 | 0.1175284 (Δ -40.1%) ✗ | — |
| drift_500000.0 | [0, 0.001] · inclusive interval | 0 ✓ | — |
| droop_1000000.0 | 0.0981 · rel 0.02 | 0.03786683 (Δ -61.4%) ✗ | — |
| drift_1000000.0 | [0, 0.001] · inclusive interval | 0 ✓ | — |
| **Law pass** | | **FAIL** | **PASS** |

Isaac artifact (implicit drive, dt = 1/60). See [sag and damping evidence](experiments/REPRODUCE.md#a-212).

## A-227 · Serial-joint sag

Sag = supported weight / k within 5%. Held joints move >1 mm and return within 0.05 mm.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `d5b02f9c6982cee24bb1051594ccf580362e3e74`, recorded 2026-12-08T00:17:48.481925+00:00.

[Gazebo result](../test/results/A-227.json) · [Isaac recording](../test/isaac_ref/A-227-multijoint.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| accumulation_ratio | 1 · rel 0.05 | 1.022879 (Δ +2.288%) ✓ | 1 (Δ +1.998e-13%) ✓ |
| moved_joint_shortfall | 29.43 · rel 0.05 | 30.37122 (Δ +3.198%) ✓ | 29.43 (Δ -6.573e-12%) ✓ |
| sag_joint_0 | 29.43 · rel 0.05 | 30.35053 (Δ +3.128%) ✓ | 29.43 (Δ +2.22e-13%) ✓ |
| drift_joint_0 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ |
| sag_joint_1 | 19.62 · rel 0.05 | 20.04693 (Δ +2.176%) ✓ | 19.62 (Δ +2.442e-13%) ✓ |
| drift_joint_1 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ |
| sag_joint_2 | 9.81 · rel 0.05 | 9.809218 (Δ -0.007968%) ✓ | 9.81 (Δ +4.441e-14%) ✓ |
| drift_joint_2 | [0, 0.001] · inclusive interval | 0 ✓ | 0 ✓ |
| transient_joint_1 | 1 · strict lower bound | 45.23207 (Δ +44.23) ✓ | 44.34551 (Δ +43.35) ✓ |
| residual_joint_1 | 0.05 · strict upper bound | 0.002250075 (Δ -0.04775) ✓ | 4.510281e-14 (Δ -0.05) ✓ |
| transient_joint_2 | 1 · strict lower bound | 29.09824 (Δ +28.1) ✓ | 29.33269 (Δ +28.33) ✓ |
| residual_joint_2 | 0.05 · strict upper bound | 0.001909211 (Δ -0.04809) ✓ | 5.030698e-14 (Δ -0.05) ✓ |
| **Law pass** | | **PASS** | **PASS** |

## A-216 · Trajectory tracking

Sine RMS matches the linear ODE within 10%, with decade slope −0.5 ±0.1.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, recorded 2026-12-08T00:19:14.331584+00:00.

[Gazebo result](../test/results/A-216.json) · [Isaac recording](../test/isaac_ref/A-216-tracking.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| steady_state_500 | 1e-06 · strict upper bound | — | 3.275158e-15 (Δ -1e-06) ✓ |
| steady_state_5000 | 1e-06 · strict upper bound | — | 1.110223e-15 (Δ -1e-06) ✓ |
| steady_state_50000 | 1e-06 · strict upper bound | — | 3.885781e-16 (Δ -1e-06) ✓ |
| rms_decreases | True · strictly decreasing | [22.92845, 3.571548, 0.07503053] ✓ | [31.00767, 9.797464, 3.028036] ✓ |
| repeat_rms_spread_mrad | 1e-12 · strict upper bound | 0 (Δ -1e-12) ✓ | 0 (Δ -1e-12) ✓ |
| repeat_ss_spread_mrad | 1e-12 · strict upper bound | 0 (Δ -1e-12) ✓ | 0 (Δ -1e-12) ✓ |
| ode_rms_500 | 31.06375 · rel 0.1 | — | 31.00767 (Δ -0.1805%) ✓ |
| ode_rms_5000 | 9.853084 · rel 0.1 | — | 9.797464 (Δ -0.5645%) ✓ |
| ode_rms_50000 | 3.08359 · rel 0.1 | — | 3.028036 (Δ -1.802%) ✓ |
| slope_0 | [-0.6, -0.4] · inclusive interval | — | -0.5003554 ✓ |
| slope_1 | [-0.6, -0.4] · inclusive interval | — | -0.5099527 ✓ |
| steady_state_28647.88975654116 | 1e-06 · strict upper bound | 5.364418e-07 (Δ -4.636e-07) ✓ | — |
| steady_state_286478.89756541164 | 1e-06 · strict upper bound | 2.086163e-07 (Δ -7.914e-07) ✓ | — |
| steady_state_2864788.9756541164 | 1e-06 · strict upper bound | 1.192093e-07 (Δ -8.808e-07) ✓ | — |
| ode_and_scaling | None · Isaac uses overdamping and dt = 1/60 s | N/A (Isaac uses overdamping and dt = 1/60 s) | — |
| **Law pass** | | **PASS** | **PASS** |

Isaac's damping ratio is 7.57 at dt = 1/60 s. Its slope describes the discretization regime.

## A-219 · Drive limits

Drive force = min(mg, Fmax) within 1%. Position settles and peaks within 2 mm of the upper limit.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, recorded 2026-12-08T00:19:45.446088+00:00.

[Gazebo result](../test/results/A-219.json) · [Isaac recording](../test/isaac_ref/A-219-limits.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| held_0 | True · must hold | True ✓ | True ✓ |
| hold_droop_0 | 0.981 · rel 0.02 | 0.8564889 (Δ -12.69%) ✗ | 0.981 (Δ +2.929e-11%) ✓ |
| drive_force_0 | 98.1 · rel 0.01 (Isaac None) | N/A (Isaac measured the joint reaction) | 98.1 (Δ +0%) ✓ |
| held_1 | True · must hold | True ✓ | True ✓ |
| hold_droop_1 | 0.981 · rel 0.02 | 0.8564889 (Δ -12.69%) ✗ | 0.981 (Δ +2.929e-11%) ✓ |
| drive_force_1 | 98.1 · rel 0.01 (Isaac None) | N/A (Isaac measured the joint reaction) | 98.1 (Δ +0%) ✓ |
| lower_limit | [-2.005, -1.995] · inclusive interval | -1.999998 ✓ | -2 ✓ |
| drive_force_2 | 49.05 · rel 0.01 (Isaac None) | N/A (Isaac measured the joint reaction) | 49.05 (Δ +0%) ✓ |
| settled_limit | [0.498, 0.502] · inclusive interval | 0.5013219 ✓ | 0.5 ✓ |
| peak_limit | [0, 2] · inclusive interval | 1.328588 ✓ | 6.194689e-08 ✓ |
| low_velocity_limit | [0, 0.315] · inclusive interval | 0.3267208 ✗ | 0.3 ✓ |
| high_velocity_limit | 3.15 · strict lower bound | 69.06216 (Δ +65.91) ✓ | 76.28431 (Δ +73.13) ✓ |
| iteration_independence | None · DART Dantzig is a direct solver (Isaac [0, 0.5]) | 0.09807944 ✓ | N/A (DART Dantzig is a direct solver) |
| **Law pass** | | **FAIL** | **PASS** |

Isaac artifact (implicit drive, dt = 1/60) for hold droop. Isaac's reported force includes the limit reaction. See [drive-limit evidence](experiments/REPRODUCE.md#a-219).

## A-189 · Gain units

SI read-back equals config within 10⁻⁶ relative. Load / deflection equals stiffness within 1%.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, recorded 2026-12-08T00:19:40.723334+00:00.

[Gazebo result](../test/results/A-189.json) · [Isaac recording](../test/isaac_ref/A-189-gain.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| revolute 800 · gain K | 800 · rel 1e-06 | 800 (Δ +5.06e-07%) ✓ | 800 (Δ +0%) ✓ |
| revolute 800 · gain D | 40 · rel 1e-06 | 40 (Δ -2.909e-06%) ✓ | 40 (Δ +0%) ✓ |
| revolute 180 · gain K | 180 · rel 1e-06 | 180 (Δ +2.783e-06%) ✓ | 180 (Δ +0%) ✓ |
| revolute 180 · gain D | 90 · rel 1e-06 | 90 (Δ +2.783e-06%) ✓ | 90 (Δ +0%) ✓ |
| prismatic 800 · gain K | 800 · rel 1e-06 | 800 (Δ +0%) ✓ | 800 (Δ +0%) ✓ |
| prismatic 800 · gain D | 40 · rel 1e-06 | — | 40 (Δ +0%) ✓ |
| prismatic 180 · gain K | 180 · rel 1e-06 | — | 180 (Δ +0%) ✓ |
| prismatic 180 · gain D | 90 · rel 1e-06 | — | 90 (Δ +0%) ✓ |
| effective_gain_0 | 800 · rel 0.01 | — | 800 (Δ +3.997e-13%) ✓ |
| effective_gain_1 | 180 · rel 0.01 | — | 180 (Δ +2.012e-07%) ✓ |
| effective_gain_2 | 800 · rel 0.01 | — | 800 (Δ +6.661e-14%) ✓ |
| effective_gain_3 | 180 · rel 0.01 | — | 180 (Δ +1.351e-07%) ✓ |
| revolute 800 · gain K · import | 800 · rel 0.0001 | 800 (Δ +5.06e-07%) ✓ | — |
| revolute 800 · gain D · import | 40 · rel 0.0001 | 40 (Δ -2.909e-06%) ✓ | — |
| revolute 180 · gain K · import | 180 · rel 0.0001 | 180 (Δ +2.783e-06%) ✓ | — |
| revolute 180 · gain D · import | 90 · rel 0.0001 | 90 (Δ +2.783e-06%) ✓ | — |
| effective_gain | None · Isaac benchmark was stage-only | N/A (Isaac benchmark was stage-only) | — |
| **Law pass** | | **PASS** | **PASS** |

| Gain | Configured stiffness | Isaac stored, converted to SI | Gazebo measured effective stiffness |
|---|---|---|---|
| revolute | 800 N·m/rad | 800 (+5.06e-07%) | 800 (+4e-13%) |
| revolute | 180 N·m/rad | 180 (+2.78e-06%) | 180 (+2.01e-07%) |
| prismatic | 800 N/m | 800 (+0%) | 800 (+6.66e-14%) |
| prismatic | 180 N/m | — | 180 (+1.35e-07%) |

Isaac stores angular gains per degree. The table shows SI values after one conversion. The Isaac benchmark was stage-only.

## B-215 · L2 pose tracking

Position <10⁻⁶ m, angle <10⁻⁴°, with contact on all shapes.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `b78b2d7d5f9d07f3712f52db0dd24bc7c4c580a7`, recorded 2026-12-08T00:35:08.366300+00:00.

[Gazebo result](../test/results/B-215.json) · [Isaac recording](../test/isaac_ref/B-215-hold.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| velocity_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.408809e-10, 5.169769e-09, 5999] ✓ |
| velocity_leaf_link_finite | True · finite | — | True ✓ |
| velocity_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.40881e-10, 5.169767e-09, 5999] ✓ |
| velocity_internal_link_finite | True · finite | — | True ✓ |
| velocity_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.408804e-10, 7.499909e-09, 5999] ✓ |
| velocity_base_link_finite | True · finite | — | True ✓ |
| velocity_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.342608e-10, 9.326744e-09, 6000] ✓ |
| velocity_odd_shape_finite | True · finite | — | True ✓ |
| teleport_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.831027e-15, 9.174122e-14, 195] ✓ |
| teleport_leaf_link_finite | True · finite | — | True ✓ |
| teleport_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.986027e-15, 9.174122e-14, 277] ✓ |
| teleport_internal_link_finite | True · finite | — | True ✓ |
| teleport_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [2.701289e-15, 9.174122e-14, 559] ✓ |
| teleport_base_link_finite | True · finite | — | True ✓ |
| teleport_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [5.402578e-15, 9.174122e-14, 299] ✓ |
| teleport_odd_shape_finite | True · finite | — | True ✓ |
| teleport_leaf_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [6.101031e-08, 4.517745e-06, 16] ✓ | — |
| teleport_leaf_finite | True · finite | True ✓ | — |
| teleport_internal_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [1.276894e-07, 4.517745e-06, 18] ✓ | — |
| teleport_internal_finite | True · finite | True ✓ | — |
| teleport_base_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [2.403942e-07, 4.517745e-06, 40] ✓ | — |
| teleport_base_finite | True · finite | True ✓ | — |
| teleport_odd_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [4.610062e-07, 4.517745e-06, 25] ✓ | — |
| teleport_odd_finite | True · finite | True ✓ | — |
| **Law pass** | | **PASS** | **PASS** |

## B-218 · L2 carry speed

Critical speed = √(2μgL), L = 1.1 m. Carried lag = v²/(2μg), both within 10%.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `b78b2d7d5f9d07f3712f52db0dd24bc7c4c580a7`, recorded 2026-12-08T00:35:46.430522+00:00.

[Gazebo result](../test/results/B-218.json) · [Isaac recording](../test/isaac_ref/B-218-carry.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| critical_speed_mu_0.2 | 2.077595 · bracket within 10% | [1.8, 2.4] ✓ | [1.973715, 2.077595] ✓ |
| critical_speed_mu_0.5 | 3.284966 · bracket within 10% | [3, 3.6] ✓ | [3, 3.120717] ✓ |
| critical_speed_mu_1.0 | 4.645643 · bracket within 10% | [3.6, 4.5] ✓ | [4.181079, 4.413361] ✓ |
| slip_mu_0.2_v_0.6 | 0.09174312 · rel 0.1 | 0.08731968 (Δ -4.822%) ✓ | 0.09144327 (Δ -0.3268%) ✓ |
| slip_mu_0.2_v_1.2 | 0.3669725 · rel 0.1 | 0.3609512 (Δ -1.641%) ✓ | 0.3663727 (Δ -0.1634%) ✓ |
| slip_mu_0.2_v_1.7659555 | 0.79475 · rel 0.1 | — | 0.793867 (Δ -0.1111%) ✓ |
| slip_mu_0.2_v_1.8 | 0.8256881 · rel 0.1 | 0.8239892 (Δ -0.2058%) ✓ | 0.8247882 (Δ -0.109%) ✓ |
| slip_mu_0.2_v_1.8698353 | 0.891 · rel 0.1 | — | 0.890065 (Δ -0.1049%) ✓ |
| slip_mu_0.2_v_1.973715 | 0.99275 · rel 0.1 | — | 0.9877776 (Δ -0.5009%) ✓ |
| slip_mu_0.5_v_1.2 | 0.146789 · rel 0.1 | 0.1376059 (Δ -6.256%) ✓ | 0.1461895 (Δ -0.4084%) ✓ |
| slip_mu_0.5_v_1.8 | 0.3302752 · rel 0.1 | 0.3176215 (Δ -3.831%) ✓ | 0.3293753 (Δ -0.2725%) ✓ |
| slip_mu_0.5_v_2.4 | 0.587156 · rel 0.1 | 0.5723536 (Δ -2.521%) ✓ | 0.5859563 (Δ -0.2043%) ✓ |
| slip_mu_0.5_v_2.7922209 | 0.79475 · rel 0.1 | — | 0.7933541 (Δ -0.1756%) ✓ |
| slip_mu_0.5_v_2.9564692 | 0.891 · rel 0.1 | — | 0.8895219 (Δ -0.1659%) ✓ |
| slip_mu_0.5_v_3 | 0.9174312 · rel 0.1 | 0.9024356 (Δ -1.635%) ✓ | 0.9159314 (Δ -0.1635%) ✓ |
| slip_mu_1.0_v_1.2 | 0.0733945 · rel 0.1 | 0.06220122 (Δ -15.25%) ✗ | 0.07279557 (Δ -0.816%) ✓ |
| slip_mu_1.0_v_1.8 | 0.1651376 · rel 0.1 | 0.1469152 (Δ -11.03%) ✗ | 0.1642389 (Δ -0.5443%) ✓ |
| slip_mu_1.0_v_2.4 | 0.293578 · rel 0.1 | 0.2651536 (Δ -9.682%) ✓ | 0.2923791 (Δ -0.4084%) ✓ |
| slip_mu_1.0_v_3 | 0.4587156 · rel 0.1 | 0.4119184 (Δ -10.2%) ✗ | 0.4572164 (Δ -0.3268%) ✓ |
| slip_mu_1.0_v_3.6 | 0.6605505 · rel 0.1 | 0.5793559 (Δ -12.29%) ✗ | 0.6587507 (Δ -0.2725%) ✓ |
| slip_mu_1.0_v_3.9487967 | 0.79475 · rel 0.1 | — | 0.7927769 (Δ -0.2483%) ✓ |
| slip_mu_1.0_v_4.1810788 | 0.891 · rel 0.1 | — | 0.8889104 (Δ -0.2345%) ✓ |
| friction_monotonic | True · strictly increasing | True ✓ | True ✓ |
| teleport_mu_0.2_v_0.6 | 0.05 · strict upper bound | — | 0.02844409 (Δ -0.02156) ✓ |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | — | 0.003293489 (Δ -0.04671) ✓ |
| teleport_mu_0.5_v_0.6 | 0.05 · strict upper bound | — | 0.08294866 (Δ +0.03295) ✗ |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | — | 0.004164559 (Δ -0.04584) ✓ |
| teleport_mu_1.0_v_0.6 | 0.05 · strict upper bound | — | 0.08294866 (Δ +0.03295) ✗ |
| teleport_mu_1.0_v_1.8 | 0.05 · strict upper bound | — | 0.003852587 (Δ -0.04615) ✓ |
| teleport_control | None · Isaac result contains no teleport lane | N/A (Isaac result contains no teleport lane) | — |
| **Law pass** | | **FAIL** | **FAIL** |

| μ | Predicted critical speed (m/s) | Isaac bracket (m/s) | Gazebo bracket (m/s) |
|---|---|---|---|
| 0.2 | 2.07759 | [1.8, 2.4] (-13.4%, +15.5%) | [1.973715, 2.077595] (-5.0%, -0.0%) |
| 0.5 | 3.28497 | [3, 3.6] (-8.7%, +9.6%) | [3, 3.120717] (-8.7%, -5.0%) |
| 1.0 | 4.64564 | [3.6, 4.5] (-22.5%, -3.1%) | [4.181079, 4.413361] (-10.0%, -5.0%) |

Isaac's high-friction lag is short (friction-patch artifact). Its recording has no teleport lane.

### B-218 teleport phase trace

The static control sends a pose command at every step. Gazebo applies it as a free-group pose update. The plate reports zero speed in each control, and the payload stays at its starting x while the nominal footprint is fully supported. [Gazebo Sim 8.11.0 source](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2450)

The 0.6 m/s, μ = 0.5 run records the following checkpoints.

| Event | Sim time (s) | Plate travel (m) | Payload travel (m) | Payload z (m) |
|---|---:|---:|---:|---:|
| Nominal footprint reaches trailing edge | 2.501 | 0.9006 | +0.000000 | 0.80000 |
| Payload drops below support height | 2.800 | 1.0800 | -0.011759 | 0.78973 |
| Payload approaches the ground | 3.178 | 1.3068 | -0.146230 | 0.10431 |
| Last constant-speed sample | 6.000 | 3.0000 | -0.248846 | 0.10000 |

Backward motion develops as support is lost and continues through the fall and landing. This timing is consistent with edge contact and subsequent ground motion. The full-window measure includes both phases and still exceeds 5% at μ = 0.5 and 1.0. The supported-phase diagnostic shows zero measured tangential carry. The formal check still uses the complete sweep.

See [the pull request](https://github.com/ycpss91255-lab/gazebo_physics_test/pulls?q=head%3Afeat%2Fphysics-r1) for the camera recording.

## B-220 · L2 push

Geometric push 1.2 ±0.02 m, peak speed 0.36–0.48 m/s, final height 0.15 ±0.005 m.

Gazebo 8.11.0 / gz-physics 7.6.0 / dartsim, revision `b78b2d7d5f9d07f3712f52db0dd24bc7c4c580a7`, recorded 2026-12-08T00:35:13.198244+00:00.

[Gazebo result](../test/results/B-220.json) · [Isaac recording](../test/isaac_ref/B-220-push.json)

| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |
|---|---|---|---|
| velocity_plate_error | 1e-06 · strict upper bound | — | 4.049185e-10 (Δ -9.996e-07) ✓ |
| velocity_contact_frames | 0 · strict lower bound | — | 3001 (Δ +3001) ✓ |
| velocity_cube_height | [0.145, 0.155] · inclusive interval | — | 0.15 ✓ |
| velocity_displacement | [1.18, 1.22] · inclusive interval | — | 1.21611 ✓ |
| velocity_peak_speed | [0.36, 0.48] · inclusive interval | — | 0.4 ✓ |
| teleport_plate_error | 1e-06 · strict upper bound | 6.000596e-08 (Δ -9.4e-07) ✓ | 0 (Δ -1e-06) ✓ |
| teleport_contact_frames | 0 · strict lower bound | 182 (Δ +182) ✓ | 1001 (Δ +1001) ✓ |
| teleport_cube_height | [0.145, 0.155] · inclusive interval | 0.1500006 ✓ | 0.15 ✓ |
| plate_lock_error | 1e-06 · strict upper bound | — | 3.825495e-12 (Δ -1e-06) ✓ |
| plate_angle_error | 0.0001 · strict upper bound | — | 3.4349e-08 (Δ -9.997e-05) ✓ |
| teleport_displacement | [1.18, 1.22] · inclusive interval | 1.193331 ✓ | — |
| teleport_peak_speed | [0.36, 0.48] · inclusive interval | 0.4000802 ✓ | — |
| **Law pass** | | **PASS** | **PASS** |

### B-220 recipe investigation

All trials used the same plate, cube, friction, sweep and settle phases. The flag trial used SDF 1.11. Errors use the actual post-physics plate pose.

| Trial | Step (ms) | Plate error (m) | Cube travel (m) | Cube peak (m/s) | Outcome |
|---|---:|---:|---:|---:|---|
| Original 1 kg joint servo | 1 | 2.02451e-4 | 1.216110 | 0.602446 | Plate error and cube peak fail |
| (a) 1 kg free link with `<kinematic>true</kinematic>` | 1 | 2.04989e-4 | 1.203719 | 0.401151 | Same measured motion as the unflagged control |
| (a) Matched free-link control without the flag | 1 | 2.04989e-4 | 1.203719 | 0.401151 | Plate error fails |
| (b) Pose and velocity overwrite, 10⁶ kg, original inertia | 1 | 1.95818e-8 | 1.216110 | 0.400023 | B-220 tracked within its bands. B-215 exposed inertia and velocity-frame errors. |
| (c) Dead-beat servo, 10⁶ kg, quarter timestep | 0.25 | 3.75e-5 | 1.216259 | 0.400000 | Plate error still fails |

The A/B flag trial used identical `WorldPoseCmd`, `LinearVelocityCmd` and `AngularVelocityCmd` commands. DART gave identical measured error, displacement and peak speed with and without the flag. Its SDF construction sets mobility from model-level `Static()`. [gz-physics 7.6.0 source](https://github.com/gazebosim/gz-physics/blob/gz-physics7_7.6.0/dartsim/src/SDFFeatures.cc)

At 3.002 s in the original servo run, the plate moved at 0.602451 m/s and the cube at 0.602446 m/s. The previous tracking lag of 0.202451 mm adds 0.202451 m/s to the 0.4 m/s target in the dead-beat update at 1 ms. The spike came from servo catch-up at contact. The prescribed constant sweep and the existing speed band agree with the overwrite run.

The selected recipe resets the gravity-free link to the start-of-step pose and finite-difference velocity at each step. It uses 10⁶ kg with 10⁵ kg·m² diagonal inertia. An initial B-215 trial still showed 1.636 mm position error at half rotation because Gazebo rotates link-frame velocity commands into world coordinates. The probe now transforms the world target velocity into the current link frame before sending the command. [Gazebo Sim 8.11.0 source](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2741)


## Roll-up

| Item | Isaac | Gazebo | Agreement |
|---|---|---|---|
| P0 | N/A (no recording) | PASS | Gazebo meets the law. Isaac has no P0 recording. |
| A-212 | FAIL | PASS | Isaac departs from static sag and damping independence. |
| A-227 | PASS | PASS | Both engines meet the applicable laws |
| A-216 | PASS | PASS | Both engines meet the applicable laws |
| A-219 | FAIL | PASS | Isaac exceeds the held-sag and low-speed tolerances. |
| A-189 | PASS | PASS | Both engines meet the applicable laws |
| B-215 | PASS | PASS | Both engines meet the applicable laws |
| B-218 | FAIL | FAIL | Isaac departs from the high-friction lag law. Gazebo exceeds two teleport transfer limits. |
| B-220 | PASS | PASS | Both engines meet the applicable laws |
