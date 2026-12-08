# Physics comparison

Isaac recording revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
MuJoCo peer revision `7fe47cbbfb0f956cea19281684eff2bcb4f7ac87`.
Gazebo and MuJoCo recording versions, source revisions, images and UTC dates appear below.
Gazebo recording host AMD Ryzen 9 5950X, x86-64 Linux.

## P0 · Velocity semantics

Travel = plate travel − v²/(2μg), within 10%. Teleport travel < 5%.

Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `62ed4d5610a61d5f4894637f467d36b28b7264ef`, image `cyc/gazebo:test`, 2026-12-08T01:03:58.045806+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:30.003175+00:00.

[Gazebo result](../test/results/P0.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/P0.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| payload_travel_mu_0.2_v_0.5 | 0.9362895 · rel 0.1 | — | 0.9365394 (Δ +0.02669%) ✓ | 0.9355871 (Δ -0.07502%) ✓ |
| payload_travel_mu_0.2_v_1.8 | 2.774312 · rel 0.1 | — | 2.775212 (Δ +0.03244%) ✓ | 2.773329 (Δ -0.03544%) ✓ |
| payload_travel_mu_0.5_v_0.5 | 0.9745158 · rel 0.1 | — | 0.9747657 (Δ +0.02564%) ✓ | 0.9743191 (Δ -0.02018%) ✓ |
| payload_travel_mu_0.5_v_1.8 | 3.269725 · rel 0.1 | — | 3.270625 (Δ +0.02752%) ✓ | 3.270293 (Δ +0.01738%) ✓ |
| teleport_mu_0.2_v_0.5 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0%) ✓ | 1.056744e-12 (Δ -0.05) (full sweep 0.000269%) ✓ |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.836%) ✓ | 5.119414e-14 (Δ -0.05) (full sweep 2.54%) ✓ |
| teleport_mu_0.5_v_0.5 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0%) ✓ | 6.77905e-11 (Δ -0.05) (full sweep 0.00202%) ✓ |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 1.03%) ✓ | 5.22979e-12 (Δ -0.05) (full sweep 2.15%) ✓ |
| **Law pass** | | **N/A (no recording)** | **PASS** | **PASS** |

Isaac has no standalone P0 recording. Gazebo uses the same free-link pose and velocity overwrite as B-215, B-218, and B-220.

## A-212 · Single-joint sag

Sag = mg/k within 2%, log slope −1 ±0.02, drift ≤0.001 mm, damping spread ≤1%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, image `cyc/gazebo:test`, 2026-12-08T00:19:36.416980+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:30.811604+00:00.

[Gazebo result](../test/results/A-212.json)
[Isaac recording](../test/isaac_ref/A-212-sag.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/A-212.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| droop_5000.0 | 19.62 · rel 0.02 | 19.43232 (Δ -0.9566%) ✓ | — | — |
| drift_5000.0 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | — | — |
| droop_10000.0 | 9.81 · rel 0.02 | 9.630191 (Δ -1.833%) ✓ | — | — |
| drift_10000.0 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | — | — |
| droop_100000.0 | 0.981 · rel 0.02 | 0.8564472 (Δ -12.7%) ✗ | — | — |
| drift_100000.0 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | — | — |
| droop_500000.0 | 0.1962 · rel 0.02 | 0.1175284 (Δ -40.1%) ✗ | — | — |
| drift_500000.0 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | — | — |
| droop_1000000.0 | 0.0981 · rel 0.02 | 0.03786683 (Δ -61.4%) ✗ | — | — |
| drift_1000000.0 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | — | — |
| slope | [-1.02, -0.98] · inclusive interval | -1.155924 (Δ to band -0.1359) ✗ | -1 (Δ to band +0) ✓ | -1 (Δ to band +0) ✓ |
| damping_independence | 0.000981 · upper bound and verdict | 0.07161498 (Δ +0.07063) ✗ | 9.436896e-13 (Δ -0.000981) ✓ | 1.165734e-12 (Δ -0.000981) ✓ |
| droop_5000 | 19.62 · rel 0.02 | — | 19.62 (Δ +5.507e-12%) ✓ | 19.62 (Δ -4.396e-12%) ✓ |
| drift_5000 | [0, 0.001] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| droop_10000 | 9.81 · rel 0.02 | — | 9.81 (Δ +8.327e-12%) ✓ | 9.81 (Δ -1.843e-12%) ✓ |
| drift_10000 | [0, 0.001] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| droop_100000 | 0.981 · rel 0.02 | — | 0.981 (Δ +2.929e-11%) ✓ | 0.981 (Δ -2.165e-11%) ✓ |
| drift_100000 | [0, 0.001] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| droop_500000 | 0.1962 · rel 0.02 | — | 0.1962 (Δ +1.594e-10%) ✓ | 0.1962 (Δ -9.522e-11%) ✓ |
| drift_500000 | [0, 0.001] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| droop_1000000 | 0.0981 · rel 0.02 | — | 0.0981 (Δ +2.726e-10%) ✓ | 0.0981 (Δ -2.367e-10%) ✓ |
| drift_1000000 | [0, 0.001] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac artifact (implicit drive, dt = 1/60). See [sag and damping evidence](experiments/REPRODUCE.md#a-212).

<details>
<summary>Isaac-matched numeric deviations for A-212</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| points[5000].settled_position_m | 0.2805677 | 0.28038 (-0.07%) | 0.28038 (-0.07%) | 0.28038 (-0.07%) |
| points[5000].droop_mm | 19.43232 | 19.62 (+0.97%) | 19.62 (+0.97%) | 19.62 (+0.97%) |
| points[5000].drift_mm | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) |
| points[5000].stiffness_N_per_m | 5000 | 5000 (+0.00%) | 5000 (+0.00%) | 5000 (+0.00%) |
| points[10000].settled_position_m | 0.2903698 | 0.29019 (-0.06%) | 0.29019 (-0.06%) | 0.29019 (-0.06%) |
| points[10000].droop_mm | 9.630191 | 9.81 (+1.87%) | 9.81 (+1.87%) | 9.81 (+1.87%) |
| points[10000].drift_mm | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) |
| points[10000].stiffness_N_per_m | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | 10000 (+0.00%) |
| points[100000].settled_position_m | 0.2991436 | 0.299019 (-0.04%) | 0.1454233 (-51.39%) | 0.299019 (-0.04%) |
| points[100000].droop_mm | 0.8564472 | 0.981 (+14.54%) | 154.5767 (+17948.60%) | 0.981 (+14.54%) |
| points[100000].drift_mm | 0 | 0 (0.00%) | 166.6667 (undefined (Δ +166.6667)) | 5.551115e-14 (undefined (Δ +5.551115e-14)) |
| points[100000].stiffness_N_per_m | 100000 | 100000 (+0.00%) | 100000 (+0.00%) | 100000 (+0.00%) |
| points[500000].settled_position_m | 0.2998825 | 0.2998038 (-0.03%) | 0.3333337 (+11.15%) | 0.2998038 (-0.03%) |
| points[500000].droop_mm | 0.1175284 | 0.1962 (+66.94%) | -33.33374 (-28462.27%) | 0.1962 (+66.94%) |
| points[500000].drift_mm | 0 | 0 (0.00%) | 166.6667 (undefined (Δ +166.6667)) | 5.551115e-14 (undefined (Δ +5.551115e-14)) |
| points[500000].stiffness_N_per_m | 500000 | 500000 (+0.00%) | 500000 (+0.00%) | 500000 (+0.00%) |
| points[1000000].settled_position_m | 0.2999621 | 0.2999019 (-0.02%) | 0.3333342 (+11.13%) | 0.0003274943 (-99.89%) |
| points[1000000].droop_mm | 0.03786683 | 0.0981 (+159.07%) | -33.33416 (-88129.97%) | 299.6725 (+791285.23%) |
| points[1000000].drift_mm | 0 | 0 (0.00%) | 166.6667 (undefined (Δ +166.6667)) | 1.130263e+08 (undefined (Δ +1.130263e+08)) |
| points[1000000].stiffness_N_per_m | 1000000 | 1000000 (+0.00%) | 1000000 (+0.00%) | 1000000 (+0.00%) |
| damping_control.fixed_stiffness | 1000000 | 1000000 (+0.00%) | 1000000 (+0.00%) | 1000000 (+0.00%) |
| damping_control.droop_spread_mm | 0.07161498 | 5.551115e-14 (-100.00%) | 3.074373e-06 (-100.00%) | 420229.6 (+586789971.37%) |
| loglog_slope | -1.155924 | -1 (+13.49%) | — | — |

</details>

## A-227 · Serial-joint sag

Sag = supported weight / k within 5%. Held joints move >1 mm and return within 0.05 mm.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `d5b02f9c6982cee24bb1051594ccf580362e3e74`, image `cyc/gazebo:test`, 2026-12-08T00:17:48.481925+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:30.945381+00:00.

[Gazebo result](../test/results/A-227.json)
[Isaac recording](../test/isaac_ref/A-227-multijoint.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/A-227.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| accumulation_ratio | 1 · rel 0.05 | 1.022879 (Δ +2.288%) ✓ | 1 (Δ +1.998e-13%) ✓ | 1 (Δ -1.11e-14%) ✓ |
| moved_joint_shortfall | 29.43 · rel 0.05 | 30.37122 (Δ +3.198%) ✓ | 29.43 (Δ -6.573e-12%) ✓ | 29.43 (Δ -6.75e-12%) ✓ |
| sag_joint_0 | 29.43 · rel 0.05 | 30.35053 (Δ +3.128%) ✓ | 29.43 (Δ +2.22e-13%) ✓ | 29.43 (Δ +4.441e-14%) ✓ |
| drift_joint_0 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| sag_joint_1 | 19.62 · rel 0.05 | 20.04693 (Δ +2.176%) ✓ | 19.62 (Δ +2.442e-13%) ✓ | 19.62 (Δ +6.661e-14%) ✓ |
| drift_joint_1 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| sag_joint_2 | 9.81 · rel 0.05 | 9.809218 (Δ -0.007968%) ✓ | 9.81 (Δ +4.441e-14%) ✓ | 9.81 (Δ -3.442e-13%) ✓ |
| drift_joint_2 | [0, 0.001] · inclusive interval | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| transient_joint_1 | 1 · strict lower bound | 45.23207 (Δ +44.23) ✓ | 44.34551 (Δ +43.35) ✓ | 44.21755 (Δ +43.22) ✓ |
| residual_joint_1 | 0.05 · strict upper bound | 0.002250075 (Δ -0.04775) ✓ | 4.510281e-14 (Δ -0.05) ✓ | 8.326673e-14 (Δ -0.05) ✓ |
| transient_joint_2 | 1 · strict lower bound | 29.09824 (Δ +28.1) ✓ | 29.33269 (Δ +28.33) ✓ | 29.1318 (Δ +28.13) ✓ |
| residual_joint_2 | 0.05 · strict upper bound | 0.001909211 (Δ -0.04809) ✓ | 5.030698e-14 (Δ -0.05) ✓ | 8.84709e-14 (Δ -0.05) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

<details>
<summary>Isaac-matched numeric deviations for A-227</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| chain.per_joint[joint_0].supported_mass_kg | 15 | 15 (+0.00%) | 15 (+0.00%) | 15 (+0.00%) |
| chain.per_joint[joint_0].settled_position_m | -0.03035053 | -0.02943 (+3.03%) | -23904.08 (-78759928.39%) | -0.02943 (+3.03%) |
| chain.per_joint[joint_0].sag_mm | 30.35053 | 29.43 (-3.03%) | 2.390408e+07 (+78759928.39%) | 29.43 (-3.03%) |
| chain.per_joint[joint_0].drift_mm | 0 | 0 (0.00%) | 1.332161e+08 (undefined (Δ +1.332161e+08)) | 0 (0.00%) |
| chain.per_joint[joint_1].supported_mass_kg | 10 | 10 (+0.00%) | 10 (+0.00%) | 10 (+0.00%) |
| chain.per_joint[joint_1].settled_position_m | -0.02004693 | -0.01962 (+2.13%) | -23442.03 (-116935650.75%) | -0.01962 (+2.13%) |
| chain.per_joint[joint_1].sag_mm | 20.04693 | 19.62 (-2.13%) | 2.344203e+07 (+116935650.75%) | 19.62 (-2.13%) |
| chain.per_joint[joint_1].drift_mm | 0 | 0 (0.00%) | 2.46947e+08 (undefined (Δ +2.46947e+08)) | 0 (0.00%) |
| chain.per_joint[joint_2].supported_mass_kg | 5 | 5 (+0.00%) | 5 (+0.00%) | 5 (+0.00%) |
| chain.per_joint[joint_2].settled_position_m | -0.009809218 | -0.00981 (-0.01%) | 48342.34 (+492825708.86%) | -0.00981 (-0.01%) |
| chain.per_joint[joint_2].sag_mm | 9.809218 | 9.81 (+0.01%) | -4.834234e+07 (-492825708.86%) | 9.81 (+0.01%) |
| chain.per_joint[joint_2].drift_mm | 0 | 0 (0.00%) | 1.626657e+08 (undefined (Δ +1.626657e+08)) | 0 (0.00%) |
| chain.cumulative_tip_error_mm | 60.20668 | 58.86 (-2.24%) | -996223.9 (-1654773.37%) | 58.86 (-2.24%) |
| chain.sum_of_predicted_mm | 58.86 | 58.86 (+0.00%) | 58.86 (+0.00%) | 58.86 (+0.00%) |
| chain.accumulation_ratio | 1.022879 | 1 (-2.24%) | -16925.31 (-1654773.37%) | 1 (-2.24%) |
| coupling.moved_target_m | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | 0.5 (+0.00%) |
| coupling.moved_settled_m | 0.4696288 | 0.47057 (+0.20%) | 56431.65 (+12016125.74%) | 0.47057 (+0.20%) |
| coupling.moved_reached_mm_short | 30.37122 | 29.43 (-3.10%) | -5.643115e+07 (-185804807.49%) | 29.43 (-3.10%) |
| coupling.held_joints[joint_1].resting_position_m | -0.02004693 | -0.01962 (+2.13%) | -23442.03 (-116935650.75%) | -0.01962 (+2.13%) |
| coupling.held_joints[joint_1].peak_transient_deviation_mm | 45.23207 | 36.01029 (-20.39%) | 1.582732e+08 (+349913494.91%) | 43.92115 (-2.90%) |
| coupling.held_joints[joint_1].residual_deviation_mm | 0.002250075 | 6.938894e-15 (-100.00%) | 7.716625e+07 (+3429496427983.47%) | 3.469447e-15 (-100.00%) |
| coupling.held_joints[joint_1].peak_at_time_s | 0.05 | 0.06666667 (+33.33%) | 7.383333 (+14666.67%) | 0.06666667 (+33.33%) |
| coupling.held_joints[joint_2].resting_position_m | -0.009809218 | -0.00981 (-0.01%) | 48342.34 (+492825708.86%) | -0.00981 (-0.01%) |
| coupling.held_joints[joint_2].peak_transient_deviation_mm | 29.09824 | 22.38583 (-23.07%) | 1.569928e+08 (+539526866.30%) | 28.29461 (-2.76%) |
| coupling.held_joints[joint_2].residual_deviation_mm | 0.001909211 | 1.734723e-15 (-100.00%) | 3.934708e+07 (+2060907462857.48%) | 3.469447e-15 (-100.00%) |
| coupling.held_joints[joint_2].peak_at_time_s | 0.05 | 0.06666667 (+33.33%) | 5.35 (+10600.00%) | 0.06666667 (+33.33%) |

</details>

## A-216 · Trajectory tracking

Sine RMS matches the linear ODE within 10%, with decade slope −0.5 ±0.1.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, image `cyc/gazebo:test`, 2026-12-08T00:19:14.331584+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:34.159914+00:00.

[Gazebo result](../test/results/A-216.json)
[Isaac recording](../test/isaac_ref/A-216-tracking.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/A-216.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| steady_state_28647.88975654116 | 1e-06 · strict upper bound | 5.364418e-07 (Δ -4.636e-07) ✓ | — | — |
| steady_state_286478.89756541164 | 1e-06 · strict upper bound | 2.086163e-07 (Δ -7.914e-07) ✓ | — | — |
| steady_state_2864788.9756541164 | 1e-06 · strict upper bound | 1.192093e-07 (Δ -8.808e-07) ✓ | — | — |
| rms_decreases | True · strictly decreasing | [22.92845, 3.571548, 0.07503053] ✓ | [31.00767, 9.797464, 3.028036] ✓ | [31.0101, 9.798006, 3.028183] ✓ |
| repeat_rms_spread_mrad | 1e-12 · strict upper bound | 0 (Δ -1e-12) ✓ | 0 (Δ -1e-12) ✓ | 0 (Δ -1e-12) ✓ |
| repeat_ss_spread_mrad | 1e-12 · strict upper bound | 0 (Δ -1e-12) ✓ | 0 (Δ -1e-12) ✓ | 0 (Δ -1e-12) ✓ |
| ode_and_scaling | None · Isaac uses overdamping and dt = 1/60 s | N/A (Isaac uses overdamping and dt = 1/60 s) | — | — |
| steady_state_500 | 1e-06 · strict upper bound | — | 3.275158e-15 (Δ -1e-06) ✓ | 1.998401e-15 (Δ -1e-06) ✓ |
| steady_state_5000 | 1e-06 · strict upper bound | — | 1.110223e-15 (Δ -1e-06) ✓ | 1.665335e-15 (Δ -1e-06) ✓ |
| steady_state_50000 | 1e-06 · strict upper bound | — | 3.885781e-16 (Δ -1e-06) ✓ | 0 (Δ -1e-06) ✓ |
| ode_rms_500 | 31.06375 · rel 0.1 | — | 31.00767 (Δ -0.1805%) ✓ | 31.0101 (Δ -0.1727%) ✓ |
| ode_rms_5000 | 9.853084 · rel 0.1 | — | 9.797464 (Δ -0.5645%) ✓ | 9.798006 (Δ -0.559%) ✓ |
| ode_rms_50000 | 3.08359 · rel 0.1 | — | 3.028036 (Δ -1.802%) ✓ | 3.028183 (Δ -1.797%) ✓ |
| slope_0 | [-0.6, -0.4] · inclusive interval | — | -0.5003554 (Δ to band +0) ✓ | -0.5003655 (Δ to band +0) ✓ |
| slope_1 | [-0.6, -0.4] · inclusive interval | — | -0.5099527 (Δ to band +0) ✓ | -0.5099556 (Δ to band +0) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

Isaac's damping ratio is 7.57 at dt = 1/60 s. Its slope describes the discretization regime.

<details>
<summary>Isaac-matched numeric deviations for A-216</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| stiffness_sweep[28647.89].K_Nm_per_rad | 28647.89 | 28647.89 (+0.00%) | 28647.89 (+0.00%) | 28647.89 (+0.00%) |
| stiffness_sweep[28647.89].zeta | 7.569398 | 7.569398 (+0.00%) | 7.569398 (+0.00%) | 7.569398 (-0.00%) |
| stiffness_sweep[28647.89].step.settled_rad | 0.4999995 | 0.5 (+0.00%) | -850883.6 (-170176995.04%) | 0.5 (+0.00%) |
| stiffness_sweep[28647.89].step.steady_state_error_rad | 5.364418e-07 | 0 (-100.00%) | 850884.1 (+158616285603405.44%) | 0 (-100.00%) |
| stiffness_sweep[28647.89].step.steady_state_error_mrad | 0.0005364418 | 0 (-100.00%) | 8.508841e+08 (+158616285603405.47%) | — |
| stiffness_sweep[28647.89].step.residual_drift_mrad | 0 | 0 (0.00%) | 2.777778e+09 (undefined (Δ +2.777778e+09)) | — |
| stiffness_sweep[28647.89].step.overshoot_rad | -5.364418e-07 | 0 (+100.00%) | 538004.9 (+100291380109518.06%) | — |
| stiffness_sweep[28647.89].step.overshoot_frac | -1.072884e-06 | 0 (+100.00%) | 1076010 (+100291380109518.06%) | 0 (+100.00%) |
| stiffness_sweep[28647.89].step.settle_step | 6 | 8 (+33.33%) | 180 (+2900.00%) | 4 (-33.33%) |
| stiffness_sweep[28647.89].sine.max_tracking_error_mrad | 32.84069 | 44.14767 (+34.43%) | 2.239773e+09 (+6820114850.49%) | 18.21759 (-44.53%) |
| stiffness_sweep[28647.89].sine.rms_tracking_error_mrad | 22.92845 | 30.73623 (+34.05%) | 1.628808e+09 (+7103872011.69%) | 12.76618 (-44.32%) |
| stiffness_sweep[28647.89].sine.amplitude_ratio | 0.9960541 | 0.9938194 (-0.22%) | 2.648158e-10 (-100.00%) | 0.9982903 (+0.22%) |
| stiffness_sweep[28647.89].sine.phase_lag_deg | 3 | 5.064084 (+68.80%) | -90.45167 (-3115.06%) | 2.087469 (-30.42%) |
| stiffness_sweep[286478.9].K_Nm_per_rad | 286478.9 | 286478.9 (+0.00%) | 286478.9 (+0.00%) | 286478.9 (+0.00%) |
| stiffness_sweep[286478.9].zeta | 7.569398 | 7.569398 (-0.00%) | 7.569398 (-0.00%) | 7.569398 (-0.00%) |
| stiffness_sweep[286478.9].step.settled_rad | 0.4999998 | 0.5 (+0.00%) | 1467722 (+293544468.15%) | 0.5 (+0.00%) |
| stiffness_sweep[286478.9].step.steady_state_error_rad | 2.086163e-07 | 0 (-100.00%) | -1467722 (-703550984714612.62%) | -3.98015e-13 (-100.00%) |
| stiffness_sweep[286478.9].step.steady_state_error_mrad | 0.0002086163 | 0 (-100.00%) | -1.467722e+09 (-703550984714612.62%) | — |
| stiffness_sweep[286478.9].step.residual_drift_mrad | 0 | 0 (0.00%) | 2.777778e+09 (undefined (Δ +2.777778e+09)) | — |
| stiffness_sweep[286478.9].step.overshoot_rad | -2.086163e-07 | 0 (+100.00%) | 2770899 (+1328227730955848.75%) | — |
| stiffness_sweep[286478.9].step.overshoot_frac | -4.172325e-07 | 0 (+100.00%) | 5541798 (+1328227730955848.75%) | 0.8590369 (+205889343.07%) |
| stiffness_sweep[286478.9].step.settle_step | 2 | 3 (+50.00%) | 180 (+8900.00%) | 24 (+1100.00%) |
| stiffness_sweep[286478.9].sine.max_tracking_error_mrad | 5.079154 | 14.03225 (+176.27%) | 2.764019e+09 (+54418882197.89%) | 25.69761 (+405.94%) |
| stiffness_sweep[286478.9].sine.rms_tracking_error_mrad | 3.571548 | 9.842407 (+175.58%) | 1.95448e+09 (+54723628184.01%) | 8.753856 (+145.10%) |
| stiffness_sweep[286478.9].sine.amplitude_ratio | 0.9996306 | 0.9988752 (-0.08%) | 3.701344e-10 (-100.00%) | 1.00005 (+0.04%) |
| stiffness_sweep[286478.9].sine.phase_lag_deg | 0 | 1.607645 (undefined (Δ +1.607645)) | 66.96313 (undefined (Δ +66.96313)) | -1.390001 (undefined (Δ -1.390001)) |
| stiffness_sweep[2864789].K_Nm_per_rad | 2864789 | 2864789 (+0.00%) | 2864789 (+0.00%) | 2864789 (+0.00%) |
| stiffness_sweep[2864789].zeta | 7.569398 | 7.569398 (+0.00%) | 7.569398 (+0.00%) | 7.569398 (-0.00%) |
| stiffness_sweep[2864789].step.settled_rad | 0.5000001 | 0.5 (-0.00%) | 1380442 (+276088240.99%) | 193.4151 (+38583.02%) |
| stiffness_sweep[2864789].step.steady_state_error_rad | -1.192093e-07 | 0 (+100.00%) | -1380442 (-1157998289611454.00%) | -192.9151 (-161828935880.15%) |
| stiffness_sweep[2864789].step.steady_state_error_mrad | -0.0001192093 | 0 (+100.00%) | -1.380442e+09 (-1157998289611454.25%) | — |
| stiffness_sweep[2864789].step.residual_drift_mrad | 0 | 0 (0.00%) | 2.777778e+09 (undefined (Δ +2.777778e+09)) | — |
| stiffness_sweep[2864789].step.overshoot_rad | 1.788139e-06 | 0 (-100.00%) | 2727259 (+152519370824763.03%) | — |
| stiffness_sweep[2864789].step.overshoot_frac | 3.576279e-06 | 0 (-100.00%) | 5454518 (+152519370824763.03%) | 2788.858 (+77982130655.57%) |
| stiffness_sweep[2864789].step.settle_step | 0 | 2 (undefined (Δ +2)) | 180 (undefined (Δ +180)) | 180 (undefined (Δ +180)) |
| stiffness_sweep[2864789].sine.max_tracking_error_mrad | 0.1065401 | 4.440506 (+4067.92%) | 2.676739e+09 (+2512423913191.13%) | 1394639 (+1309026941.62%) |
| stiffness_sweep[2864789].sine.rms_tracking_error_mrad | 0.07503053 | 3.12313 (+4062.48%) | 1.894088e+09 (+2524422778439.97%) | 429705.9 (+572707930.55%) |
| stiffness_sweep[2864789].sine.amplitude_ratio | 0.9999942 | 0.9997284 (-0.03%) | 3.703065e-10 (-100.00%) | 2787.701 (+278671.72%) |
| stiffness_sweep[2864789].sine.phase_lag_deg | 0 | 0.5087538 (undefined (Δ +0.5087538)) | 67.42855 (undefined (Δ +67.42855)) | 13.01964 (undefined (Δ +13.01964)) |
| repeatability.runs | 3 | 3 (+0.00%) | 3 (+0.00%) | 3 (+0.00%) |
| repeatability.rms_spread_mrad | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) |
| repeatability.ss_spread_mrad | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) |

</details>

## A-219 · Drive limits

Drive force = min(mg, Fmax) within 1%. Position settles and peaks within 2 mm of the upper limit.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, image `cyc/gazebo:test`, 2026-12-08T00:19:45.446088+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:34.935588+00:00.

[Gazebo result](../test/results/A-219.json)
[Isaac recording](../test/isaac_ref/A-219-limits.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/A-219.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| held_0 | True · must hold | True ✓ | True ✓ | True ✓ |
| hold_droop_0 | 0.981 · rel 0.02 | 0.8564889 (Δ -12.69%) ✗ | 0.981 (Δ +2.929e-11%) ✓ | 0.981 (Δ -1.599e-11%) ✓ |
| drive_force_0 | 98.1 · rel 0.01 | N/A (Isaac measured the joint reaction) | 98.1 (Δ +0%) ✓ | 98.1 (Δ +0%) ✓ |
| held_1 | True · must hold | True ✓ | True ✓ | True ✓ |
| hold_droop_1 | 0.981 · rel 0.02 | 0.8564889 (Δ -12.69%) ✗ | 0.981 (Δ +2.929e-11%) ✓ | 0.981 (Δ -3.296e-11%) ✓ |
| drive_force_1 | 98.1 · rel 0.01 | N/A (Isaac measured the joint reaction) | 98.1 (Δ +0%) ✓ | 98.1 (Δ +0%) ✓ |
| lower_limit | [-2.005, -1.995] · inclusive interval | -1.999998 (Δ to band +0) ✓ | -2 (Δ to band +0) ✓ | -2.000207 (Δ to band +0) ✓ |
| drive_force_2 | 49.05 · rel 0.01 | N/A (Isaac measured the joint reaction) | 49.05 (Δ +0%) ✓ | 49.05 (Δ -3.331e-14%) ✓ |
| settled_limit | [0.498, 0.502] · inclusive interval | 0.5013219 (Δ to band +0) ✓ | 0.5 (Δ to band +0) ✓ | 0.5000061 (Δ to band +0) ✓ |
| peak_limit | [0, 2] · inclusive interval | 1.328588 (Δ to band +0) ✓ | 6.194689e-08 (Δ to band +0) ✓ | 0.2838488 (Δ to band +0) ✓ |
| low_velocity_limit | [0, 0.315] · inclusive interval | 0.3267208 (Δ to band +0.01172) ✗ | 0.3 (Δ to band +0) ✓ | — |
| high_velocity_limit | 3.15 · strict lower bound | 69.06216 (Δ +65.91) ✓ | 76.28431 (Δ +73.13) ✓ | — |
| iteration_independence | None · DART Dantzig is a direct solver | 0.09807944 (Δ to band +0) ✓ | N/A (DART Dantzig is a direct solver) | 0 (Δ to band +0) ✓ |
| velocity_limit | None · MuJoCo has no joint velocity limit | — | — | N/A (MuJoCo has no joint velocity limit) |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac artifact (implicit drive, dt = 1/60) for hold droop. Isaac's reported force includes the limit reaction. See [drive-limit evidence](experiments/REPRODUCE.md#a-219).

<details>
<summary>Isaac-matched numeric deviations for A-219</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.
The held spring values compare equilibrium droop. The passive drive does not test effort caps.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| effort_clamp.points[1000000].max_force_N | 1000000 | 1000000 (+0.00%) | 1000000 (+0.00%) | 1000000 (+0.00%) |
| effort_clamp.points[1000000].max_force_vs_load | 10193.68 | 10193.68 (+0.00%) | 10193.68 (+0.00%) | — |
| effort_clamp.points[1000000].settled_position_m | 0.4991435 | 0.499019 (-0.02%) | 14.07819 (+2720.47%) | 0.499019 (-0.02%) |
| effort_clamp.points[1000000].droop_mm | 0.8564889 | 0.981 (+14.54%) | -13578.19 (-1585431.32%) | 0.981 (+14.54%) |
| effort_clamp.points[117.72].max_force_N | 117.72 | 117.72 (+0.00%) | 117.72 (+0.00%) | 117.72 (+0.00%) |
| effort_clamp.points[117.72].max_force_vs_load | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) | — |
| effort_clamp.points[117.72].settled_position_m | 0.4991435 | 0.499019 (-0.02%) | 0.4979817 (-0.23%) | 0.499019 (-0.02%) |
| effort_clamp.points[117.72].droop_mm | 0.8564889 | 0.981 (+14.54%) | 2.018257 (+135.64%) | 0.981 (+14.54%) |
| effort_clamp.points[49.05].max_force_N | 49.05 | — | 49.05 (-0.00%) | 49.05 (+0.00%) |
| effort_clamp.points[49.05].max_force_vs_load | 0.5 | — | 0.5 (-0.00%) | — |
| effort_clamp.points[49.05].settled_position_m | -1.999998 | — | -2 (-0.00%) | -2.000458 (-0.02%) |
| effort_clamp.points[49.05].droop_mm | 2499.998 | — | 2500 (+0.00%) | 2500.458 (+0.02%) |
| velocity_clamp.high_limit_peak_velocity_mps | 69.06216 | 37.5 (-45.70%) | 129.1281 (+86.97%) | — |
| velocity_clamp.low_limit_peak_velocity_mps | 0.3267208 | 0.3 (-8.18%) | 0.3000002 (-8.18%) | — |
| velocity_clamp.low_limit_setting_mps | 0.3 | 0.3 (+0.00%) | 0.3 (+0.00%) | — |
| position_limit.upper_limit_m | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| position_limit.commanded_target_m | 2 | 2 (+0.00%) | 2 (+0.00%) | — |
| position_limit.settled_position_m | 0.5013219 | 0.5 (-0.26%) | 0.5 (-0.26%) | 1.035364 (+106.53%) |
| position_limit.peak_position_m | 0.5013286 | 0.5 (-0.27%) | 0.5 (-0.27%) | 2.187096 (+336.26%) |
| position_limit.overshoot_past_limit_mm | 1.328588 | 6.558667e-07 (-100.00%) | 5.05283e-06 (-100.00%) | 1687.096 (+126884.16%) |
| position_limit.settled_error_from_limit_mm | 1.321912 | 5.855543e-07 (-100.00%) | 4.163941e-06 (-100.00%) | 535.3639 (+40399.22%) |
| solver_iterations.droop_spread_mm | 0.09807944 | — | — | 0 (-100.00%) |
| solver_iterations.points[0].settled_position_m | 0.48047 | — | — | 0.48038 (-0.02%) |
| solver_iterations.points[0].droop_mm | 19.53003 | — | — | 19.62 (+0.46%) |
| solver_iterations.points[0].drift_mm | 0 | — | — | 0 (0.00%) |
| solver_iterations.points[1].settled_position_m | 0.4805681 | — | — | 0.48038 (-0.04%) |
| solver_iterations.points[1].droop_mm | 19.43195 | — | — | 19.62 (+0.97%) |
| solver_iterations.points[1].drift_mm | 0 | — | — | 0 (0.00%) |
| solver_iterations.points[2].settled_position_m | 0.4805681 | — | — | 0.48038 (-0.04%) |
| solver_iterations.points[2].droop_mm | 19.43195 | — | — | 19.62 (+0.97%) |
| solver_iterations.points[2].drift_mm | 0 | — | — | 0 (0.00%) |

</details>

## A-189 · Gain units

SI read-back equals config within 10⁻⁶ relative. Load / deflection equals stiffness within 1%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `acbc67b06393537e82f06926c25002993e63c309`, image `cyc/gazebo:test`, 2026-12-08T00:19:40.723334+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:31.115389+00:00.

[Gazebo result](../test/results/A-189.json)
[Isaac recording](../test/isaac_ref/A-189-gain.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/A-189.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| revolute 800 · gain K · import | 800 · rel 0.0001 | 800 (Δ +5.06e-07%) ✓ | — | — |
| revolute 800 · gain D · import | 40 · rel 0.0001 | 40 (Δ -2.909e-06%) ✓ | — | — |
| revolute 800 · gain K | 800 · rel 1e-06 | 800 (Δ +5.06e-07%) ✓ | 800 (Δ +0%) ✓ | 800 (Δ +0%) ✓ |
| revolute 800 · gain D | 40 · rel 1e-06 | 40 (Δ -2.909e-06%) ✓ | 40 (Δ +0%) ✓ | 40 (Δ +0%) ✓ |
| revolute 180 · gain K · import | 180 · rel 0.0001 | 180 (Δ +2.783e-06%) ✓ | — | — |
| revolute 180 · gain D · import | 90 · rel 0.0001 | 90 (Δ +2.783e-06%) ✓ | — | — |
| revolute 180 · gain K | 180 · rel 1e-06 | 180 (Δ +2.783e-06%) ✓ | 180 (Δ +0%) ✓ | 180 (Δ +0%) ✓ |
| revolute 180 · gain D | 90 · rel 1e-06 | 90 (Δ +2.783e-06%) ✓ | 90 (Δ +0%) ✓ | 90 (Δ +0%) ✓ |
| prismatic 800 · gain K | 800 · rel 1e-06 | 800 (Δ +0%) ✓ | 800 (Δ +0%) ✓ | — |
| effective_gain | None · Isaac benchmark was stage-only | N/A (Isaac benchmark was stage-only) | — | — |
| prismatic 800 · gain D | 40 · rel 1e-06 | — | 40 (Δ +0%) ✓ | — |
| prismatic 180 · gain K | 180 · rel 1e-06 | — | 180 (Δ +0%) ✓ | — |
| prismatic 180 · gain D | 90 · rel 1e-06 | — | 90 (Δ +0%) ✓ | — |
| effective_gain_0 | 800 · rel 0.01 | — | 800 (Δ +3.997e-13%) ✓ | 800 (Δ +3.775e-13%) ✓ |
| effective_gain_1 | 180 · rel 0.01 | — | 180 (Δ +2.012e-07%) ✓ | 180 (Δ +9.059e-12%) ✓ |
| effective_gain_2 | 800 · rel 0.01 | — | 800 (Δ +6.661e-14%) ✓ | 800 (Δ -1.554e-13%) ✓ |
| effective_gain_3 | 180 · rel 0.01 | — | 180 (Δ +1.351e-07%) ✓ | 180 (Δ +4.818e-12%) ✓ |
| bias_K_0 | 800 · rel 1e-06 | — | — | 800 (Δ +0%) ✓ |
| bias_K_1 | 180 · rel 1e-06 | — | — | 180 (Δ +0%) ✓ |
| slide 800 · gain K | 800 · rel 1e-06 | — | — | 800 (Δ +0%) ✓ |
| slide 800 · gain D | 40 · rel 1e-06 | — | — | 40 (Δ +0%) ✓ |
| bias_K_2 | 800 · rel 1e-06 | — | — | 800 (Δ +0%) ✓ |
| slide 180 · gain K | 180 · rel 1e-06 | — | — | 180 (Δ +0%) ✓ |
| slide 180 · gain D | 90 · rel 1e-06 | — | — | 90 (Δ +0%) ✓ |
| bias_K_3 | 180 · rel 1e-06 | — | — | 180 (Δ +0%) ✓ |
| range_0 | [-3.141593, -3.141593] · inclusive interval | — | — | -3.141593 (Δ to band +0) ✓ |
| range_1 | [3.141593, 3.141593] · inclusive interval | — | — | 3.141593 (Δ to band +0) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

| Gain | Configured stiffness | Isaac stored, converted to SI | Gazebo measured effective stiffness |
|---|---|---|---|
| revolute | 800 N·m/rad | 800 (+5.06e-07%) | 800 (+4e-13%) |
| revolute | 180 N·m/rad | 180 (+2.78e-06%) | 180 (+2.01e-07%) |
| prismatic | 800 N/m | 800 (+0%) | 800 (+6.66e-14%) |
| prismatic | 180 N/m | — | 180 (+1.35e-07%) |

Isaac stores angular gains per degree. The table shows SI values after one conversion. The Isaac benchmark was stage-only.

<details>
<summary>Isaac-matched numeric deviations for A-189</summary>

Isaac dt = None s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| cases[import_path, hinge, 800].config_K | 800 | 800 (+0.00%) | 800 (+0.00%) |
| cases[import_path, hinge, 800].config_D | 40 | 40 (+0.00%) | — |
| cases[import_path, hinge, 800].stored_K | 800 | 800 (-0.00%) | 800 (-0.00%) |
| cases[import_path, hinge, 800].stored_D | 40 | 40 (+0.00%) | 40 (+0.00%) |
| cases[runtime_apply_path, hinge, 800].config_K | 800 | 800 (+0.00%) | 800 (+0.00%) |
| cases[runtime_apply_path, hinge, 800].config_D | 40 | 40 (+0.00%) | — |
| cases[runtime_apply_path, hinge, 800].stored_K | 800 | 800 (-0.00%) | 800 (-0.00%) |
| cases[runtime_apply_path, hinge, 800].stored_D | 40 | 40 (+0.00%) | 40 (+0.00%) |
| cases[import_path, hinge, 180].config_K | 180 | 180 (+0.00%) | 180 (+0.00%) |
| cases[import_path, hinge, 180].config_D | 90 | 90 (+0.00%) | — |
| cases[import_path, hinge, 180].stored_K | 180 | 180 (-0.00%) | 180 (-0.00%) |
| cases[import_path, hinge, 180].stored_D | 90 | 90 (-0.00%) | 90 (-0.00%) |
| cases[runtime_apply_path, hinge, 180].config_K | 180 | 180 (+0.00%) | 180 (+0.00%) |
| cases[runtime_apply_path, hinge, 180].config_D | 90 | 90 (+0.00%) | — |
| cases[runtime_apply_path, hinge, 180].stored_K | 180 | 180 (-0.00%) | 180 (-0.00%) |
| cases[runtime_apply_path, hinge, 180].stored_D | 90 | 90 (-0.00%) | 90 (-0.00%) |
| cases[runtime_apply_path, prismatic, 800].config_K | 800 | 800 (+0.00%) | 800 (+0.00%) |
| cases[runtime_apply_path, prismatic, 800].stored_K | 800 | 800 (+0.00%) | 800 (+0.00%) |

</details>

## B-215 · L2 pose tracking

Position <10⁻⁶ m, angle <10⁻⁴°, with contact on all shapes.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `b78b2d7d5f9d07f3712f52db0dd24bc7c4c580a7`, image `cyc/gazebo:test`, 2026-12-08T00:35:08.366300+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:37.411067+00:00.

[Gazebo result](../test/results/B-215.json)
[Isaac recording](../test/isaac_ref/B-215-hold.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/B-215.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| teleport_leaf_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [6.101031e-08, 4.517745e-06, 16] ✓ | — | — |
| teleport_leaf_finite | True · finite | True ✓ | — | — |
| teleport_internal_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [1.276894e-07, 4.517745e-06, 18] ✓ | — | — |
| teleport_internal_finite | True · finite | True ✓ | — | — |
| teleport_base_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [2.403942e-07, 4.517745e-06, 40] ✓ | — | — |
| teleport_base_finite | True · finite | True ✓ | — | — |
| teleport_odd_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | [4.610062e-07, 4.517745e-06, 25] ✓ | — | — |
| teleport_odd_finite | True · finite | True ✓ | — | — |
| velocity_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.408809e-10, 5.169769e-09, 5999] ✓ | [6.911018e-07, 7.818703e-08, 5959] ✓ |
| velocity_leaf_link_finite | True · finite | — | True ✓ | True ✓ |
| velocity_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.40881e-10, 5.169767e-09, 5999] ✓ | [6.911018e-07, 6.329538e-08, 5979] ✓ |
| velocity_internal_link_finite | True · finite | — | True ✓ | True ✓ |
| velocity_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.408804e-10, 7.499909e-09, 5999] ✓ | [6.911018e-07, 5.822197e-09, 5959] ✓ |
| velocity_base_link_finite | True · finite | — | True ✓ | True ✓ |
| velocity_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.342608e-10, 9.326744e-09, 6000] ✓ | [6.911018e-07, 1.961021e-08, 5957] ✓ |
| velocity_odd_shape_finite | True · finite | — | True ✓ | True ✓ |
| teleport_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.831027e-15, 9.174122e-14, 195] ✓ | [0, 0, 190] ✓ |
| teleport_leaf_link_finite | True · finite | — | True ✓ | True ✓ |
| teleport_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.986027e-15, 9.174122e-14, 277] ✓ | [0, 0, 265] ✓ |
| teleport_internal_link_finite | True · finite | — | True ✓ | True ✓ |
| teleport_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [2.701289e-15, 9.174122e-14, 559] ✓ | [0, 0, 557] ✓ |
| teleport_base_link_finite | True · finite | — | True ✓ | True ✓ |
| teleport_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [5.402578e-15, 9.174122e-14, 299] ✓ | [0, 0, 298] ✓ |
| teleport_odd_shape_finite | True · finite | — | True ✓ | True ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

<details>
<summary>Isaac-matched numeric deviations for B-215</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| lanes[teleport].shapes[leaf].max_position_error_m | 6.101031e-08 | 1.570092e-16 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[leaf].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[leaf].contact_frames | 16 | 11 (-31.25%) | 17 (+6.25%) |
| lanes[teleport].shapes[leaf].pusher_final_z_m | 0.05999991 | 0.04651585 (-22.47%) | 0.05972417 (-0.46%) |
| lanes[teleport].shapes[internal].max_position_error_m | 1.276894e-07 | 9.155134e-16 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[internal].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[internal].contact_frames | 18 | 16 (-11.11%) | 19 (+5.56%) |
| lanes[teleport].shapes[internal].pusher_final_z_m | 0.05999985 | 0.02570069 (-57.17%) | 0.05972417 (-0.46%) |
| lanes[teleport].shapes[base].max_position_error_m | 2.403942e-07 | 1.986027e-15 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[base].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[base].contact_frames | 40 | 33 (-17.50%) | 40 (+0.00%) |
| lanes[teleport].shapes[base].pusher_final_z_m | 0.0600001 | -0.004584351 (-107.64%) | 0.05972417 (-0.46%) |
| lanes[teleport].shapes[odd].max_position_error_m | 4.610062e-07 | 3.636722e-15 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[odd].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].shapes[odd].contact_frames | 25 | 17 (-32.00%) | 27 (+8.00%) |
| lanes[teleport].shapes[odd].pusher_final_z_m | 0.05999991 | 0.05972754 (-0.45%) | 0.05972417 (-0.46%) |

</details>

## B-218 · L2 carry speed

Critical speed = √(2μgL), L = 1.1 m. Carried lag = v²/(2μg), both within 10%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `02044fa20b5664854ab267511abb59328e75cdcf`, image `cyc/gazebo:test`, 2026-12-08T01:04:47.578811+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:41.217559+00:00.

[Gazebo result](../test/results/B-218.json)
[Isaac recording](../test/isaac_ref/B-218-carry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/B-218.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| critical_speed_mu_0.2 | 2.077595 · bracket within 10% | [1.8, 2.4] ✓ | [1.973715, 2.077595] ✓ | [1.869835, 1.973715] ✓ |
| critical_speed_mu_0.5 | 3.284966 · bracket within 10% | [3, 3.6] ✓ | [3, 3.120717] ✓ | [3, 3.120717] ✓ |
| critical_speed_mu_1.0 | 4.645643 · bracket within 10% | [3.6, 4.5] ✓ | [4.181079, 4.413361] ✓ | [3.948797, 4.181079] ✓ |
| slip_mu_0.2_v_0.6 | 0.09174312 · rel 0.1 | 0.08731968 (Δ -4.822%) ✓ | 0.09144327 (Δ -0.3268%) ✓ | 0.09307056 (Δ +1.447%) ✓ |
| slip_mu_0.2_v_1.2 | 0.3669725 · rel 0.1 | 0.3609512 (Δ -1.641%) ✓ | 0.3663727 (Δ -0.1634%) ✓ | 0.3716902 (Δ +1.286%) ✓ |
| slip_mu_0.2_v_1.8 | 0.8256881 · rel 0.1 | 0.8239892 (Δ -0.2058%) ✓ | 0.8247882 (Δ -0.109%) ✓ | 0.8389313 (Δ +1.604%) ✓ |
| slip_mu_0.5_v_1.2 | 0.146789 · rel 0.1 | 0.1376059 (Δ -6.256%) ✓ | 0.1461895 (Δ -0.4084%) ✓ | 0.1473432 (Δ +0.3775%) ✓ |
| slip_mu_0.5_v_1.8 | 0.3302752 · rel 0.1 | 0.3176215 (Δ -3.831%) ✓ | 0.3293753 (Δ -0.2725%) ✓ | 0.3322924 (Δ +0.6108%) ✓ |
| slip_mu_0.5_v_2.4 | 0.587156 · rel 0.1 | 0.5723536 (Δ -2.521%) ✓ | 0.5859563 (Δ -0.2043%) ✓ | 0.5913997 (Δ +0.7228%) ✓ |
| slip_mu_0.5_v_3 | 0.9174312 · rel 0.1 | 0.9024356 (Δ -1.635%) ✓ | 0.9159314 (Δ -0.1635%) ✓ | 0.9259024 (Δ +0.9234%) ✓ |
| slip_mu_1.0_v_1.2 | 0.0733945 · rel 0.1 | 0.06220122 (Δ -15.25%) ✗ | 0.07279557 (Δ -0.816%) ✓ | 0.07242477 (Δ -1.321%) ✓ |
| slip_mu_1.0_v_1.8 | 0.1651376 · rel 0.1 | 0.1469152 (Δ -11.03%) ✗ | 0.1642389 (Δ -0.5443%) ✓ | 0.1619466 (Δ -1.932%) ✓ |
| slip_mu_1.0_v_2.4 | 0.293578 · rel 0.1 | 0.2651536 (Δ -9.682%) ✓ | 0.2923791 (Δ -0.4084%) ✓ | 0.2845952 (Δ -3.06%) ✓ |
| slip_mu_1.0_v_3 | 0.4587156 · rel 0.1 | 0.4119184 (Δ -10.2%) ✗ | 0.4572164 (Δ -0.3268%) ✓ | 0.434442 (Δ -5.292%) ✓ |
| slip_mu_1.0_v_3.6 | 0.6605505 · rel 0.1 | 0.5793559 (Δ -12.29%) ✗ | 0.6587507 (Δ -0.2725%) ✓ | 0.6042814 (Δ -8.519%) ✓ |
| friction_monotonic | True · strictly increasing | True ✓ | True ✓ | True ✓ |
| teleport_control | None · Isaac result contains no teleport lane | N/A (Isaac result contains no teleport lane) | — | — |
| slip_mu_0.2_v_1.7659555 | 0.79475 · rel 0.1 | — | 0.793867 (Δ -0.1111%) ✓ | 0.8076598 (Δ +1.624%) ✓ |
| slip_mu_0.2_v_1.8698353 | 0.891 · rel 0.1 | — | 0.890065 (Δ -0.1049%) ✓ | 0.9070333 (Δ +1.799%) ✓ |
| slip_mu_0.2_v_1.973715 | 0.99275 · rel 0.1 | — | 0.9877776 (Δ -0.5009%) ✓ | — |
| slip_mu_0.5_v_2.7922209 | 0.79475 · rel 0.1 | — | 0.7933541 (Δ -0.1756%) ✓ | 0.8016781 (Δ +0.8717%) ✓ |
| slip_mu_0.5_v_2.9564692 | 0.891 · rel 0.1 | — | 0.8895219 (Δ -0.1659%) ✓ | 0.8990631 (Δ +0.905%) ✓ |
| slip_mu_1.0_v_3.9487967 | 0.79475 · rel 0.1 | — | 0.7927769 (Δ -0.2483%) ✓ | 0.7214367 (Δ -9.225%) ✓ |
| slip_mu_1.0_v_4.1810788 | 0.891 · rel 0.1 | — | 0.8889104 (Δ -0.2345%) ✓ | — |
| teleport_mu_0.2_v_0.6 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 2.84%) ✓ | 2.919259e-11 (Δ -0.05) (full sweep 0.323%) ✓ |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.329%) ✓ | 2.300682e-12 (Δ -0.05) (full sweep 0.0398%) ✓ |
| teleport_mu_0.5_v_0.6 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 8.29%) ✓ | 1.931901e-11 (Δ -0.05) (full sweep 0.577%) ✓ |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.416%) ✓ | 2.128439e-12 (Δ -0.05) (full sweep 0.27%) ✓ |
| teleport_mu_1.0_v_0.6 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 8.29%) ✓ | 3.562161e-13 (Δ -0.05) (full sweep 1.22%) ✓ |
| teleport_mu_1.0_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.385%) ✓ | 3.955179e-14 (Δ -0.05) (full sweep 0.277%) ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

| μ | Predicted critical speed (m/s) | Isaac bracket (m/s) | Gazebo bracket (m/s) |
|---|---|---|---|
| 0.2 | 2.07759 | [1.8, 2.4] (-13.4%, +15.5%) | [1.973715, 2.077595] (-5.0%, -0.0%) |
| 0.5 | 3.28497 | [3, 3.6] (-8.7%, +9.6%) | [3, 3.120717] (-8.7%, -5.0%) |
| 1.0 | 4.64564 | [3.6, 4.5] (-22.5%, -3.1%) | [4.181079, 4.413361] (-10.0%, -5.0%) |

### B-218 teleport phase trace

The static control sends a pose command at every step. Gazebo applies it as a free-group pose update. The plate reports zero speed in each control, and the payload stays at its starting x while the nominal footprint is fully supported. [Gazebo Sim 8.11.0 source](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2450)

The 0.6 m/s, μ = 0.5 run records the following checkpoints.

| Event | Sim time (s) | Plate travel (m) | Payload travel (m) | Payload z (m) | Payload vx (m/s) | Pitch (°) | Plate contact |
|---|---:|---:|---:|---:|---:|---:|---|
| Nominal footprint reaches trailing edge | 2.501 | 0.9006 | +0.000000 | 0.80000 | -1.164386e-18 | -5.898088e-17 | True |
| First vx below −0.01 m/s | 2.690 | 1.0140 | -0.000085 | 0.79998 | -0.01000167 | -0.04865339 | True |
| Payload drops below support height | 2.800 | 1.0800 | -0.011759 | 0.78973 | -0.225139 | -6.994899 | False |
| Payload approaches the ground | 3.178 | 1.3068 | -0.146230 | 0.10431 | -1.30419 | -87.91081 | False |
| Last constant-speed sample | 6.000 | 3.0000 | -0.248846 | 0.10000 | 1.106973e-06 | -89.99994 | False |

Backward motion develops as the payload tips over the moving edge, then continues through the fall and landing. The formal check uses maximum horizontal excursion during top support divided by plate travel. The complete-sweep excursion is informational.

Isaac's high-friction lag is short (friction-patch artifact). Its recording has no teleport lane.

<details>
<summary>Isaac-matched numeric deviations for B-218</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| half_length_m | 1.1 | 1.1 (+0.00%) | — |
| pairs[μ=0.2, v=0.18].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=0.18].commanded_velocity_mps | 0.18 | 0.18 (+0.00%) | 0.18 (+0.00%) |
| pairs[μ=0.2, v=0.18].lag_m | 0.006857007 | 0.006834067 (-0.33%) | 0.008667083 (+26.40%) |
| pairs[μ=0.2, v=0.18].plate_travel_m | 0.9 | 0.9 (+0.00%) | 0.9 (+0.00%) |
| pairs[μ=0.2, v=0.18].payload_travel_m | 0.893143 | 0.8931659 (+0.00%) | 0.8913329 (-0.20%) |
| pairs[μ=0.2, v=0.18].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7999712 (-0.00%) |
| pairs[μ=0.2, v=0.6].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=0.6].commanded_velocity_mps | 0.6 | 0.6 (+0.00%) | 0.6 (+0.00%) |
| pairs[μ=0.2, v=0.6].lag_m | 0.08731968 | 0.08724597 (-0.08%) | 0.08882512 (+1.72%) |
| pairs[μ=0.2, v=0.6].plate_travel_m | 3 | 3 (-0.00%) | 3 (-0.00%) |
| pairs[μ=0.2, v=0.6].payload_travel_m | 2.91268 | 2.912754 (+0.00%) | 2.911175 (-0.05%) |
| pairs[μ=0.2, v=0.6].payload_final_z_m | 0.8 | 0.7999115 (-0.01%) | 0.7999058 (-0.01%) |
| pairs[μ=0.2, v=1.2].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=1.2].commanded_velocity_mps | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) |
| pairs[μ=0.2, v=1.2].lag_m | 0.3609512 | 0.3606824 (-0.07%) | 0.3624868 (+0.43%) |
| pairs[μ=0.2, v=1.2].plate_travel_m | 6 | 6 (-0.00%) | 6 (-0.00%) |
| pairs[μ=0.2, v=1.2].payload_travel_m | 5.639049 | 5.639318 (+0.00%) | 5.637513 (-0.03%) |
| pairs[μ=0.2, v=1.2].payload_final_z_m | 0.8 | 0.7999112 (-0.01%) | 0.7997089 (-0.04%) |
| pairs[μ=0.2, v=1.8].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=1.8].commanded_velocity_mps | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) |
| pairs[μ=0.2, v=1.8].lag_m | 0.8239892 | 0.823354 (-0.08%) | 0.8276079 (+0.44%) |
| pairs[μ=0.2, v=1.8].plate_travel_m | 9 | 9 (-0.00%) | 9 (-0.00%) |
| pairs[μ=0.2, v=1.8].payload_travel_m | 8.176011 | 8.176646 (+0.01%) | 8.172392 (-0.04%) |
| pairs[μ=0.2, v=1.8].payload_final_z_m | 0.8000001 | 0.7999098 (-0.01%) | 0.7993668 (-0.08%) |
| pairs[μ=0.2, v=2.4].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=2.4].commanded_velocity_mps | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) |
| pairs[μ=0.2, v=2.4].lag_m | 11.25737 | 11.20397 (-0.47%) | 11.05813 (-1.77%) |
| pairs[μ=0.2, v=2.4].plate_travel_m | 12 | 12 (-0.00%) | 12 (-0.00%) |
| pairs[μ=0.2, v=2.4].payload_travel_m | 0.7426318 | 0.7960326 (+7.19%) | 0.9418666 (+26.83%) |
| pairs[μ=0.2, v=2.4].payload_final_z_m | 0.1 | 0.07885359 (-21.15%) | 0.09995269 (-0.05%) |
| pairs[μ=0.2, v=3].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=3].commanded_velocity_mps | 3 | 3 (+0.00%) | 3 (+0.00%) |
| pairs[μ=0.2, v=3].lag_m | 14.40826 | 14.33056 (-0.54%) | 14.58729 (+1.24%) |
| pairs[μ=0.2, v=3].plate_travel_m | 15 | 15 (-0.00%) | 15 (+0.00%) |
| pairs[μ=0.2, v=3].payload_travel_m | 0.591745 | 0.6694358 (+13.13%) | 0.4127127 (-30.25%) |
| pairs[μ=0.2, v=3].payload_final_z_m | 0.1 | 0.07566167 (-24.34%) | 0.09995269 (-0.05%) |
| pairs[μ=0.2, v=3.6].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=3.6].commanded_velocity_mps | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) |
| pairs[μ=0.2, v=3.6].lag_m | 17.51933 | 17.41259 (-0.61%) | 17.73837 (+1.25%) |
| pairs[μ=0.2, v=3.6].plate_travel_m | 18 | 18 (-0.00%) | 18 (+0.00%) |
| pairs[μ=0.2, v=3.6].payload_travel_m | 0.4806653 | 0.5874074 (+22.21%) | 0.2616312 (-45.57%) |
| pairs[μ=0.2, v=3.6].payload_final_z_m | 0.09999998 | 0.07923484 (-20.77%) | 0.09995269 (-0.05%) |
| pairs[μ=0.2, v=4.5].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=4.5].commanded_velocity_mps | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) |
| pairs[μ=0.2, v=4.5].lag_m | 22.07619 | 21.98648 (-0.41%) | 22.10001 (+0.11%) |
| pairs[μ=0.2, v=4.5].plate_travel_m | 22.5 | 22.5 (-0.00%) | 22.5 (+0.00%) |
| pairs[μ=0.2, v=4.5].payload_travel_m | 0.4238143 | 0.5135248 (+21.17%) | 0.3999902 (-5.62%) |
| pairs[μ=0.2, v=4.5].payload_final_z_m | 0.09999998 | 0.06536761 (-34.63%) | 0.09995269 (-0.05%) |
| pairs[μ=0.2, v=6].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=6].commanded_velocity_mps | 6 | 6 (+0.00%) | 6 (+0.00%) |
| pairs[μ=0.2, v=6].lag_m | 29.67109 | 29.62978 (-0.14%) | 29.8565 (+0.62%) |
| pairs[μ=0.2, v=6].plate_travel_m | 30 | 30 (-0.00%) | 30 (+0.00%) |
| pairs[μ=0.2, v=6].payload_travel_m | 0.3289071 | 0.3702239 (+12.56%) | 0.1435009 (-56.37%) |
| pairs[μ=0.2, v=6].payload_final_z_m | 0.1000001 | 0.06995283 (-30.05%) | 0.09995269 (-0.05%) |
| pairs[μ=0.2, v=12].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| pairs[μ=0.2, v=12].commanded_velocity_mps | 12 | 12 (+0.00%) | 12 (+0.00%) |
| pairs[μ=0.2, v=12].lag_m | 59.92197 | 59.91426 (-0.01%) | 59.63834 (-0.47%) |
| pairs[μ=0.2, v=12].plate_travel_m | 60 | 60 (-0.00%) | 60 (+0.00%) |
| pairs[μ=0.2, v=12].payload_travel_m | 0.07802925 | 0.08573613 (+9.88%) | 0.3616633 (+363.50%) |
| pairs[μ=0.2, v=12].payload_final_z_m | 0.09999998 | 0.05661971 (-43.38%) | 0.09995269 (-0.05%) |
| pairs[μ=0.5, v=0.18].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=0.18].commanded_velocity_mps | 0.18 | 0.18 (+0.00%) | 0.18 (+0.00%) |
| pairs[μ=0.5, v=0.18].lag_m | 0.002017817 | 0.00191364 (-5.16%) | 0.00250282 (+24.04%) |
| pairs[μ=0.5, v=0.18].plate_travel_m | 0.9 | 0.9 (+0.00%) | 0.9 (+0.00%) |
| pairs[μ=0.5, v=0.18].payload_travel_m | 0.8979822 | 0.8980864 (+0.01%) | 0.8974972 (-0.05%) |
| pairs[μ=0.5, v=0.18].payload_final_z_m | 0.8 | 0.7999115 (-0.01%) | 0.7999527 (-0.01%) |
| pairs[μ=0.5, v=0.6].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=0.6].commanded_velocity_mps | 0.6 | 0.6 (+0.00%) | 0.6 (+0.00%) |
| pairs[μ=0.5, v=0.6].lag_m | 0.03203394 | 0.03191357 (-0.38%) | 0.03206341 (+0.09%) |
| pairs[μ=0.5, v=0.6].plate_travel_m | 3 | 3 (-0.00%) | 3 (-0.00%) |
| pairs[μ=0.5, v=0.6].payload_travel_m | 2.967966 | 2.968086 (+0.00%) | 2.967937 (-0.00%) |
| pairs[μ=0.5, v=0.6].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7999527 (-0.01%) |
| pairs[μ=0.5, v=1.2].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=1.2].commanded_velocity_mps | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) |
| pairs[μ=0.5, v=1.2].lag_m | 0.1376059 | 0.1374556 (-0.11%) | 0.1390853 (+1.08%) |
| pairs[μ=0.5, v=1.2].plate_travel_m | 6 | 6 (-0.00%) | 6 (-0.00%) |
| pairs[μ=0.5, v=1.2].payload_travel_m | 5.862394 | 5.862544 (+0.00%) | 5.860915 (-0.03%) |
| pairs[μ=0.5, v=1.2].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7999527 (-0.01%) |
| pairs[μ=0.5, v=1.8].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=1.8].commanded_velocity_mps | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) |
| pairs[μ=0.5, v=1.8].lag_m | 0.3176215 | 0.3173 (-0.10%) | 0.3177988 (+0.06%) |
| pairs[μ=0.5, v=1.8].plate_travel_m | 9 | 9 (-0.00%) | 9 (-0.00%) |
| pairs[μ=0.5, v=1.8].payload_travel_m | 8.682379 | 8.6827 (+0.00%) | 8.682201 (-0.00%) |
| pairs[μ=0.5, v=1.8].payload_final_z_m | 0.8 | 0.7999113 (-0.01%) | 0.7999527 (-0.01%) |
| pairs[μ=0.5, v=2.4].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=2.4].commanded_velocity_mps | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) |
| pairs[μ=0.5, v=2.4].lag_m | 0.5723536 | 0.5719163 (-0.08%) | 0.5733545 (+0.17%) |
| pairs[μ=0.5, v=2.4].plate_travel_m | 12 | 12 (-0.00%) | 12 (-0.00%) |
| pairs[μ=0.5, v=2.4].payload_travel_m | 11.42765 | 11.42808 (+0.00%) | 11.42665 (-0.01%) |
| pairs[μ=0.5, v=2.4].payload_final_z_m | 0.8 | 0.7999107 (-0.01%) | 0.7999527 (-0.01%) |
| pairs[μ=0.5, v=3].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=3].commanded_velocity_mps | 3 | 3 (+0.00%) | 3 (+0.00%) |
| pairs[μ=0.5, v=3].lag_m | 0.9024356 | 0.9017059 (-0.08%) | 0.9031051 (+0.07%) |
| pairs[μ=0.5, v=3].plate_travel_m | 15 | 15 (-0.00%) | 15 (-0.00%) |
| pairs[μ=0.5, v=3].payload_travel_m | 14.09756 | 14.09829 (+0.01%) | 14.09689 (-0.00%) |
| pairs[μ=0.5, v=3].payload_final_z_m | 0.8000002 | 0.7999095 (-0.01%) | 0.7999526 (-0.01%) |
| pairs[μ=0.5, v=3.6].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=3.6].commanded_velocity_mps | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) |
| pairs[μ=0.5, v=3.6].lag_m | 16.72514 | 16.72065 (-0.03%) | 16.67827 (-0.28%) |
| pairs[μ=0.5, v=3.6].plate_travel_m | 18 | 18 (-0.00%) | 18 (+0.00%) |
| pairs[μ=0.5, v=3.6].payload_travel_m | 1.27486 | 1.27935 (+0.35%) | 1.321728 (+3.68%) |
| pairs[μ=0.5, v=3.6].payload_final_z_m | 0.1 | 0.08875441 (-11.25%) | 0.09995269 (-0.05%) |
| pairs[μ=0.5, v=4.5].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=4.5].commanded_velocity_mps | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) |
| pairs[μ=0.5, v=4.5].lag_m | 21.59737 | 21.57815 (-0.09%) | 21.8821 (+1.32%) |
| pairs[μ=0.5, v=4.5].plate_travel_m | 22.5 | 22.5 (-0.00%) | 22.5 (+0.00%) |
| pairs[μ=0.5, v=4.5].payload_travel_m | 0.9026263 | 0.9218512 (+2.13%) | 0.6178984 (-31.54%) |
| pairs[μ=0.5, v=4.5].payload_final_z_m | 0.1 | 0.08483708 (-15.16%) | 0.09995269 (-0.05%) |
| pairs[μ=0.5, v=6].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=6].commanded_velocity_mps | 6 | 6 (+0.00%) | 6 (+0.00%) |
| pairs[μ=0.5, v=6].lag_m | 29.41901 | 29.3843 (-0.12%) | 29.08001 (-1.15%) |
| pairs[μ=0.5, v=6].plate_travel_m | 30 | 30 (-0.00%) | 30 (+0.00%) |
| pairs[μ=0.5, v=6].payload_travel_m | 0.5809945 | 0.6156956 (+5.97%) | 0.9199881 (+58.35%) |
| pairs[μ=0.5, v=6].payload_final_z_m | 0.1 | 0.08964822 (-10.35%) | 0.09995269 (-0.05%) |
| pairs[μ=0.5, v=12].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| pairs[μ=0.5, v=12].commanded_velocity_mps | 12 | 12 (+0.00%) | 12 (+0.00%) |
| pairs[μ=0.5, v=12].lag_m | 59.66271 | 59.59237 (-0.12%) | 57.15879 (-4.20%) |
| pairs[μ=0.5, v=12].plate_travel_m | 60 | 60 (-0.00%) | 60 (+0.00%) |
| pairs[μ=0.5, v=12].payload_travel_m | 0.3372927 | 0.4076304 (+20.85%) | 2.841209 (+742.36%) |
| pairs[μ=0.5, v=12].payload_final_z_m | 0.09999999 | 0.08548673 (-14.51%) | 0.09995269 (-0.05%) |
| pairs[μ=1, v=0.18].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=0.18].commanded_velocity_mps | 0.18 | 0.18 (+0.00%) | 0.18 (+0.00%) |
| pairs[μ=1, v=0.18].lag_m | 0.0002836165 | 0.0002750105 (-3.03%) | 0.000420458 (+48.25%) |
| pairs[μ=1, v=0.18].plate_travel_m | 0.9 | 0.9 (+0.00%) | 0.9 (+0.00%) |
| pairs[μ=1, v=0.18].payload_travel_m | 0.8997164 | 0.899725 (+0.00%) | 0.8995795 (-0.02%) |
| pairs[μ=1, v=0.18].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7997241 (-0.03%) |
| pairs[μ=1, v=0.6].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=0.6].commanded_velocity_mps | 0.6 | 0.6 (+0.00%) | 0.6 (+0.00%) |
| pairs[μ=1, v=0.6].lag_m | 0.01279904 | 0.01365911 (+6.72%) | 0.01412291 (+10.34%) |
| pairs[μ=1, v=0.6].plate_travel_m | 3 | 3 (-0.00%) | 3 (-0.00%) |
| pairs[μ=1, v=0.6].payload_travel_m | 2.987201 | 2.986341 (-0.03%) | 2.985877 (-0.04%) |
| pairs[μ=1, v=0.6].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7997243 (-0.03%) |
| pairs[μ=1, v=1.2].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=1.2].commanded_velocity_mps | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) |
| pairs[μ=1, v=1.2].lag_m | 0.06220122 | 0.06382715 (+2.61%) | 0.06053998 (-2.67%) |
| pairs[μ=1, v=1.2].plate_travel_m | 6 | 6 (-0.00%) | 6 (-0.00%) |
| pairs[μ=1, v=1.2].payload_travel_m | 5.937799 | 5.936173 (-0.03%) | 5.93946 (+0.03%) |
| pairs[μ=1, v=1.2].payload_final_z_m | 0.8 | 0.7999115 (-0.01%) | 0.7997241 (-0.03%) |
| pairs[μ=1, v=1.8].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=1.8].commanded_velocity_mps | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) |
| pairs[μ=1, v=1.8].lag_m | 0.1469152 | 0.150651 (+2.54%) | 0.1367269 (-6.93%) |
| pairs[μ=1, v=1.8].plate_travel_m | 9 | 9 (-0.00%) | 9 (-0.00%) |
| pairs[μ=1, v=1.8].payload_travel_m | 8.853085 | 8.849349 (-0.04%) | 8.863273 (+0.12%) |
| pairs[μ=1, v=1.8].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7997231 (-0.03%) |
| pairs[μ=1, v=2.4].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=2.4].commanded_velocity_mps | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) |
| pairs[μ=1, v=2.4].lag_m | 0.2651536 | 0.2749114 (+3.68%) | 0.2636176 (-0.58%) |
| pairs[μ=1, v=2.4].plate_travel_m | 12 | 12 (-0.00%) | 12 (-0.00%) |
| pairs[μ=1, v=2.4].payload_travel_m | 11.73485 | 11.72509 (-0.08%) | 11.73638 (+0.01%) |
| pairs[μ=1, v=2.4].payload_final_z_m | 0.8 | 0.7999113 (-0.01%) | 0.799724 (-0.03%) |
| pairs[μ=1, v=3].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=3].commanded_velocity_mps | 3 | 3 (+0.00%) | 3 (+0.00%) |
| pairs[μ=1, v=3].lag_m | 0.4119184 | 0.4362304 (+5.90%) | 0.4070217 (-1.19%) |
| pairs[μ=1, v=3].plate_travel_m | 15 | 15 (-0.00%) | 15 (-0.00%) |
| pairs[μ=1, v=3].payload_travel_m | 14.58808 | 14.56377 (-0.17%) | 14.59298 (+0.03%) |
| pairs[μ=1, v=3].payload_final_z_m | 0.7999998 | 0.7999111 (-0.01%) | 0.7997241 (-0.03%) |
| pairs[μ=1, v=3.6].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=3.6].commanded_velocity_mps | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) |
| pairs[μ=1, v=3.6].lag_m | 0.5793559 | 0.6346011 (+9.54%) | 0.6136498 (+5.92%) |
| pairs[μ=1, v=3.6].plate_travel_m | 18 | 18 (-0.00%) | 18 (-0.00%) |
| pairs[μ=1, v=3.6].payload_travel_m | 17.42064 | 17.3654 (-0.32%) | 17.38635 (-0.20%) |
| pairs[μ=1, v=3.6].payload_final_z_m | 0.8 | 0.7999105 (-0.01%) | 0.799724 (-0.03%) |
| pairs[μ=1, v=4.5].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=4.5].commanded_velocity_mps | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) |
| pairs[μ=1, v=4.5].lag_m | 19.92897 | 19.54383 (-1.93%) | 20.3315 (+2.02%) |
| pairs[μ=1, v=4.5].plate_travel_m | 22.5 | 22.5 (-0.00%) | 22.5 (+0.00%) |
| pairs[μ=1, v=4.5].payload_travel_m | 2.571031 | 2.956169 (+14.98%) | 2.168496 (-15.66%) |
| pairs[μ=1, v=4.5].payload_final_z_m | 0.09999996 | 0.06541316 (-34.59%) | 0.09972417 (-0.28%) |
| pairs[μ=1, v=6].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=6].commanded_velocity_mps | 6 | 6 (+0.00%) | 6 (+0.00%) |
| pairs[μ=1, v=6].lag_m | 28.74064 | 28.64974 (-0.32%) | 27.40331 (-4.65%) |
| pairs[μ=1, v=6].plate_travel_m | 30 | 30 (-0.00%) | 30 (+0.00%) |
| pairs[μ=1, v=6].payload_travel_m | 1.259359 | 1.35026 (+7.22%) | 2.596694 (+106.19%) |
| pairs[μ=1, v=6].payload_final_z_m | 0.09999998 | 0.09513457 (-4.87%) | 0.09972417 (-0.28%) |
| pairs[μ=1, v=12].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| pairs[μ=1, v=12].commanded_velocity_mps | 12 | 12 (+0.00%) | 12 (+0.00%) |
| pairs[μ=1, v=12].lag_m | 59.50233 | 59.34182 (-0.27%) | 51.50697 (-13.44%) |
| pairs[μ=1, v=12].plate_travel_m | 60 | 60 (-0.00%) | 60 (+0.00%) |
| pairs[μ=1, v=12].payload_travel_m | 0.4976715 | 0.658177 (+32.25%) | 8.493028 (+1606.55%) |
| pairs[μ=1, v=12].payload_final_z_m | 0.1 | 0.0908922 (-9.11%) | 0.09972417 (-0.28%) |
| thresholds[0.2].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) |
| thresholds[0.2].carried_max_v | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) |
| thresholds[0.2].failed_min_v | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) |
| thresholds[0.5].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) |
| thresholds[0.5].carried_max_v | 3 | 3 (+0.00%) | 3 (+0.00%) |
| thresholds[0.5].failed_min_v | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) |
| thresholds[1].mu | 1 | 1 (+0.00%) | 1 (+0.00%) |
| thresholds[1].carried_max_v | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) |
| thresholds[1].failed_min_v | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) |

</details>

## B-220 · L2 push

Geometric push 1.2 ±0.02 m, peak speed 0.36–0.48 m/s, final height 0.15 ±0.005 m.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `b78b2d7d5f9d07f3712f52db0dd24bc7c4c580a7`, image `cyc/gazebo:test`, 2026-12-08T00:35:13.198244+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:38.124406+00:00.

[Gazebo result](../test/results/B-220.json)
[Isaac recording](../test/isaac_ref/B-220-push.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/B-220.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| teleport_plate_error | 1e-06 · strict upper bound | 6.000596e-08 (Δ -9.4e-07) ✓ | 0 (Δ -1e-06) ✓ | 0 (Δ -1e-06) ✓ |
| teleport_contact_frames | 0 · strict lower bound | 182 (Δ +182) ✓ | 1001 (Δ +1001) ✓ | 3034 (Δ +3034) ✓ |
| teleport_cube_height | [0.145, 0.155] · inclusive interval | 0.1500006 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| teleport_displacement | [1.18, 1.22] · inclusive interval | 1.193331 (Δ to band +0) ✓ | — | — |
| teleport_peak_speed | [0.36, 0.48] · inclusive interval | 0.4000802 (Δ to band +0) ✓ | — | — |
| velocity_plate_error | 1e-06 · strict upper bound | — | 4.049185e-10 (Δ -9.996e-07) ✓ | 4.518441e-10 (Δ -9.995e-07) ✓ |
| velocity_contact_frames | 0 · strict lower bound | — | 3001 (Δ +3001) ✓ | 1542 (Δ +1542) ✓ |
| velocity_cube_height | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| velocity_displacement | [1.18, 1.22] · inclusive interval | — | 1.21611 (Δ to band +0) ✓ | 1.215916 (Δ to band +0) ✓ |
| velocity_peak_speed | [0.36, 0.48] · inclusive interval | — | 0.4 (Δ to band +0) ✓ | 0.4580709 (Δ to band +0) ✓ |
| plate_lock_error | 1e-06 · strict upper bound | — | 3.825495e-12 (Δ -1e-06) ✓ | — |
| plate_angle_error | 0.0001 · strict upper bound | — | 3.4349e-08 (Δ -9.997e-05) ✓ | — |
| plate_fixed_axes | 0 · rel 0 | — | — | 0 (Δ +0) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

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


<details>
<summary>Isaac-matched numeric deviations for B-220</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| lanes[teleport].plate_max_pos_error_m | 6.000596e-08 | 0 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].plate_max_pos_error_during_contact_m | 6.000596e-08 | 0 (-100.00%) | 0 (-100.00%) |
| lanes[teleport].contact_frames | 182 | 61 (-66.48%) | 182 (+0.00%) |
| lanes[teleport].cube.displacement_m | 1.193331 | 1.651874e-05 (-100.00%) | 1.125157 (-5.71%) |
| lanes[teleport].cube.peak_speed_mps | 0.4000802 | 0.1635 (-59.13%) | 0.4883471 (+22.06%) |
| lanes[teleport].cube.final_z_m | 0.1500006 | 0.1499109 (-0.06%) | 0.1481271 (-1.25%) |

</details>

## C-221 · L2 weld

Rigid tree and loop attachment, with spring give mg/k as a control.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `62ed4d5610a61d5f4894637f467d36b28b7264ef`, image `cyc/gazebo:test`, 2026-12-08T01:04:02.138471+00:00.
MuJoCo mujoco 3.12.0, revision `ec9b4606b63311a3682362987173f606c2e521e4`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:58:19.713665+00:00.

[Gazebo result](../test/results/C-221.json)
[Isaac recording](../test/isaac_ref/C-221-seam.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/C-221.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| stable_0 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_0 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | 0 (Δ -0.001) ✓ | — |
| loop_follow_0 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| stable_1 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_1 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | 0 (Δ -0.001) ✓ | — |
| loop_follow_1 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| stable_2 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_2 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | 0 (Δ -0.001) ✓ | — |
| loop_follow_2 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| stable_3 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_3 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | 0 (Δ -0.001) ✓ | — |
| loop_follow_3 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| loop_mass_independence_impulse | 1e-06 · strict upper bound | 2.384186e-08 (Δ -9.762e-07) ✓ | 0 (Δ -1e-06) ✓ | — |
| tree | None · Articulation variant failed in the backend | N/A (Articulation variant failed in the backend) | — | — |
| spring_control | None · No spring control recorded | N/A (No spring control recorded) | — | — |
| stable_4 | True · required | — | True ✓ | True ✓ |
| tree_static_4 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_4 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_4 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_5 | True · required | — | True ✓ | True ✓ |
| tree_static_5 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_5 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_5 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_6 | True · required | — | True ✓ | True ✓ |
| tree_static_6 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_6 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_6 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_7 | True · required | — | True ✓ | True ✓ |
| tree_static_7 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_7 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_7 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_8 | True · required | — | True ✓ | True ✓ |
| spring_8 | 0.000981 · rel 0.05 | — | 0.0009807643 (Δ -0.02403%) ✓ | — |
| stable_9 | True · required | — | True ✓ | True ✓ |
| spring_9 | 0.00981 · rel 0.05 | — | 0.009809209 (Δ -0.008062%) ✓ | — |
| stable_10 | True · required | — | True ✓ | True ✓ |
| spring_10 | 0.0981 · rel 0.05 | — | 0.09809718 (Δ -0.002874%) ✓ | — |
| stable_11 | True · required | — | True ✓ | True ✓ |
| loop_static_11 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 0.0003682573 (Δ -0.0006317) ✓ |
| loop_follow_11 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_12 | True · required | — | True ✓ | True ✓ |
| loop_static_12 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 0.0003697498 (Δ -0.0006303) ✓ |
| loop_follow_12 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1.000001 (Δ to band +0) ✓ |
| stable_13 | True · required | — | True ✓ | True ✓ |
| loop_static_13 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 0.0003679867 (Δ -0.000632) ✓ |
| loop_follow_13 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_14 | True · required | — | True ✓ | True ✓ |
| loop_static_14 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 0.000368011 (Δ -0.000632) ✓ |
| loop_follow_14 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_15 | True · required | — | True ✓ | True ✓ |
| tree_static_15 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_motion_15 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_follow_15 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_16 | True · required | — | True ✓ | True ✓ |
| tree_static_16 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_motion_16 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_follow_16 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_17 | True · required | — | True ✓ | True ✓ |
| tree_static_17 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_motion_17 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_follow_17 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_18 | True · required | — | True ✓ | True ✓ |
| tree_static_18 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_motion_18 | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| tree_follow_18 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_19 | True · required | — | True ✓ | True ✓ |
| spring_19 | 0.000981 · rel 0.05 | — | 0.0009807643 (Δ -0.02403%) ✓ | — |
| stable_20 | True · required | — | True ✓ | True ✓ |
| spring_20 | 0.00981 · rel 0.05 | — | 0.009809209 (Δ -0.008062%) ✓ | — |
| stable_21 | True · required | — | True ✓ | True ✓ |
| spring_21 | 0.0981 · rel 0.05 | — | 0.09809718 (Δ -0.002874%) ✓ | — |
| loop_mass_independence_ramp | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
| spring_monotonic_impulse | True · required | — | True ✓ | — |
| spring_monotonic_ramp | True · required | — | True ✓ | — |
| tree_static_0 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_0 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_0 | [0.9999, 1.0001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| tree_static_1 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_1 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_1 | [0.9999, 1.0001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| tree_static_2 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_2 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_2 | [0.9999, 1.0001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| tree_static_3 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_3 | 1e-06 · strict upper bound | — | — | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_3 | [0.9999, 1.0001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_8 | 0.001 · strict upper bound | — | — | 0.0003697498 (Δ -0.0006303) ✓ |
| loop_follow_8 | [0.999, 1.001] · inclusive interval | — | — | 1.000001 (Δ to band +0) ✓ |
| loop_static_9 | 0.001 · strict upper bound | — | — | 0.0003679867 (Δ -0.000632) ✓ |
| loop_follow_9 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_10 | 0.001 · strict upper bound | — | — | 0.000368011 (Δ -0.000632) ✓ |
| loop_follow_10 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_15 | 0.001 · strict upper bound | — | — | 0.0003682573 (Δ -0.0006317) ✓ |
| loop_follow_15 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_16 | 0.001 · strict upper bound | — | — | 4.052512e-07 (Δ -0.0009996) ✓ |
| loop_follow_16 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_17 | 0.001 · strict upper bound | — | — | 4.007875e-07 (Δ -0.0009996) ✓ |
| loop_follow_17 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_18 | 0.001 · strict upper bound | — | — | 4.003768e-07 (Δ -0.0009996) ✓ |
| loop_follow_18 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_19 | 0.001 · strict upper bound | — | — | 4.006924e-07 (Δ -0.0009996) ✓ |
| loop_follow_19 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_20 | 0.001 · strict upper bound | — | — | 4.052512e-07 (Δ -0.0009996) ✓ |
| loop_follow_20 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| loop_static_21 | 0.001 · strict upper bound | — | — | 4.007875e-07 (Δ -0.0009996) ✓ |
| loop_follow_21 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| stable_22 | True · required | — | — | True ✓ |
| loop_static_22 | 0.001 · strict upper bound | — | — | 4.003768e-07 (Δ -0.0009996) ✓ |
| loop_follow_22 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| stable_23 | True · required | — | — | True ✓ |
| loop_static_23 | 0.001 · strict upper bound | — | — | 4.006924e-07 (Δ -0.0009996) ✓ |
| loop_follow_23 | [0.999, 1.001] · inclusive interval | — | — | 1 (Δ to band +0) ✓ |
| stable_24 | True · required | — | — | True ✓ |
| spring_24 | 0.000981 · rel 0.05 | — | — | 0.000981 (Δ +9.77e-13%) ✓ |
| stable_25 | True · required | — | — | True ✓ |
| spring_25 | 0.00981 · rel 0.05 | — | — | 0.00981 (Δ +2.753e-12%) ✓ |
| stable_26 | True · required | — | — | True ✓ |
| spring_26 | 0.0981 · rel 0.05 | — | — | 0.09809093 (Δ -0.009241%) ✓ |
| stable_27 | True · required | — | — | True ✓ |
| spring_27 | 0.000981 · rel 0.05 | — | — | 0.000981 (Δ +9.77e-13%) ✓ |
| stable_28 | True · required | — | — | True ✓ |
| spring_28 | 0.00981 · rel 0.05 | — | — | 0.00981 (Δ +2.753e-12%) ✓ |
| stable_29 | True · required | — | — | True ✓ |
| spring_29 | 0.0981 · rel 0.05 | — | — | 0.09809093 (Δ -0.009241%) ✓ |
| loop_mass_independence_default | 2 · upper bound | — | — | 1.006876 (Δ -0.9931) ✓ |
| loop_mass_independence_default_ramp | 2 · upper bound | — | — | 1.006876 (Δ -0.9931) ✓ |
| loop_mass_independence_stiff | 1e-06 · strict upper bound | — | — | 4.05078e-07 (Δ -5.949e-07) ✓ |
| loop_mass_independence_stiff_ramp | 1e-06 · strict upper bound | — | — | 4.05078e-07 (Δ -5.949e-07) ✓ |
| spring_monotonic_default | True · required | — | — | True ✓ |
| spring_monotonic_default_ramp | True · required | — | — | True ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

Isaac's static give is at its float32 read-back floor. Gazebo measures its fixed-link tree, detachable weld and compliant spring seam.

<details>
<summary>Isaac-matched numeric deviations for C-221</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| lanes[1].mass_kg | 1 | 1 (+0.00%) | 1 (+0.00%) |
| lanes[1].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006747496 (+2830004.88%) |
| lanes[1].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.0006773057 (+2840725.99%) |
| lanes[1].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681228 (+189963.26%) |
| lanes[1].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) |
| lanes[1].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.279635e-05 (+25847.74%) |
| lanes[10].mass_kg | 10 | 10 (+0.00%) | 10 (+0.00%) |
| lanes[10].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006751063 (+2831501.27%) |
| lanes[10].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.0006752383 (+2832054.74%) |
| lanes[10].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681395 (+190009.85%) |
| lanes[10].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) |
| lanes[10].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.259288e-05 (+25790.85%) |
| lanes[100].mass_kg | 100 | 100 (+0.00%) | 100 (+0.00%) |
| lanes[100].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006750699 (+2831348.40%) |
| lanes[100].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.000675092 (+2831441.28%) |
| lanes[100].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681393 (+190009.30%) |
| lanes[100].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) |
| lanes[100].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.261366e-05 (+25796.66%) |
| lanes[1000].mass_kg | 1000 | 1000 (+0.00%) | 1000 (+0.00%) |
| lanes[1000].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006754036 (+2832748.20%) |
| lanes[1000].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.000675406 (+2832757.89%) |
| lanes[1000].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681698 (+190094.40%) |
| lanes[1000].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) |
| lanes[1000].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.242351e-05 (+25743.49%) |

</details>

## C-229 · L2 base and arm

Jointed arm follows and matches the driven-pendulum ODE. The unjointed arm stays.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `62ed4d5610a61d5f4894637f467d36b28b7264ef`, image `cyc/gazebo:test`, 2026-12-08T01:04:05.557721+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:56:51.273791+00:00.

[Gazebo result](../test/results/C-229.json)
[Isaac recording](../test/isaac_ref/C-229-basecarry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/C-229.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| follow_0 | [0.9999, 1.0001] · inclusive interval | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| ride_0 | 1e-05 · strict upper bound | 7.292039e-07 (Δ -9.271e-06) ✓ | 7.989588e-07 (Δ -9.201e-06) ✓ | 0 (Δ -1e-05) ✓ |
| residual_0 | 0.0001 · strict upper bound | 2.060003e-06 (Δ -9.794e-05) ✓ | 9.552226e-23 (Δ -0.0001) ✓ | 5.255572e-26 (Δ -0.0001) ✓ |
| stable_0 | True · required | True ✓ | True ✓ | True ✓ |
| peak_0 | 0.001587541 · rel 0.1 | N/A (Absolute Isaac peak unexplained) | 0.001587539 (Δ -0.0001257%) ✓ | 0.001587544 (Δ +0.0002178%) ✓ |
| follow_1 | [0.9999, 1.0001] · inclusive interval | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| ride_1 | 1e-05 · strict upper bound | 1.432436e-06 (Δ -8.568e-06) ✓ | 7.929789e-07 (Δ -9.207e-06) ✓ | 0 (Δ -1e-05) ✓ |
| residual_1 | 0.0001 · strict upper bound | 4.769853e-06 (Δ -9.523e-05) ✓ | 2.388041e-22 (Δ -0.0001) ✓ | 1.357221e-25 (Δ -0.0001) ✓ |
| stable_1 | True · required | True ✓ | True ✓ | True ✓ |
| peak_1 | 0.003968852 · rel 0.1 | N/A (Absolute Isaac peak unexplained) | 0.003968821 (Δ -0.0007856%) ✓ | 0.003968835 (Δ -0.0004416%) ✓ |
| follow_2 | [0.9999, 1.0001] · inclusive interval | 1 (Δ to band +0) ✓ | 1.000001 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| ride_2 | 1e-05 · strict upper bound | 7.884736e-07 (Δ -9.212e-06) ✓ | 7.656703e-07 (Δ -9.234e-06) ✓ | 0 (Δ -1e-05) ✓ |
| residual_2 | 0.0001 · strict upper bound | 6.162441e-07 (Δ -9.938e-05) ✓ | 3.236986e-57 (Δ -0.0001) ✓ | 1.012059e-68 (Δ -0.0001) ✓ |
| stable_2 | True · required | True ✓ | True ✓ | True ✓ |
| peak_2 | 0.0001598745 · rel 0.1 | N/A (Absolute Isaac peak unexplained) | 0.0001598745 (Δ -1.278e-06%) ✓ | 0.0001599499 (Δ +0.04712%) ✓ |
| follow_3 | [0.9999, 1.0001] · inclusive interval | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| ride_3 | 1e-05 · strict upper bound | 1.819067e-06 (Δ -8.181e-06) ✓ | 7.924921e-07 (Δ -9.208e-06) ✓ | 0 (Δ -1e-05) ✓ |
| residual_3 | 0.0001 · strict upper bound | 2.198674e-06 (Δ -9.78e-05) ✓ | 8.092465e-57 (Δ -0.0001) ✓ | 2.528695e-68 (Δ -0.0001) ✓ |
| stable_3 | True · required | True ✓ | True ✓ | True ✓ |
| peak_3 | 0.0003996863 · rel 0.1 | N/A (Absolute Isaac peak unexplained) | 0.0003996863 (Δ -7.985e-06%) ✓ | 0.0003998746 (Δ +0.04711%) ✓ |
| acceleration_ratio_0 | [2.4, 2.6] · inclusive interval | 2.499714 (Δ to band +0) ✓ | 2.499984 (Δ to band +0) ✓ | 2.499984 (Δ to band +0) ✓ |
| acceleration_ratio_1 | [2.4, 2.6] · inclusive interval | 2.499962 (Δ to band +0) ✓ | 2.5 (Δ to band +0) ✓ | 2.5 (Δ to band +0) ✓ |
| independent_follow | 0.01 · strict upper bound | 7.754818e-25 (Δ -0.01) ✓ | 0 (Δ -0.01) ✓ | 0 (Δ -0.01) ✓ |
| nested_freejoint_rejected | True · required | — | — | True ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

Isaac's absolute joint-angle peaks are unexplained. The [6.0.1 unjointed trace](../test/isaac_ref/C-229-hierarchy-6.0.1.json) provides the hierarchy reference.

<details>
<summary>Isaac-matched numeric deviations for C-229</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo explicit PD diverged. DART/ODE collision AABB overflow (aabbBound assertion).
Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| revolute[K=57295.78, a=2].K | 57295.78 | 57295.78 (+0.00%) | — | 57295.78 (+0.00%) |
| revolute[K=57295.78, a=2].D | 2049.876 | 2049.876 (+0.00%) | — | 2049.876 (+0.00%) |
| revolute[K=57295.78, a=2].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) |
| revolute[K=57295.78, a=2].accel | 2 | 2 (+0.00%) | — | 2 (+0.00%) |
| revolute[K=57295.78, a=2].base_travel_m | 1 | 1 (-0.00%) | — | 1 (+0.00%) |
| revolute[K=57295.78, a=2].arm_travel_m | 1 | 1 (-0.00%) | — | 1 (-0.00%) |
| revolute[K=57295.78, a=2].follow_ratio | 1 | 1 (-0.00%) | — | 1 (-0.00%) |
| revolute[K=57295.78, a=2].ride_error_max_m | 7.292039e-07 | 6.469887e-07 (-11.27%) | — | 0 (-100.00%) |
| revolute[K=57295.78, a=2].peak_dev_accel_rad | 0.008785904 | 0.01285872 (+46.36%) | — | 2.792144e-05 (-99.68%) |
| revolute[K=57295.78, a=2].peak_dev_decel_rad | 0.008786424 | 0.01285759 (+46.33%) | — | 2.792144e-05 (-99.68%) |
| revolute[K=57295.78, a=2].residual_rad | 2.060003e-06 | 1.903677e-06 (-7.59%) | — | 8.163565e-22 (-100.00%) |
| revolute[K=57295.78, a=5].K | 57295.78 | 57295.78 (+0.00%) | — | 57295.78 (+0.00%) |
| revolute[K=57295.78, a=5].D | 2049.876 | 2049.876 (+0.00%) | — | 2049.876 (+0.00%) |
| revolute[K=57295.78, a=5].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) |
| revolute[K=57295.78, a=5].accel | 5 | 5 (+0.00%) | — | 5 (+0.00%) |
| revolute[K=57295.78, a=5].base_travel_m | 2.5 | 2.5 (-0.00%) | — | 2.5 (+0.00%) |
| revolute[K=57295.78, a=5].arm_travel_m | 2.500001 | 2.5 (-0.00%) | — | 2.5 (-0.00%) |
| revolute[K=57295.78, a=5].follow_ratio | 1 | 1 (-0.00%) | — | 1 (-0.00%) |
| revolute[K=57295.78, a=5].ride_error_max_m | 1.432436e-06 | 7.90206e-07 (-44.83%) | — | 0 (-100.00%) |
| revolute[K=57295.78, a=5].peak_dev_accel_rad | 0.02196233 | 0.03210301 (+46.17%) | — | 6.980361e-05 (-99.68%) |
| revolute[K=57295.78, a=5].peak_dev_decel_rad | 0.02196355 | 0.03210018 (+46.15%) | — | 6.980361e-05 (-99.68%) |
| revolute[K=57295.78, a=5].residual_rad | 4.769853e-06 | 4.749386e-06 (-0.43%) | — | 2.040556e-21 (-100.00%) |
| revolute[K=572957.8, a=2].K | 572957.8 | 572957.8 (+0.00%) | — | 572957.8 (+0.00%) |
| revolute[K=572957.8, a=2].D | 6482.277 | 6482.277 (+0.00%) | — | 6482.277 (+0.00%) |
| revolute[K=572957.8, a=2].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) |
| revolute[K=572957.8, a=2].accel | 2 | 2 (+0.00%) | — | 2 (+0.00%) |
| revolute[K=572957.8, a=2].base_travel_m | 1 | 1 (-0.00%) | — | 1 (+0.00%) |
| revolute[K=572957.8, a=2].arm_travel_m | 1 | 0.9999998 (-0.00%) | — | 1 (+0.00%) |
| revolute[K=572957.8, a=2].follow_ratio | 1 | 0.9999998 (-0.00%) | — | 1 (+0.00%) |
| revolute[K=572957.8, a=2].ride_error_max_m | 7.884736e-07 | 6.91673e-07 (-12.28%) | — | 0 (-100.00%) |
| revolute[K=572957.8, a=2].peak_dev_accel_rad | 0.00351599 | 0.007610535 (+116.45%) | — | 4.101127e-06 (-99.88%) |
| revolute[K=572957.8, a=2].peak_dev_decel_rad | 0.00351431 | 0.007611079 (+116.57%) | — | 4.101127e-06 (-99.88%) |
| revolute[K=572957.8, a=2].residual_rad | 6.162441e-07 | 6.272586e-07 (+1.79%) | — | 1.428547e-26 (-100.00%) |
| revolute[K=572957.8, a=5].K | 572957.8 | 572957.8 (+0.00%) | — | 572957.8 (+0.00%) |
| revolute[K=572957.8, a=5].D | 6482.277 | 6482.277 (+0.00%) | — | 6482.277 (+0.00%) |
| revolute[K=572957.8, a=5].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) |
| revolute[K=572957.8, a=5].accel | 5 | 5 (+0.00%) | — | 5 (+0.00%) |
| revolute[K=572957.8, a=5].base_travel_m | 2.5 | 2.5 (-0.00%) | — | 2.5 (+0.00%) |
| revolute[K=572957.8, a=5].arm_travel_m | 2.500001 | 2.5 (-0.00%) | — | 2.5 (-0.00%) |
| revolute[K=572957.8, a=5].follow_ratio | 1 | 0.9999999 (-0.00%) | — | 1 (-0.00%) |
| revolute[K=572957.8, a=5].ride_error_max_m | 1.819067e-06 | 7.855257e-07 (-56.82%) | — | 0 (-100.00%) |
| revolute[K=572957.8, a=5].peak_dev_accel_rad | 0.008789844 | 0.0190169 (+116.35%) | — | 1.025282e-05 (-99.88%) |
| revolute[K=572957.8, a=5].peak_dev_decel_rad | 0.008785798 | 0.01901824 (+116.47%) | — | 1.025282e-05 (-99.88%) |
| revolute[K=572957.8, a=5].residual_rad | 2.198674e-06 | 1.567567e-06 (-28.70%) | — | 3.571288e-26 (-100.00%) |
| accel_monotonic[0].peak_ratio | 2.499714 | 2.496595 (-0.12%) | — | — |
| accel_monotonic[1].peak_ratio | 2.499962 | 2.498758 (-0.05%) | — | — |
| hierarchy.lanes[physics].follow_ratio | -7.754818e-25 | 0 (+100.00%) | — | 0 (+100.00%) |
| hierarchy.lanes[physics].base_travel_m | 2.5 | 2.5 (-0.00%) | — | 2.5 (+0.00%) |
| hierarchy.lanes[physics].arm_travel_m | -1.938705e-24 | 0 (+100.00%) | — | 0 (+100.00%) |

</details>

## D1 · L2.5 push

Following lag 2v√(m/k), contact back-off F/k, cube travel 1.2 m.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `02044fa20b5664854ab267511abb59328e75cdcf`, image `cyc/gazebo:test`, 2026-12-08T01:04:56.855335+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:57:07.383106+00:00.

[Gazebo result](../test/results/D1.json)
[Isaac recording](../test/isaac_ref/D1-l25-push.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/D1.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| control_lag_0 | 8 · rel 0.03 | 3.887446 (Δ -51.41%) ✗ | 8 (Δ +1.756e-11%) ✓ | 8 (Δ +1.599e-11%) ✓ |
| cube_travel_0 | [1.18, 1.22] · inclusive interval | 1.207127 (Δ to band +0) ✓ | 1.208346 (Δ to band +0) ✓ | 1.209037 (Δ to band +0) ✓ |
| cube_height_0 | [0.145, 0.155] · inclusive interval | 0.15 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_0 | [0.416925, 0.564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.4904934 (Δ to band +0) ✓ | 0.5456279 (Δ to band +0) ✓ |
| control_lag_1 | 0.001 · strict upper bound | 2.397858 (Δ -5.216%) ✗ | 1.391266e-12 (Δ -0.001) ✓ | 2.529822 (Δ +7.425e-11%) ✓ |
| cube_travel_1 | [1.18, 1.22] · inclusive interval | 1.200133 (Δ to band +0) ✓ | 1.21562 (Δ to band +0) ✓ | 1.214115 (Δ to band +0) ✓ |
| cube_height_1 | [0.145, 0.155] · inclusive interval | 0.15 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_1 | [0.416925, 0.564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.4904751 (Δ to band +0) ✓ | 0.05309409 (Δ to band +0) ✓ |
| control_lag_2 | 2.529822 · rel 0.03 | 0.7999196 (Δ -0.01005%) ✓ | 2.529817 (Δ -0.0002207%) ✓ | 0.8 (Δ -1.719e-10%) ✓ |
| cube_travel_2 | [1.18, 1.22] · inclusive interval | 1.199998 (Δ to band +0) ✓ | 1.213781 (Δ to band +0) ✓ | 1.2151 (Δ to band +0) ✓ |
| cube_height_2 | [0.145, 0.155] · inclusive interval | 0.1499999 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_2 | [0.0416925, 0.0564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.04904826 (Δ to band +0) ✓ | 0.005245314 (Δ to band +0) ✓ |
| control_lag_3 | 0.001 · strict upper bound | 0.2531401 (Δ +0.06242%) ✓ | 5.569037e-06 (Δ -0.0009944) ✓ | 0.2529822 (Δ -6.697e-10%) ✓ |
| cube_travel_3 | [1.18, 1.22] · inclusive interval | 1.2004 (Δ to band +0) ✓ | 1.216242 (Δ to band +0) ✓ | 1.217293 (Δ to band +0) ✓ |
| cube_height_3 | [0.145, 0.155] · inclusive interval | 0.1499996 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_3 | [0.0416925, 0.0564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.04904826 (Δ to band +0) ✓ | 0.0006074156 (Δ to band +0) ✓ |
| control_lag_4 | 0.8 · rel 0.03 | — | 0.8 (Δ -1.782e-10%) ✓ | 1.280377e-12 (Δ -0.08) ✓ |
| cube_travel_4 | [1.18, 1.22] · inclusive interval | — | 1.215525 (Δ to band +0) ✓ | 1.215706 (Δ to band +0) ✓ |
| cube_height_4 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_4 | [0.00416925, 0.00564075] · inclusive interval | — | 0.004904835 (Δ to band +0) ✓ | 0.5456358 (Δ to band +0) ✓ |
| control_lag_5 | 0.001 · strict upper bound | — | 1.435607e-12 (Δ -0.001) ✓ | 1.871017e-12 (Δ -0.0253) ✓ |
| cube_travel_5 | [1.18, 1.22] · inclusive interval | — | 1.216285 (Δ to band +0) ✓ | 1.216102 (Δ to band +0) ✓ |
| cube_height_5 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_5 | [0.00416925, 0.00564075] · inclusive interval | — | 0.004904835 (Δ to band +0) ✓ | 0.05309185 (Δ to band +0) ✓ |
| control_lag_6 | 0.2529822 · rel 0.03 | — | 0.2529822 (Δ -6.833e-11%) ✓ | 1.363906e-12 (Δ -0.008) ✓ |
| cube_travel_6 | [1.18, 1.22] · inclusive interval | — | 1.216058 (Δ to band +0) ✓ | 1.215342 (Δ to band +0) ✓ |
| cube_height_6 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_6 | [0.0002905, 0.0006905] · inclusive interval | — | 0.0004904838 (Δ to band +0) ✓ | 0.005242429 (Δ to band +0) ✓ |
| control_lag_7 | 0.001 · strict upper bound | — | 1.708195e-13 (Δ -0.001) ✓ | 1.696464e-12 (Δ -0.00253) ✓ |
| cube_travel_7 | [1.18, 1.22] · inclusive interval | — | 1.216311 (Δ to band +0) ✓ | 1.217547 (Δ to band +0) ✓ |
| cube_height_7 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_7 | [0.0002905, 0.0006905] · inclusive interval | — | 0.0004904838 (Δ to band +0) ✓ | 0.0006073647 (Δ to band +0) ✓ |
| slope_noFF | [-1.1, -0.9] · inclusive interval | — | -1.000002 (Δ to band +0) ✓ | -0.9865506 (Δ to band +0) ✓ |
| slope_FF | [-1.1, -0.9] · inclusive interval | — | -0.9999976 (Δ to band +0) ✓ | -0.9865855 (Δ to band +0) ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac artifact (implicit drive, dt = 1/60). Its reported maxima differ from the steady-window load increment. [Reference evidence](experiments/REPRODUCE.md#d1).

<details>
<summary>Isaac-matched numeric deviations for D1</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| points[k=10000].stiffness | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | 10000 (+0.00%) |
| points[k=10000].damping | 200 | 200 (+0.00%) | 200 (+0.00%) | 200 (+0.00%) |
| points[k=10000].control.max_lag_mm | 3.887446 | 3.125 (-19.61%) | 2.049707e+08 (+5272631313.80%) | 2.393162 (-38.44%) |
| points[k=10000].cube.max_lag_mm | 3.887446 | 6.943009 (+78.60%) | 2.049707e+08 (+5272631313.80%) | 4.360409 (+12.17%) |
| points[k=10000].cube.max_contact_lag_mm | 3.021801 | 6.943009 (+129.76%) | 0 (-100.00%) | 4.360409 (+44.30%) |
| points[k=10000].cube.contact_frames | 303 | 298 (-1.65%) | 0 (-100.00%) | 302 (-0.33%) |
| points[k=10000].cube.displacement_m | 1.207127 | 1.199066 (-0.67%) | 0 (-100.00%) | 1.208277 (+0.10%) |
| points[k=10000].cube.peak_speed_mps | 0.4352263 | 0.4548435 (+4.51%) | 0.1635 (-62.43%) | 0.8897861 (+104.44%) |
| points[k=10000].cube.final_z_m | 0.15 | 0.149971 (-0.02%) | 0.1499714 (-0.02%) | 0.1499527 (-0.03%) |
| points[k=100000].stiffness | 100000 | 100000 (+0.00%) | 100000 (+0.00%) | 100000 (+0.00%) |
| points[k=100000].damping | 632.4555 | 632.4555 (+0.00%) | 632.4555 (+0.00%) | 632.4555 (+0.00%) |
| points[k=100000].control.max_lag_mm | 2.397858 | 1.787262 (-25.46%) | 1.000001e+09 (+41703921780.86%) | 7.06903e+07 (+2948060500.96%) |
| points[k=100000].cube.max_lag_mm | 2.52611 | 5.350124 (+111.79%) | 1.000001e+09 (+39586587768.94%) | 7.06903e+07 (+2798385633.51%) |
| points[k=100000].cube.max_contact_lag_mm | 2.52611 | 5.350124 (+111.79%) | 0 (-100.00%) | 6.419605e+07 (+2541300499.47%) |
| points[k=100000].cube.contact_frames | 303 | 181 (-40.26%) | 0 (-100.00%) | 195 (-35.64%) |
| points[k=100000].cube.displacement_m | 1.200133 | 1.202846 (+0.23%) | 0 (-100.00%) | -6.815659e-13 (-100.00%) |
| points[k=100000].cube.peak_speed_mps | 0.4316491 | 0.4777635 (+10.68%) | 0.1635 (-62.12%) | 0.1601182 (-62.91%) |
| points[k=100000].cube.final_z_m | 0.15 | 0.1499711 (-0.02%) | 0.1499714 (-0.02%) | 0.1485651 (-0.96%) |
| points[k=1e+06].stiffness | 1000000 | 1000000 (+0.00%) | 1000000 (+0.00%) | 1000000 (+0.00%) |
| points[k=1e+06].damping | 2000 | 2000 (+0.00%) | 2000 (+0.00%) | 2000 (+0.00%) |
| points[k=1e+06].control.max_lag_mm | 0.7999196 | 0.7119972 (-10.99%) | 7.879187e+08 (+98499741645.34%) | 6.11376e+07 (+7642967716.80%) |
| points[k=1e+06].cube.max_lag_mm | 0.8150434 | 4.936271 (+505.65%) | 7.879187e+08 (+96671991538.49%) | 6.11376e+07 (+7501145667.36%) |
| points[k=1e+06].cube.max_contact_lag_mm | 0.8150434 | 4.936271 (+505.65%) | 0 (-100.00%) | 5.767988e+07 (+7076908315.24%) |
| points[k=1e+06].cube.contact_frames | 303 | 181 (-40.26%) | 0 (-100.00%) | 203 (-33.00%) |
| points[k=1e+06].cube.displacement_m | 1.199998 | 1.20592 (+0.49%) | 0 (-100.00%) | -6.816769e-13 (-100.00%) |
| points[k=1e+06].cube.peak_speed_mps | 0.4635439 | 0.4947062 (+6.72%) | 0.1635 (-64.73%) | 0.1601182 (-65.46%) |
| points[k=1e+06].cube.final_z_m | 0.1499999 | 0.1499711 (-0.02%) | 0.1499714 (-0.02%) | 0.1489141 (-0.72%) |
| points[k=1e+07].stiffness | 1e+07 | 1e+07 (+0.00%) | 1e+07 (+0.00%) | 1e+07 (+0.00%) |
| points[k=1e+07].damping | 6324.555 | 6324.555 (+0.00%) | 6324.555 (+0.00%) | 6324.555 (+0.00%) |
| points[k=1e+07].control.max_lag_mm | 0.2531401 | 0.2436487 (-3.75%) | 2.810199e+08 (+111013586043.18%) | 2.392139e+07 (+9449860962.54%) |
| points[k=1e+07].cube.max_lag_mm | 0.2531306 | 4.783467 (+1789.72%) | 2.810199e+08 (+111017768501.09%) | 2.392139e+07 (+9450216987.84%) |
| points[k=1e+07].cube.max_contact_lag_mm | 0.2531306 | 4.783467 (+1789.72%) | 0 (-100.00%) | 2.392139e+07 (+9450216987.84%) |
| points[k=1e+07].cube.contact_frames | 303 | 181 (-40.26%) | 0 (-100.00%) | 177 (-41.58%) |
| points[k=1e+07].cube.displacement_m | 1.2004 | 1.207202 (+0.57%) | 0 (-100.00%) | -6.812328e-13 (-100.00%) |
| points[k=1e+07].cube.peak_speed_mps | 0.4747555 | 0.498918 (+5.09%) | 0.1635 (-65.56%) | 237383.1 (+50001017.34%) |
| points[k=1e+07].cube.final_z_m | 0.1499996 | 0.1499711 (-0.02%) | 0.1499714 (-0.02%) | 0.1472841 (-1.81%) |

</details>

## D2 · L2.5 delivery

Payload lag <1 mm. Carrier follows the loaded ODE.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `9f5b99ff9d48252eb0f025bc6c880041793d1a46`, image `cyc/gazebo:test`, 2026-12-08T01:07:16.417530+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:57:23.685649+00:00.

[Gazebo result](../test/results/D2.json)
[Isaac recording](../test/isaac_ref/D2-l25-carry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/D2.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| payload_lag_0 | 1 · strict upper bound | 0.02711036 (Δ -0.9729) ✓ | 0.0001136173 (Δ -0.9999) ✓ | 2.031264e-09 (Δ -1) ✓ |
| riding_0 | True · required | True ✓ | True ✓ | True ✓ |
| settle_0 | 0.001 · strict upper bound | 0.002761682 (Δ +0.001762) ✗ | 7.993606e-12 (Δ -0.001) ✓ | 1.687539e-10 (Δ -0.001) ✓ |
| carrier_0 | 37.42783 · rel 0.1 | N/A (ODE reference was not measured) | 37.42053 (Δ -0.01952%) ✓ | 37.43512 (Δ +0.03123%) ✓ |
| payload_lag_1 | 1 · strict upper bound | 153.8777 (Δ +152.9) ✗ | 0.0001375451 (Δ -0.9999) ✓ | 5.096013e-08 (Δ -1) ✓ |
| riding_1 | True · required | True ✓ | True ✓ | True ✓ |
| settle_1 | 0.001 · strict upper bound | 0.001629194 (Δ +0.0006292) ✗ | 7.993606e-12 (Δ -0.001) ✓ | 1.776357e-12 (Δ -0.001) ✓ |
| carrier_1 | 0.1629633 · rel 0.1 | N/A (ODE reference was not measured) | 0.1528732 (Δ -6.192%) ✓ | 11.85204 (Δ +0.007491%) ✓ |
| payload_lag_2 | 1 · strict upper bound | 203.5892 (Δ +202.6) ✗ | 0.0005487696 (Δ -0.9995) ✓ | 4.493383e-08 (Δ -1) ✓ |
| riding_2 | True · required | True ✓ | True ✓ | True ✓ |
| settle_2 | 0.001 · strict upper bound | 0.0006278356 (Δ -0.0003722) ✓ | 7.993606e-12 (Δ -0.001) ✓ | 7.105427e-12 (Δ -0.001) ✓ |
| carrier_2 | 11.85136 · rel 0.1 | N/A (ODE reference was not measured) | 11.85059 (Δ -0.006443%) ✓ | 3.74935 (Δ +0.003091%) ✓ |
| payload_lag_3 | 1 · strict upper bound | 198.1573 (Δ +197.2) ✗ | 0.0002222961 (Δ -0.9998) ✓ | 5.159784e-08 (Δ -1) ✓ |
| riding_3 | True · required | True ✓ | True ✓ | True ✓ |
| settle_3 | 0.001 · strict upper bound | 0.0002503395 (Δ -0.0007497) ✓ | 7.993606e-12 (Δ -0.001) ✓ | 7.993606e-12 (Δ -0.001) ✓ |
| carrier_3 | 0.01629633 · rel 0.1 | N/A (ODE reference was not measured) | 0.01528729 (Δ -6.192%) ✓ | 1.185789 (Δ +0.0009307%) ✓ |
| monotonic_noFF | True · required | True ✓ | True ✓ | True ✓ |
| payload_lag_4 | 1 · strict upper bound | — | 0.0002887719 (Δ -0.9997) ✓ | 1.706191e-09 (Δ -1) ✓ |
| riding_4 | True · required | — | True ✓ | True ✓ |
| settle_4 | 0.001 · strict upper bound | — | 6.217249e-12 (Δ -0.001) ✓ | 2.069456e-10 (Δ -0.001) ✓ |
| carrier_4 | 3.749278 · rel 0.1 | — | 3.749205 (Δ -0.001949%) ✓ | 0.1568501 (Δ -3.751%) ✓ |
| payload_lag_5 | 1 · strict upper bound | — | 0.0002179384 (Δ -0.9998) ✓ | 1.815987e-07 (Δ -1) ✓ |
| riding_5 | True · required | — | True ✓ | True ✓ |
| settle_5 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 8.881784e-13 (Δ -0.001) ✓ |
| carrier_5 | 0.001629633 · rel 0.1 | — | 0.001528732 (Δ -6.192%) ✓ | 0.01580201 (Δ -3.033%) ✓ |
| payload_lag_6 | 1 · strict upper bound | — | 0.0002292843 (Δ -0.9998) ✓ | 4.511413e-08 (Δ -1) ✓ |
| riding_6 | True · required | — | True ✓ | True ✓ |
| settle_6 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 7.105427e-12 (Δ -0.001) ✓ |
| carrier_6 | 1.185783 · rel 0.1 | — | 1.185775 (Δ -0.0006649%) ✓ | 0.001659228 (Δ +1.816%) ✓ |
| payload_lag_7 | 1 · strict upper bound | — | 7.928689e-05 (Δ -0.9999) ✓ | 5.173195e-08 (Δ -1) ✓ |
| riding_7 | True · required | — | True ✓ | True ✓ |
| settle_7 | 0.001 · strict upper bound | — | 7.993606e-12 (Δ -0.001) ✓ | 7.993606e-12 (Δ -0.001) ✓ |
| carrier_7 | 0.0001629633 · rel 0.1 | — | 0.0001528726 (Δ -6.192%) ✓ | 0.0001783377 (Δ +9.434%) ✓ |
| monotonic_FF | True · required | — | True ✓ | True ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac artifact (implicit drive, dt = 1/60). The [fine-step control](../test/isaac_ref/D2-fine-dt-6.0.1.json) reduces the 1e5 N/m payload lag to 19 mm.

<details>
<summary>Isaac-matched numeric deviations for D2</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) |
|---|---|---|---|---|
| points[k=10000].stiffness | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | 10000 (+0.00%) |
| points[k=10000].damping | 200 | 200 (+0.00%) | 200 (+0.00%) | 200 (+0.00%) |
| points[k=10000].carrier.travel_m | 4.6875 | 4.6875 (-0.00%) | -56634.47 (-1208302.01%) | 4.6875 (-0.00%) |
| points[k=10000].carrier.err_max_mm | 14.08005 | 0.6029181 (-95.72%) | 2.042664e+08 (+1450750798.91%) | 6.370833 (-54.75%) |
| points[k=10000].carrier.err_plateau_mean_mm | 7.634625 | 0.4833341 (-93.67%) | 1.053328e+08 (+1379672123.94%) | 3.537482 (-53.67%) |
| points[k=10000].carrier.err_settle_mm | 0.002761682 | 0.01579265 (+471.85%) | 9.620121e+07 (+3483428448184.83%) | 0.01016048 (+267.91%) |
| points[k=10000].payload.travel_m | 4.687473 | 4.6875 (+0.00%) | 0.01647567 (-99.65%) | 4.687505 (+0.00%) |
| points[k=10000].payload.lag_mm | 0.02711036 | -3.875769e-05 (-100.14%) | -5.663449e+07 (-208903453974.66%) | -0.004845103 (-117.87%) |
| points[k=10000].payload.final_z_m | 0.8000018 | 0.7999714 (-0.00%) | 0.05312165 (-93.36%) | 0.7999913 (-0.00%) |
| points[k=100000].stiffness | 100000 | 100000 (+0.00%) | 100000 (+0.00%) | 100000 (+0.00%) |
| points[k=100000].damping | 632.4555 | 632.4555 (+0.00%) | 632.4555 (+0.00%) | 632.4555 (+0.00%) |
| points[k=100000].carrier.travel_m | 4.687503 | 4.6875 (-0.00%) | 81800.74 (+1744981.19%) | 4.687441 (-0.00%) |
| points[k=100000].carrier.err_max_mm | 10.19835 | 0.3614759 (-96.46%) | 8.614283e+08 (+8446737409.30%) | 19.41939 (+90.42%) |
| points[k=100000].carrier.err_plateau_mean_mm | 5.589076 | 0.2628621 (-95.30%) | 2.847428e+08 (+5094631353.63%) | 10.6005 (+89.66%) |
| points[k=100000].carrier.err_settle_mm | 0.001629194 | 0.006873157 (+321.87%) | 1.864431e+08 (+11443886418504.99%) | 0.04493525 (+2658.13%) |
| points[k=100000].payload.travel_m | 4.533625 | 4.6875 (+3.39%) | -8.966099e-12 (-100.00%) | 4.678455 (+3.19%) |
| points[k=100000].payload.lag_mm | 153.8777 | -3.878142e-05 (-100.00%) | 8.180074e+07 (+53159463.93%) | 8.985473 (-94.16%) |
| points[k=100000].payload.final_z_m | 0.8000068 | 0.7999714 (-0.00%) | 0.05314469 (-93.36%) | 0.7986145 (-0.17%) |
| points[k=1e+06].stiffness | 1000000 | 1000000 (+0.00%) | 1000000 (+0.00%) | 1000000 (+0.00%) |
| points[k=1e+06].damping | 2000 | 2000 (+0.00%) | 2000 (+0.00%) | 2000 (+0.00%) |
| points[k=1e+06].carrier.travel_m | 4.687499 | 4.6875 (+0.00%) | -11914.17 (-254269.04%) | -9455.257 (-201812.19%) |
| points[k=1e+06].carrier.err_max_mm | 3.748655 | 0.3174401 (-91.53%) | 4.313833e+08 (+11507680928.88%) | 6.139415e+07 (+1637764559.22%) |
| points[k=1e+06].carrier.err_plateau_mean_mm | 2.054955 | 0.2223334 (-89.18%) | 1.956037e+08 (+9518637134.18%) | 4212767 (+205005203.31%) |
| points[k=1e+06].carrier.err_settle_mm | 0.0006278356 | 0.005329627 (+748.89%) | 2.007186e+08 (+31969923630080.48%) | 2204384 (+351108472034.55%) |
| points[k=1e+06].payload.travel_m | 4.48391 | 4.6875 (+4.54%) | -8.966518e-12 (-100.00%) | 868.0412 (+19259.02%) |
| points[k=1e+06].payload.lag_mm | 203.5892 | -3.95497e-05 (-100.00%) | -1.191417e+07 (-5852164.79%) | -1.03233e+07 (-5070751.39%) |
| points[k=1e+06].payload.final_z_m | 0.8000069 | 0.7999709 (-0.00%) | 0.05314469 (-93.36%) | 1736.842 (+217003.32%) |
| points[k=1e+07].stiffness | 1e+07 | 1e+07 (+0.00%) | 1e+07 (+0.00%) | 1e+07 (+0.00%) |
| points[k=1e+07].damping | 6324.555 | 6324.555 (+0.00%) | 6324.555 (+0.00%) | 6324.555 (+0.00%) |
| points[k=1e+07].carrier.travel_m | 4.6875 | 4.6875 (-0.00%) | 9443.885 (+201369.55%) | -2436.645 (-52081.76%) |
| points[k=1e+07].carrier.err_max_mm | 1.186132 | 0.3143296 (-73.50%) | 8.062356e+08 (+67971801055.33%) | 2.37051e+07 (+1998520272.87%) |
| points[k=1e+07].carrier.err_plateau_mean_mm | 0.6494444 | 0.2124362 (-67.29%) | 1.9414e+08 (+29893242354.85%) | 2468692 (+380123574.97%) |
| points[k=1e+07].carrier.err_settle_mm | 0.0002503395 | 0.005035394 (+1911.43%) | 2.934294e+08 (+117212598044725.47%) | 847768.1 (+338647358582.63%) |
| points[k=1e+07].payload.travel_m | 4.489343 | 4.6875 (+4.41%) | 8.966478e-12 (-100.00%) | 4340.195 (+96577.75%) |
| points[k=1e+07].payload.lag_mm | 198.1573 | -3.954992e-05 (-100.00%) | 9443885 (+4765753.83%) | -6776840 (-3420030.44%) |
| points[k=1e+07].payload.final_z_m | 0.8000018 | 0.7999709 (-0.00%) | 0.05314469 (-93.36%) | 8681.123 (+1085037.87%) |

</details>

## D1-viz · D1 visualization

Frame statistics, steady following lag and visible reference gap.

Isaac isaac_sim 6.0.1, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `02044fa20b5664854ab267511abb59328e75cdcf`, image `cyc/gazebo:test`, 2026-12-08T01:05:09.988975+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:57:41.761908+00:00.

[Gazebo result](../test/results/D1-viz.json)
[Isaac recording](../test/isaac_ref/D1-viz-6.0.1.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/D1-viz.json)
[MuJoCo frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/artifacts/D1-frames/D1-1e+04-00.png)
[MuJoCo video](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/artifacts/D1-viz.mp4)
[Gazebo frame](../test/results/artifacts/D1-10000-08.png)
[Gazebo frame](../test/results/artifacts/D1-1000000-08.png)
[Gazebo video](../test/results/artifacts/D1-side-by-side.mp4)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| nonblack_10000 | 32 · all frames | 32 (Δ +0) ✓ | — | — |
| nonblack_1e+06 | 32 · all frames | 32 (Δ +0) ✓ | — | — |
| gap | None · Trace has no pixel gap measurements | N/A (Trace has no pixel gap measurements) | — | — |
| mean_lum_0 | [12, 245] · inclusive interval | — | 167.5413 (Δ to band +0) ✓ | 128.6455 (Δ to band +0) ✓ |
| nonblack_frac_0 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_0 | 10 · inclusive interval | — | 12.78889 (Δ +2.789) ✓ | 57.1389 (Δ +47.14) ✓ |
| lum_span_0 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147.5888 (Δ to band +0) ✓ |
| mean_lum_1 | [12, 245] · inclusive interval | — | 167.5086 (Δ to band +0) ✓ | 128.6147 (Δ to band +0) ✓ |
| nonblack_frac_1 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_1 | 10 · inclusive interval | — | 13.00326 (Δ +3.003) ✓ | 57.12332 (Δ +47.12) ✓ |
| lum_span_1 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147 (Δ to band +0) ✓ |
| mean_lum_2 | [12, 245] · inclusive interval | — | 167.4745 (Δ to band +0) ✓ | 128.6024 (Δ to band +0) ✓ |
| nonblack_frac_2 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_2 | 10 · inclusive interval | — | 13.18174 (Δ +3.182) ✓ | 57.12135 (Δ +47.12) ✓ |
| lum_span_2 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147.1584 (Δ to band +0) ✓ |
| mean_lum_3 | [12, 245] · inclusive interval | — | 167.4569 (Δ to band +0) ✓ | 128.5901 (Δ to band +0) ✓ |
| nonblack_frac_3 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_3 | 10 · inclusive interval | — | 13.2755 (Δ +3.275) ✓ | 57.11876 (Δ +47.12) ✓ |
| lum_span_3 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 149.345 (Δ to band +0) ✓ |
| lag_3 | 8 · rel 0.03 | — | 8 (Δ -4.075e-12%) ✓ | — |
| gap_3 | [0.6505908, 1.951773] · inclusive interval | — | 1.485294 (Δ to band +0) ✓ | — |
| mean_lum_4 | [12, 245] · inclusive interval | — | 167.4225 (Δ to band +0) ✓ | 128.5717 (Δ to band +0) ✓ |
| nonblack_frac_4 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_4 | 10 · inclusive interval | — | 13.45194 (Δ +3.452) ✓ | 57.11822 (Δ +47.12) ✓ |
| lum_span_4 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 159.431 (Δ to band +0) ✓ |
| lag_4 | 8 · rel 0.03 | — | 8 (Δ -4.075e-12%) ✓ | 8 (Δ -5.995e-13%) ✓ |
| gap_4 | [0.6465192, 1.939558] · inclusive interval | — | 1.441176 (Δ to band +0) ✓ | 1.291766 (Δ to band +0) ✓ |
| mean_lum_5 | [12, 245] · inclusive interval | — | 167.3901 (Δ to band +0) ✓ | 128.5498 (Δ to band +0) ✓ |
| nonblack_frac_5 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_5 | 10 · inclusive interval | — | 13.61796 (Δ +3.618) ✓ | 57.11814 (Δ +47.12) ✓ |
| lum_span_5 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 150.345 (Δ to band +0) ✓ |
| lag_5 | 8 · rel 0.03 | — | 8 (Δ -4.774e-12%) ✓ | 8 (Δ -3.375e-12%) ✓ |
| gap_5 | [0.6421898, 1.926569] · inclusive interval | — | 1.441176 (Δ to band +0) ✓ | 1.287888 (Δ to band +0) ✓ |
| mean_lum_6 | [12, 245] · inclusive interval | — | 167.3601 (Δ to band +0) ✓ | 128.5486 (Δ to band +0) ✓ |
| nonblack_frac_6 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_6 | 10 · inclusive interval | — | 13.77565 (Δ +3.776) ✓ | 57.11413 (Δ +47.11) ✓ |
| lum_span_6 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 161.7158 (Δ to band +0) ✓ |
| lag_6 | 8 · rel 0.03 | — | 8 (Δ +2.864e-12%) ✓ | 8 (Δ -4.075e-12%) ✓ |
| gap_6 | [0.6381967, 1.91459] · inclusive interval | — | 1.287879 (Δ to band +0) ✓ | 1.284603 (Δ to band +0) ✓ |
| mean_lum_7 | [12, 245] · inclusive interval | — | 167.3923 (Δ to band +0) ✓ | 128.5468 (Δ to band +0) ✓ |
| nonblack_frac_7 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_7 | 10 · inclusive interval | — | 13.68984 (Δ +3.69) ✓ | 57.11031 (Δ +47.11) ✓ |
| lum_span_7 | [40, 255] · inclusive interval | — | 132 (Δ to band +0) ✓ | 163.2126 (Δ to band +0) ✓ |
| lag_7 | 8 · rel 0.03 | — | 8 (Δ +1.465e-12%) ✓ | 8 (Δ -3.375e-12%) ✓ |
| gap_7 | [0.6339504, 1.901851] · inclusive interval | — | 1.318182 (Δ to band +0) ✓ | 1.283741 (Δ to band +0) ✓ |
| mean_lum_8 | [12, 245] · inclusive interval | — | 167.4354 (Δ to band +0) ✓ | 128.525 (Δ to band +0) ✓ |
| nonblack_frac_8 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_8 | 10 · inclusive interval | — | 13.3728 (Δ +3.373) ✓ | 57.11038 (Δ +47.11) ✓ |
| lum_span_8 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 182.435 (Δ to band +0) ✓ |
| lag_8 | 8 · rel 0.03 | — | 8 (Δ +2.864e-12%) ✓ | 8 (Δ +4.263e-12%) ✓ |
| gap_8 | [0.6300338, 1.890101] · inclusive interval | — | 1.318182 (Δ to band +0) ✓ | 1.263909 (Δ to band +0) ✓ |
| mean_lum_9 | [12, 245] · inclusive interval | — | 167.508 (Δ to band +0) ✓ | 128.5074 (Δ to band +0) ✓ |
| nonblack_frac_9 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_9 | 10 · inclusive interval | — | 11.86486 (Δ +1.865) ✓ | 57.11299 (Δ +47.11) ✓ |
| lum_span_9 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 166.0316 (Δ to band +0) ✓ |
| mean_lum_10 | [12, 245] · inclusive interval | — | 167.4956 (Δ to band +0) ✓ | 128.4782 (Δ to band +0) ✓ |
| nonblack_frac_10 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_10 | 10 · inclusive interval | — | 11.61086 (Δ +1.611) ✓ | 57.11082 (Δ +47.11) ✓ |
| lum_span_10 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 162.6728 (Δ to band +0) ✓ |
| mean_lum_11 | [12, 245] · inclusive interval | — | 167.4747 (Δ to band +0) ✓ | 128.494 (Δ to band +0) ✓ |
| nonblack_frac_11 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_11 | 10 · inclusive interval | — | 11.56833 (Δ +1.568) ✓ | 57.12292 (Δ +47.12) ✓ |
| lum_span_11 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 167.1462 (Δ to band +0) ✓ |
| mean_lum_12 | [12, 245] · inclusive interval | — | 167.4533 (Δ to band +0) ✓ | 128.4429 (Δ to band +0) ✓ |
| nonblack_frac_12 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_12 | 10 · inclusive interval | — | 11.51603 (Δ +1.516) ✓ | 57.15117 (Δ +47.15) ✓ |
| lum_span_12 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 164.2768 (Δ to band +0) ✓ |
| mean_lum_13 | [12, 245] · inclusive interval | — | 167.4428 (Δ to band +0) ✓ | 128.4226 (Δ to band +0) ✓ |
| nonblack_frac_13 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_13 | 10 · inclusive interval | — | 11.47244 (Δ +1.472) ✓ | 57.16566 (Δ +47.17) ✓ |
| lum_span_13 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 184.8986 (Δ to band +0) ✓ |
| mean_lum_14 | [12, 245] · inclusive interval | — | 167.4209 (Δ to band +0) ✓ | 128.4511 (Δ to band +0) ✓ |
| nonblack_frac_14 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_14 | 10 · inclusive interval | — | 11.40397 (Δ +1.404) ✓ | 57.16448 (Δ +47.16) ✓ |
| lum_span_14 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 199.992 (Δ to band +0) ✓ |
| mean_lum_15 | [12, 245] · inclusive interval | — | 167.4043 (Δ to band +0) ✓ | 128.4839 (Δ to band +0) ✓ |
| nonblack_frac_15 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999981 (Δ to band +0) ✓ |
| channel_std_15 | 10 · inclusive interval | — | 11.31733 (Δ +1.317) ✓ | 57.16744 (Δ +47.17) ✓ |
| lum_span_15 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 203.5828 (Δ to band +0) ✓ |
| mean_lum_16 | [12, 245] · inclusive interval | — | 167.3844 (Δ to band +0) ✓ | 128.4846 (Δ to band +0) ✓ |
| nonblack_frac_16 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999981 (Δ to band +0) ✓ |
| channel_std_16 | 10 · inclusive interval | — | 11.24174 (Δ +1.242) ✓ | 57.17072 (Δ +47.17) ✓ |
| lum_span_16 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 204.1536 (Δ to band +0) ✓ |
| mean_lum_17 | [12, 245] · inclusive interval | — | 167.3673 (Δ to band +0) ✓ | 128.4678 (Δ to band +0) ✓ |
| nonblack_frac_17 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999923 (Δ to band +0) ✓ |
| channel_std_17 | 10 · inclusive interval | — | 11.17738 (Δ +1.177) ✓ | 57.16855 (Δ +47.17) ✓ |
| lum_span_17 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 203.6258 (Δ to band +0) ✓ |
| mean_lum_18 | [12, 245] · inclusive interval | — | 167.3572 (Δ to band +0) ✓ | 128.4481 (Δ to band +0) ✓ |
| nonblack_frac_18 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999884 (Δ to band +0) ✓ |
| channel_std_18 | 10 · inclusive interval | — | 11.12798 (Δ +1.128) ✓ | 57.17108 (Δ +47.17) ✓ |
| lum_span_18 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 201.294 (Δ to band +0) ✓ |
| mean_lum_19 | [12, 245] · inclusive interval | — | 167.3401 (Δ to band +0) ✓ | 128.4379 (Δ to band +0) ✓ |
| nonblack_frac_19 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999904 (Δ to band +0) ✓ |
| channel_std_19 | 10 · inclusive interval | — | 11.07002 (Δ +1.07) ✓ | 57.17246 (Δ +47.17) ✓ |
| lum_span_19 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 202.7914 (Δ to band +0) ✓ |
| mean_lum_20 | [12, 245] · inclusive interval | — | 167.3222 (Δ to band +0) ✓ | 128.4307 (Δ to band +0) ✓ |
| nonblack_frac_20 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999884 (Δ to band +0) ✓ |
| channel_std_20 | 10 · inclusive interval | — | 11.00692 (Δ +1.007) ✓ | 57.1722 (Δ +47.17) ✓ |
| lum_span_20 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 203.7954 (Δ to band +0) ✓ |
| mean_lum_21 | [12, 245] · inclusive interval | — | 167.3039 (Δ to band +0) ✓ | 128.4122 (Δ to band +0) ✓ |
| nonblack_frac_21 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999846 (Δ to band +0) ✓ |
| channel_std_21 | 10 · inclusive interval | — | 10.94382 (Δ +0.9438) ✓ | 57.17781 (Δ +47.18) ✓ |
| lum_span_21 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 207.3662 (Δ to band +0) ✓ |
| mean_lum_22 | [12, 245] · inclusive interval | — | 167.2885 (Δ to band +0) ✓ | 128.3867 (Δ to band +0) ✓ |
| nonblack_frac_22 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999788 (Δ to band +0) ✓ |
| channel_std_22 | 10 · inclusive interval | — | 10.88336 (Δ +0.8834) ✓ | 57.17832 (Δ +47.18) ✓ |
| lum_span_22 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 202.2218 (Δ to band +0) ✓ |
| mean_lum_23 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.3519 (Δ to band +0) ✓ |
| nonblack_frac_23 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999749 (Δ to band +0) ✓ |
| channel_std_23 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.18202 (Δ +47.18) ✓ |
| lum_span_23 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 208.7966 (Δ to band +0) ✓ |
| mean_lum_24 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.3192 (Δ to band +0) ✓ |
| nonblack_frac_24 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999769 (Δ to band +0) ✓ |
| channel_std_24 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.18447 (Δ +47.18) ✓ |
| lum_span_24 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 211.294 (Δ to band +0) ✓ |
| mean_lum_25 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.2912 (Δ to band +0) ✓ |
| nonblack_frac_25 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999633 (Δ to band +0) ✓ |
| channel_std_25 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.18652 (Δ +47.19) ✓ |
| lum_span_25 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 210.3662 (Δ to band +0) ✓ |
| mean_lum_26 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.2688 (Δ to band +0) ✓ |
| nonblack_frac_26 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999711 (Δ to band +0) ✓ |
| channel_std_26 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.18666 (Δ +47.19) ✓ |
| lum_span_26 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 207.5828 (Δ to band +0) ✓ |
| mean_lum_27 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.2358 (Δ to band +0) ✓ |
| nonblack_frac_27 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999556 (Δ to band +0) ✓ |
| channel_std_27 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.1865 (Δ +47.19) ✓ |
| lum_span_27 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 209.8516 (Δ to band +0) ✓ |
| mean_lum_28 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.188 (Δ to band +0) ✓ |
| nonblack_frac_28 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999576 (Δ to band +0) ✓ |
| channel_std_28 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.18523 (Δ +47.19) ✓ |
| lum_span_28 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 207.294 (Δ to band +0) ✓ |
| mean_lum_29 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.1373 (Δ to band +0) ✓ |
| nonblack_frac_29 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999537 (Δ to band +0) ✓ |
| channel_std_29 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.1844 (Δ +47.18) ✓ |
| lum_span_29 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 206.5748 (Δ to band +0) ✓ |
| mean_lum_30 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.0882 (Δ to band +0) ✓ |
| nonblack_frac_30 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999441 (Δ to band +0) ✓ |
| channel_std_30 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.18528 (Δ +47.19) ✓ |
| lum_span_30 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 204.294 (Δ to band +0) ✓ |
| mean_lum_31 | [12, 245] · inclusive interval | — | 167.2717 (Δ to band +0) ✓ | 128.0591 (Δ to band +0) ✓ |
| nonblack_frac_31 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999325 (Δ to band +0) ✓ |
| channel_std_31 | 10 · inclusive interval | — | 11.01185 (Δ +1.012) ✓ | 57.1895 (Δ +47.19) ✓ |
| lum_span_31 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 203.294 (Δ to band +0) ✓ |
| mean_lum_32 | [12, 245] · inclusive interval | — | 167.5413 (Δ to band +0) ✓ | 128.6455 (Δ to band +0) ✓ |
| nonblack_frac_32 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_32 | 10 · inclusive interval | — | 12.78889 (Δ +2.789) ✓ | 57.1389 (Δ +47.14) ✓ |
| lum_span_32 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147.5888 (Δ to band +0) ✓ |
| mean_lum_33 | [12, 245] · inclusive interval | — | 167.5056 (Δ to band +0) ✓ | 128.6174 (Δ to band +0) ✓ |
| nonblack_frac_33 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_33 | 10 · inclusive interval | — | 12.98477 (Δ +2.985) ✓ | 57.12911 (Δ +47.13) ✓ |
| lum_span_33 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147 (Δ to band +0) ✓ |
| mean_lum_34 | [12, 245] · inclusive interval | — | 167.4715 (Δ to band +0) ✓ | 128.605 (Δ to band +0) ✓ |
| nonblack_frac_34 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_34 | 10 · inclusive interval | — | 13.16226 (Δ +3.162) ✓ | 57.127 (Δ +47.13) ✓ |
| lum_span_34 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147.1584 (Δ to band +0) ✓ |
| mean_lum_35 | [12, 245] · inclusive interval | — | 167.4534 (Δ to band +0) ✓ | 128.5929 (Δ to band +0) ✓ |
| nonblack_frac_35 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_35 | 10 · inclusive interval | — | 13.25881 (Δ +3.259) ✓ | 57.12435 (Δ +47.12) ✓ |
| lum_span_35 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 149.4172 (Δ to band +0) ✓ |
| lag_35 | 0.8 · rel 0.03 | — | 0.8 (Δ +3.062e-11%) ✓ | — |
| gap_35 | 1 · strict upper bound | — | 0.6764706 (Δ -0.3235) ✓ | — |
| mean_lum_36 | [12, 245] · inclusive interval | — | 167.42 (Δ to band +0) ✓ | 128.5749 (Δ to band +0) ✓ |
| nonblack_frac_36 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_36 | 10 · inclusive interval | — | 13.42775 (Δ +3.428) ✓ | 57.12382 (Δ +47.12) ✓ |
| lum_span_36 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 147 (Δ to band +0) ✓ |
| lag_36 | 0.8 · rel 0.03 | — | 0.8 (Δ +2.367e-11%) ✓ | 0.8 (Δ +3.062e-11%) ✓ |
| gap_36 | 1 · strict upper bound | — | 0.6911765 (Δ -0.3088) ✓ | 0.1204946 (Δ -0.8795) ✓ |
| mean_lum_37 | [12, 245] · inclusive interval | — | 167.3869 (Δ to band +0) ✓ | 128.5525 (Δ to band +0) ✓ |
| nonblack_frac_37 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_37 | 10 · inclusive interval | — | 13.59526 (Δ +3.595) ✓ | 57.12374 (Δ +47.12) ✓ |
| lum_span_37 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 149.345 (Δ to band +0) ✓ |
| lag_37 | 0.8 · rel 0.03 | — | 0.8 (Δ +5.143e-11%) ✓ | 0.8 (Δ +2.367e-11%) ✓ |
| gap_37 | 1 · strict upper bound | — | 0.7352941 (Δ -0.2647) ✓ | 0.1368747 (Δ -0.8631) ✓ |
| mean_lum_38 | [12, 245] · inclusive interval | — | 167.3572 (Δ to band +0) ✓ | 128.5513 (Δ to band +0) ✓ |
| nonblack_frac_38 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_38 | 10 · inclusive interval | — | 13.74883 (Δ +3.749) ✓ | 57.11946 (Δ +47.12) ✓ |
| lum_span_38 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 150.1468 (Δ to band +0) ✓ |
| lag_38 | 0.8 · rel 0.03 | — | 0.8 (Δ -3.877e-11%) ✓ | 0.8 (Δ +3.062e-11%) ✓ |
| gap_38 | 1 · strict upper bound | — | 0.6865672 (Δ -0.3134) ✓ | 0.1254563 (Δ -0.8745) ✓ |
| mean_lum_39 | [12, 245] · inclusive interval | — | 167.3912 (Δ to band +0) ✓ | 128.5497 (Δ to band +0) ✓ |
| nonblack_frac_39 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_39 | 10 · inclusive interval | — | 13.66088 (Δ +3.661) ✓ | 57.11593 (Δ +47.12) ✓ |
| lum_span_39 | [40, 255] · inclusive interval | — | 132 (Δ to band +0) ✓ | 171.2906 (Δ to band +0) ✓ |
| lag_39 | 0.8 · rel 0.03 | — | 0.8 (Δ -3.877e-11%) ✓ | 0.8 (Δ +2.367e-11%) ✓ |
| gap_39 | 1 · strict upper bound | — | 0.6363636 (Δ -0.3636) ✓ | 0.1323182 (Δ -0.8677) ✓ |
| mean_lum_40 | [12, 245] · inclusive interval | — | 167.4381 (Δ to band +0) ✓ | 128.5276 (Δ to band +0) ✓ |
| nonblack_frac_40 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_40 | 10 · inclusive interval | — | 13.29756 (Δ +3.298) ✓ | 57.1158 (Δ +47.12) ✓ |
| lum_span_40 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 172.996 (Δ to band +0) ✓ |
| lag_40 | 0.8 · rel 0.03 | — | 0.8 (Δ -1.101e-11%) ✓ | 0.8 (Δ -3.877e-11%) ✓ |
| gap_40 | 1 · strict upper bound | — | 0.7272727 (Δ -0.2727) ✓ | 0.12795 (Δ -0.872) ✓ |
| mean_lum_41 | [12, 245] · inclusive interval | — | 167.508 (Δ to band +0) ✓ | 128.5126 (Δ to band +0) ✓ |
| nonblack_frac_41 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_41 | 10 · inclusive interval | — | 11.76249 (Δ +1.762) ✓ | 57.11824 (Δ +47.12) ✓ |
| lum_span_41 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 190.1502 (Δ to band +0) ✓ |
| mean_lum_42 | [12, 245] · inclusive interval | — | 167.4883 (Δ to band +0) ✓ | 128.4827 (Δ to band +0) ✓ |
| nonblack_frac_42 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_42 | 10 · inclusive interval | — | 11.63548 (Δ +1.635) ✓ | 57.11604 (Δ +47.12) ✓ |
| lum_span_42 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 165.7662 (Δ to band +0) ✓ |
| mean_lum_43 | [12, 245] · inclusive interval | — | 167.4661 (Δ to band +0) ✓ | 128.4952 (Δ to band +0) ✓ |
| nonblack_frac_43 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_43 | 10 · inclusive interval | — | 11.60541 (Δ +1.605) ✓ | 57.12811 (Δ +47.13) ✓ |
| lum_span_43 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 171.5794 (Δ to band +0) ✓ |
| mean_lum_44 | [12, 245] · inclusive interval | — | 167.4473 (Δ to band +0) ✓ | 128.4431 (Δ to band +0) ✓ |
| nonblack_frac_44 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_44 | 10 · inclusive interval | — | 11.5228 (Δ +1.523) ✓ | 57.15598 (Δ +47.16) ✓ |
| lum_span_44 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 172 (Δ to band +0) ✓ |
| mean_lum_45 | [12, 245] · inclusive interval | — | 167.4366 (Δ to band +0) ✓ | 128.4307 (Δ to band +0) ✓ |
| nonblack_frac_45 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_45 | 10 · inclusive interval | — | 11.48533 (Δ +1.485) ✓ | 57.16777 (Δ +47.17) ✓ |
| lum_span_45 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 176.7232 (Δ to band +0) ✓ |
| mean_lum_46 | [12, 245] · inclusive interval | — | 167.4137 (Δ to band +0) ✓ | 128.4622 (Δ to band +0) ✓ |
| nonblack_frac_46 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_46 | 10 · inclusive interval | — | 11.40852 (Δ +1.409) ✓ | 57.16677 (Δ +47.17) ✓ |
| lum_span_46 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 196.2006 (Δ to band +0) ✓ |
| mean_lum_47 | [12, 245] · inclusive interval | — | 167.3983 (Δ to band +0) ✓ | 128.4936 (Δ to band +0) ✓ |
| nonblack_frac_47 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999981 (Δ to band +0) ✓ |
| channel_std_47 | 10 · inclusive interval | — | 11.32952 (Δ +1.33) ✓ | 57.16996 (Δ +47.17) ✓ |
| lum_span_47 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 195.9318 (Δ to band +0) ✓ |
| mean_lum_48 | [12, 245] · inclusive interval | — | 167.3774 (Δ to band +0) ✓ | 128.4907 (Δ to band +0) ✓ |
| nonblack_frac_48 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999981 (Δ to band +0) ✓ |
| channel_std_48 | 10 · inclusive interval | — | 11.26293 (Δ +1.263) ✓ | 57.1728 (Δ +47.17) ✓ |
| lum_span_48 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 203.5106 (Δ to band +0) ✓ |
| mean_lum_49 | [12, 245] · inclusive interval | — | 167.3599 (Δ to band +0) ✓ | 128.4761 (Δ to band +0) ✓ |
| nonblack_frac_49 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999961 (Δ to band +0) ✓ |
| channel_std_49 | 10 · inclusive interval | — | 11.19201 (Δ +1.192) ✓ | 57.16976 (Δ +47.17) ✓ |
| lum_span_49 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 202.2298 (Δ to band +0) ✓ |
| mean_lum_50 | [12, 245] · inclusive interval | — | 167.3498 (Δ to band +0) ✓ | 128.4541 (Δ to band +0) ✓ |
| nonblack_frac_50 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999846 (Δ to band +0) ✓ |
| channel_std_50 | 10 · inclusive interval | — | 11.14955 (Δ +1.15) ✓ | 57.17334 (Δ +47.17) ✓ |
| lum_span_50 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 201.357 (Δ to band +0) ✓ |
| mean_lum_51 | [12, 245] · inclusive interval | — | 167.333 (Δ to band +0) ✓ | 128.4437 (Δ to band +0) ✓ |
| nonblack_frac_51 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999884 (Δ to band +0) ✓ |
| channel_std_51 | 10 · inclusive interval | — | 11.08415 (Δ +1.084) ✓ | 57.17454 (Δ +47.17) ✓ |
| lum_span_51 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 199.651 (Δ to band +0) ✓ |
| mean_lum_52 | [12, 245] · inclusive interval | — | 167.3149 (Δ to band +0) ✓ | 128.4358 (Δ to band +0) ✓ |
| nonblack_frac_52 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999826 (Δ to band +0) ✓ |
| channel_std_52 | 10 · inclusive interval | — | 11.01876 (Δ +1.019) ✓ | 57.17692 (Δ +47.18) ✓ |
| lum_span_52 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 209.3662 (Δ to band +0) ✓ |
| mean_lum_53 | [12, 245] · inclusive interval | — | 167.2964 (Δ to band +0) ✓ | 128.4131 (Δ to band +0) ✓ |
| nonblack_frac_53 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999865 (Δ to band +0) ✓ |
| channel_std_53 | 10 · inclusive interval | — | 10.95571 (Δ +0.9557) ✓ | 57.18037 (Δ +47.18) ✓ |
| lum_span_53 | [40, 255] · inclusive interval | — | 133 (Δ to band +0) ✓ | 199.651 (Δ to band +0) ✓ |
| mean_lum_54 | [12, 245] · inclusive interval | — | 167.2806 (Δ to band +0) ✓ | 128.3857 (Δ to band +0) ✓ |
| nonblack_frac_54 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999826 (Δ to band +0) ✓ |
| channel_std_54 | 10 · inclusive interval | — | 10.88954 (Δ +0.8895) ✓ | 57.18049 (Δ +47.18) ✓ |
| lum_span_54 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 209.4344 (Δ to band +0) ✓ |
| mean_lum_55 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.352 (Δ to band +0) ✓ |
| nonblack_frac_55 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999865 (Δ to band +0) ✓ |
| channel_std_55 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18331 (Δ +47.18) ✓ |
| lum_span_55 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 211.7966 (Δ to band +0) ✓ |
| mean_lum_56 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.3201 (Δ to band +0) ✓ |
| nonblack_frac_56 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999749 (Δ to band +0) ✓ |
| channel_std_56 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18643 (Δ +47.19) ✓ |
| lum_span_56 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 208.5748 (Δ to band +0) ✓ |
| mean_lum_57 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.2903 (Δ to band +0) ✓ |
| nonblack_frac_57 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999595 (Δ to band +0) ✓ |
| channel_std_57 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18949 (Δ +47.19) ✓ |
| lum_span_57 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 205.4384 (Δ to band +0) ✓ |
| mean_lum_58 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.2678 (Δ to band +0) ✓ |
| nonblack_frac_58 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.999973 (Δ to band +0) ✓ |
| channel_std_58 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18917 (Δ +47.19) ✓ |
| lum_span_58 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 200.4384 (Δ to band +0) ✓ |
| mean_lum_59 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.234 (Δ to band +0) ✓ |
| nonblack_frac_59 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999537 (Δ to band +0) ✓ |
| channel_std_59 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18824 (Δ +47.19) ✓ |
| lum_span_59 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 210.0682 (Δ to band +0) ✓ |
| mean_lum_60 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.1841 (Δ to band +0) ✓ |
| nonblack_frac_60 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999537 (Δ to band +0) ✓ |
| channel_std_60 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18723 (Δ +47.19) ✓ |
| lum_span_60 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 204.7874 (Δ to band +0) ✓ |
| mean_lum_61 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.1311 (Δ to band +0) ✓ |
| nonblack_frac_61 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999556 (Δ to band +0) ✓ |
| channel_std_61 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18608 (Δ +47.19) ✓ |
| lum_span_61 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 206.5748 (Δ to band +0) ✓ |
| mean_lum_62 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.0857 (Δ to band +0) ✓ |
| nonblack_frac_62 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999479 (Δ to band +0) ✓ |
| channel_std_62 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.18715 (Δ +47.19) ✓ |
| lum_span_62 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 203.5748 (Δ to band +0) ✓ |
| mean_lum_63 | [12, 245] · inclusive interval | — | 167.2658 (Δ to band +0) ✓ | 128.0586 (Δ to band +0) ✓ |
| nonblack_frac_63 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 0.9999383 (Δ to band +0) ✓ |
| channel_std_63 | 10 · inclusive interval | — | 11.11582 (Δ +1.116) ✓ | 57.19133 (Δ +47.19) ✓ |
| lum_span_63 | [40, 255] · inclusive interval | — | 134 (Δ to band +0) ✓ | 208.7914 (Δ to band +0) ✓ |
| lag_9 | 8 · rel 0.03 | — | — | 8 (Δ +2.864e-12%) ✓ |
| gap_9 | [0.632836, 1.898508] · inclusive interval | — | — | 1.27237 (Δ to band +0) ✓ |
| lag_10 | 8 · rel 0.03 | — | — | 8 (Δ +4.263e-12%) ✓ |
| gap_10 | [0.6299333, 1.8898] · inclusive interval | — | — | 1.249104 (Δ to band +0) ✓ |
| lag_11 | 8 · rel 0.03 | — | — | 8 (Δ +2.864e-12%) ✓ |
| gap_11 | [0.6270325, 1.881098] · inclusive interval | — | — | 1.243305 (Δ to band +0) ✓ |
| lag_12 | 8 · rel 0.03 | — | — | 8 (Δ +1.465e-12%) ✓ |
| gap_12 | [0.6241517, 1.872455] · inclusive interval | — | — | 1.255241 (Δ to band +0) ✓ |
| lag_13 | 8.4985 · rel 0.03 | — | — | 8.474541 (Δ -0.2819%) ✓ |
| gap_13 | [0.6213085, 1.863925] · inclusive interval | — | — | 1.238268 (Δ to band +0) ✓ |
| lag_14 | 8.4985 · rel 0.03 | — | — | 8.564096 (Δ +0.7719%) ✓ |
| gap_14 | [0.618467, 1.855401] · inclusive interval | — | — | 1.183086 (Δ to band +0) ✓ |
| lag_15 | 8.4985 · rel 0.03 | — | — | 8.539135 (Δ +0.4781%) ✓ |
| gap_15 | [0.615645, 1.846935] · inclusive interval | — | — | 1.383582 (Δ to band +0) ✓ |
| lag_16 | 8.4985 · rel 0.03 | — | — | 8.511431 (Δ +0.1522%) ✓ |
| gap_16 | [0.6128596, 1.838579] · inclusive interval | — | — | 1.294227 (Δ to band +0) ✓ |
| lag_17 | 8.4985 · rel 0.03 | — | — | 8.571312 (Δ +0.8568%) ✓ |
| gap_17 | [0.6100758, 1.830227] · inclusive interval | — | — | 1.307716 (Δ to band +0) ✓ |
| lag_18 | 8.4985 · rel 0.03 | — | — | 8.536373 (Δ +0.4456%) ✓ |
| gap_18 | [0.607311, 1.821933] · inclusive interval | — | — | 1.309083 (Δ to band +0) ✓ |
| lag_19 | 8.4985 · rel 0.03 | — | — | 8.556657 (Δ +0.6843%) ✓ |
| gap_19 | [0.6045819, 1.813746] · inclusive interval | — | — | 1.299554 (Δ to band +0) ✓ |
| lag_20 | 8.4985 · rel 0.03 | — | — | 8.565455 (Δ +0.7878%) ✓ |
| gap_20 | [0.6018543, 1.805563] · inclusive interval | — | — | 1.305019 (Δ to band +0) ✓ |
| lag_21 | 8.4985 · rel 0.03 | — | — | 8.534201 (Δ +0.4201%) ✓ |
| gap_21 | [0.5991451, 1.797435] · inclusive interval | — | — | 1.28161 (Δ to band +0) ✓ |
| lag_22 | 8.4985 · rel 0.03 | — | — | 8.53075 (Δ +0.3795%) ✓ |
| gap_22 | [0.5964708, 1.789412] · inclusive interval | — | — | 1.265848 (Δ to band +0) ✓ |
| lag_23 | 8.4985 · rel 0.03 | — | — | 8.532915 (Δ +0.405%) ✓ |
| gap_23 | [0.5937978, 1.781393] · inclusive interval | — | — | 1.264754 (Δ to band +0) ✓ |
| lag_24 | 8.4985 · rel 0.03 | — | — | 8.549744 (Δ +0.603%) ✓ |
| gap_24 | [0.5911592, 1.773477] · inclusive interval | — | — | 1.257841 (Δ to band +0) ✓ |
| lag_25 | 8.4985 · rel 0.03 | — | — | 8.500053 (Δ +0.01828%) ✓ |
| gap_25 | [0.5885218, 1.765565] · inclusive interval | — | — | 1.259481 (Δ to band +0) ✓ |
| lag_26 | 8.4985 · rel 0.03 | — | — | 8.525202 (Δ +0.3142%) ✓ |
| gap_26 | [0.585902, 1.757706] · inclusive interval | — | — | 1.249239 (Δ to band +0) ✓ |
| lag_27 | 8.4985 · rel 0.03 | — | — | 8.545122 (Δ +0.5486%) ✓ |
| gap_27 | [0.5833158, 1.749947] · inclusive interval | — | — | 1.243992 (Δ to band +0) ✓ |
| lag_28 | 8.4985 · rel 0.03 | — | — | 8.579123 (Δ +0.9487%) ✓ |
| gap_28 | [0.5807306, 1.742192] · inclusive interval | — | — | 1.244471 (Δ to band +0) ✓ |
| lag_29 | 8.4985 · rel 0.03 | — | — | 8.573997 (Δ +0.8884%) ✓ |
| gap_29 | [0.5781626, 1.734488] · inclusive interval | — | — | 1.22969 (Δ to band +0) ✓ |
| lag_30 | 8.4985 · rel 0.03 | — | — | 8.583345 (Δ +0.9983%) ✓ |
| gap_30 | [0.5756274, 1.726882] · inclusive interval | — | — | 1.218327 (Δ to band +0) ✓ |
| lag_31 | 8.4985 · rel 0.03 | — | — | 8.52011 (Δ +0.2543%) ✓ |
| gap_31 | [0.5730932, 1.71928] · inclusive interval | — | — | 1.231529 (Δ to band +0) ✓ |
| lag_41 | 0.8 · rel 0.03 | — | — | 0.8 (Δ -2.489e-11%) ✓ |
| gap_41 | 1 · strict upper bound | — | — | 0.1270923 (Δ -0.8729) ✓ |
| lag_42 | 0.8 · rel 0.03 | — | — | 0.8 (Δ -5.265e-11%) ✓ |
| gap_42 | 1 · strict upper bound | — | — | 0.117621 (Δ -0.8824) ✓ |
| lag_43 | 0.8 · rel 0.03 | — | — | 0.8 (Δ -3.877e-11%) ✓ |
| gap_43 | 1 · strict upper bound | — | — | 0.1435465 (Δ -0.8565) ✓ |
| lag_44 | 0.8 · rel 0.03 | — | — | 0.8 (Δ -3.877e-11%) ✓ |
| gap_44 | 1 · strict upper bound | — | — | 0.1310033 (Δ -0.869) ✓ |
| lag_45 | 0.804985 · rel 0.03 | — | — | 0.8164161 (Δ +1.42%) ✓ |
| gap_45 | 1 · strict upper bound | — | — | 0.1394387 (Δ -0.8606) ✓ |
| lag_46 | 0.804985 · rel 0.03 | — | — | 0.8021191 (Δ -0.356%) ✓ |
| gap_46 | 1 · strict upper bound | — | — | 0.007393715 (Δ -0.9926) ✓ |
| lag_47 | 0.804985 · rel 0.03 | — | — | 0.803341 (Δ -0.2042%) ✓ |
| gap_47 | 1 · strict upper bound | — | — | 0.07804062 (Δ -0.922) ✓ |
| lag_48 | 0.804985 · rel 0.03 | — | — | 0.8023361 (Δ -0.3291%) ✓ |
| gap_48 | 1 · strict upper bound | — | — | 0.1283505 (Δ -0.8716) ✓ |
| lag_49 | 0.804985 · rel 0.03 | — | — | 0.8031471 (Δ -0.2283%) ✓ |
| gap_49 | 1 · strict upper bound | — | — | 0.1422702 (Δ -0.8577) ✓ |
| lag_50 | 0.804985 · rel 0.03 | — | — | 0.8021758 (Δ -0.349%) ✓ |
| gap_50 | 1 · strict upper bound | — | — | 0.1320804 (Δ -0.8679) ✓ |
| lag_51 | 0.804985 · rel 0.03 | — | — | 0.8133017 (Δ +1.033%) ✓ |
| gap_51 | 1 · strict upper bound | — | — | 0.1408571 (Δ -0.8591) ✓ |
| lag_52 | 0.804985 · rel 0.03 | — | — | 0.8013981 (Δ -0.4456%) ✓ |
| gap_52 | 1 · strict upper bound | — | — | 0.1146934 (Δ -0.8853) ✓ |
| lag_53 | 0.804985 · rel 0.03 | — | — | 0.804082 (Δ -0.1122%) ✓ |
| gap_53 | 1 · strict upper bound | — | — | 0.1197768 (Δ -0.8802) ✓ |
| lag_54 | 0.804985 · rel 0.03 | — | — | 0.8024099 (Δ -0.3199%) ✓ |
| gap_54 | 1 · strict upper bound | — | — | 0.1339662 (Δ -0.866) ✓ |
| lag_55 | 0.804985 · rel 0.03 | — | — | 0.8040242 (Δ -0.1194%) ✓ |
| gap_55 | 1 · strict upper bound | — | — | 0.1197593 (Δ -0.8802) ✓ |
| lag_56 | 0.804985 · rel 0.03 | — | — | 0.8024249 (Δ -0.318%) ✓ |
| gap_56 | 1 · strict upper bound | — | — | 0.1151799 (Δ -0.8848) ✓ |
| lag_57 | 0.804985 · rel 0.03 | — | — | 0.8021543 (Δ -0.3516%) ✓ |
| gap_57 | 1 · strict upper bound | — | — | 0.1236916 (Δ -0.8763) ✓ |
| lag_58 | 0.804985 · rel 0.03 | — | — | 0.8023977 (Δ -0.3214%) ✓ |
| gap_58 | 1 · strict upper bound | — | — | 0.1131889 (Δ -0.8868) ✓ |
| lag_59 | 0.804985 · rel 0.03 | — | — | 0.8041711 (Δ -0.1011%) ✓ |
| gap_59 | 1 · strict upper bound | — | — | 0.118045 (Δ -0.882) ✓ |
| lag_60 | 0.804985 · rel 0.03 | — | — | 0.8022705 (Δ -0.3372%) ✓ |
| gap_60 | 1 · strict upper bound | — | — | 0.1141699 (Δ -0.8858) ✓ |
| lag_61 | 0.804985 · rel 0.03 | — | — | 0.8097494 (Δ +0.5919%) ✓ |
| gap_61 | 1 · strict upper bound | — | — | 0.1039556 (Δ -0.896) ✓ |
| lag_62 | 0.804985 · rel 0.03 | — | — | 0.8092133 (Δ +0.5253%) ✓ |
| gap_62 | 1 · strict upper bound | — | — | 0.1087599 (Δ -0.8912) ✓ |
| lag_63 | 0.804985 · rel 0.03 | — | — | 0.8022752 (Δ -0.3366%) ✓ |
| gap_63 | 1 · strict upper bound | — | — | 0.1162415 (Δ -0.8838) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

The Isaac source is a 6.0.1 render trace. Compare command, plate, cube and image luminance at the recorded ticks.

<details>
<summary>Isaac-matched numeric deviations for D1-viz</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| frames[k=10000, frame 0].i | 0 | 0 (0.00%) | — |
| frames[k=10000, frame 0].t_s | 1 | 1 (+0.00%) | — |
| frames[k=10000, frame 0].cmd_x_m | 0 | 0 (0.00%) | — |
| frames[k=10000, frame 0].actual_x_m | 0 | 0 (0.00%) | — |
| frames[k=10000, frame 0].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 0].cube_speed_mps | 7.417368e-06 | 0.000998365 (+13359.83%) | — |
| frames[k=10000, frame 0].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 0].backoff_mm | 0 | 0 (0.00%) | — |
| frames[k=10000, frame 0].mean_lum | 156.1227 | 167.5436 (+7.32%) | — |
| frames[k=10000, frame 1].i | 1 | 1 (+0.00%) | — |
| frames[k=10000, frame 1].t_s | 1.233333 | 1.233333 (+0.00%) | — |
| frames[k=10000, frame 1].cmd_x_m | 0.09333333 | 0.09333333 (+0.00%) | — |
| frames[k=10000, frame 1].actual_x_m | 0.08835535 | 0.08533338 (-3.42%) | — |
| frames[k=10000, frame 1].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 1].cube_speed_mps | 7.683034e-06 | 0.000908427 (+11723.80%) | — |
| frames[k=10000, frame 1].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 1].backoff_mm | 4.977978 | 7.999954 (+60.71%) | — |
| frames[k=10000, frame 1].mean_lum | 156.1256 | 167.5157 (+7.30%) | — |
| frames[k=10000, frame 2].i | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 2].t_s | 1.45 | 1.45 (+0.00%) | — |
| frames[k=10000, frame 2].cmd_x_m | 0.18 | 0.18 (+0.00%) | — |
| frames[k=10000, frame 2].actual_x_m | 0.1750221 | 0.172 (-1.73%) | — |
| frames[k=10000, frame 2].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 2].cube_speed_mps | 1.869927e-06 | 0.0007971637 (+42530.73%) | — |
| frames[k=10000, frame 2].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 2].backoff_mm | 4.977949 | 8.000001 (+60.71%) | — |
| frames[k=10000, frame 2].mean_lum | 156.1284 | 167.4855 (+7.27%) | — |
| frames[k=10000, frame 3].i | 3 | 3 (+0.00%) | — |
| frames[k=10000, frame 3].t_s | 1.683333 | 1.683333 (+0.00%) | — |
| frames[k=10000, frame 3].cmd_x_m | 0.2733333 | 0.2733333 (+0.00%) | — |
| frames[k=10000, frame 3].actual_x_m | 0.2683554 | 0.2653333 (-1.13%) | — |
| frames[k=10000, frame 3].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 3].cube_speed_mps | 7.672592e-06 | 0.0006925327 (+8926.06%) | — |
| frames[k=10000, frame 3].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 3].backoff_mm | 4.977934 | 8.000001 (+60.71%) | — |
| frames[k=10000, frame 3].mean_lum | 156.1285 | 167.4571 (+7.26%) | — |
| frames[k=10000, frame 4].i | 4 | 4 (+0.00%) | — |
| frames[k=10000, frame 4].t_s | 1.9 | 1.9 (+0.00%) | — |
| frames[k=10000, frame 4].cmd_x_m | 0.36 | 0.36 (+0.00%) | — |
| frames[k=10000, frame 4].actual_x_m | 0.3550221 | 0.352 (-0.85%) | — |
| frames[k=10000, frame 4].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 4].cube_speed_mps | 1.449414e-05 | 0.000607712 (+4092.81%) | — |
| frames[k=10000, frame 4].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 4].backoff_mm | 4.977927 | 8.000001 (+60.71%) | — |
| frames[k=10000, frame 4].mean_lum | 156.1317 | 167.4234 (+7.23%) | — |
| frames[k=10000, frame 5].i | 5 | 5 (+0.00%) | — |
| frames[k=10000, frame 5].t_s | 2.133333 | 2.133333 (+0.00%) | — |
| frames[k=10000, frame 5].cmd_x_m | 0.4533333 | 0.4533333 (+0.00%) | — |
| frames[k=10000, frame 5].actual_x_m | 0.4483554 | 0.4453333 (-0.67%) | — |
| frames[k=10000, frame 5].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 5].cube_speed_mps | 2.84303e-06 | 0.0005279472 (+18469.88%) | — |
| frames[k=10000, frame 5].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 5].backoff_mm | 4.977927 | 8.000001 (+60.71%) | — |
| frames[k=10000, frame 5].mean_lum | 156.1342 | 167.3971 (+7.21%) | — |
| frames[k=10000, frame 6].i | 6 | 6 (+0.00%) | — |
| frames[k=10000, frame 6].t_s | 2.35 | 2.35 (+0.00%) | — |
| frames[k=10000, frame 6].cmd_x_m | 0.54 | 0.54 (+0.00%) | — |
| frames[k=10000, frame 6].actual_x_m | 0.5350218 | 0.532 (-0.56%) | — |
| frames[k=10000, frame 6].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 6].cube_speed_mps | 7.319569e-06 | 0.0004632848 (+6229.40%) | — |
| frames[k=10000, frame 6].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 6].backoff_mm | 4.978158 | 8.000001 (+60.70%) | — |
| frames[k=10000, frame 6].mean_lum | 156.1361 | 167.3714 (+7.20%) | — |
| frames[k=10000, frame 7].i | 7 | 7 (+0.00%) | — |
| frames[k=10000, frame 7].t_s | 2.583333 | 2.583333 (+0.00%) | — |
| frames[k=10000, frame 7].cmd_x_m | 0.6333333 | 0.6333333 (+0.00%) | — |
| frames[k=10000, frame 7].actual_x_m | 0.6283551 | 0.6253333 (-0.48%) | — |
| frames[k=10000, frame 7].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 7].cube_speed_mps | 2.740691e-06 | 0.0004024767 (+14585.23%) | — |
| frames[k=10000, frame 7].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 7].backoff_mm | 4.978247 | 8.000001 (+60.70%) | — |
| frames[k=10000, frame 7].mean_lum | 156.1343 | 167.3589 (+7.19%) | — |
| frames[k=10000, frame 8].i | 8 | 8 (+0.00%) | — |
| frames[k=10000, frame 8].t_s | 2.8 | 2.8 (+0.00%) | — |
| frames[k=10000, frame 8].cmd_x_m | 0.72 | 0.72 (+0.00%) | — |
| frames[k=10000, frame 8].actual_x_m | 0.7150218 | 0.712 (-0.42%) | — |
| frames[k=10000, frame 8].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=10000, frame 8].cube_speed_mps | 7.698639e-06 | 0.0003531818 (+4487.59%) | — |
| frames[k=10000, frame 8].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 8].backoff_mm | 4.978211 | 8.000001 (+60.70%) | — |
| frames[k=10000, frame 8].mean_lum | 156.1213 | 167.4308 (+7.24%) | — |
| frames[k=10000, frame 9].i | 9 | 9 (+0.00%) | — |
| frames[k=10000, frame 9].t_s | 3.033333 | 3.033333 (+0.00%) | — |
| frames[k=10000, frame 9].cmd_x_m | 0.8133333 | 0.8133333 (+0.00%) | — |
| frames[k=10000, frame 9].actual_x_m | 0.8065103 | 0.8053333 (-0.15%) | — |
| frames[k=10000, frame 9].cube_x_m | 1.006522 | 1 (-0.65%) | — |
| frames[k=10000, frame 9].cube_speed_mps | 0.3390752 | 0.0003068252 (-99.91%) | — |
| frames[k=10000, frame 9].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 9].backoff_mm | 6.823064 | 8.000001 (+17.25%) | — |
| frames[k=10000, frame 9].mean_lum | 156.102 | 167.504 (+7.30%) | — |
| frames[k=10000, frame 10].i | 10 | 10 (+0.00%) | — |
| frames[k=10000, frame 10].t_s | 3.25 | 3.25 (+0.00%) | — |
| frames[k=10000, frame 10].cmd_x_m | 0.9 | 0.9 (+0.00%) | — |
| frames[k=10000, frame 10].actual_x_m | 0.8944715 | 0.8886829 (-0.65%) | — |
| frames[k=10000, frame 10].cube_x_m | 1.094505 | 1.083566 (-1.00%) | — |
| frames[k=10000, frame 10].cube_speed_mps | 0.400036 | 0.394412 (-1.41%) | — |
| frames[k=10000, frame 10].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 10].backoff_mm | 5.528474 | 11.31713 (+104.71%) | — |
| frames[k=10000, frame 10].mean_lum | 156.1012 | 167.5053 (+7.31%) | — |
| frames[k=10000, frame 11].i | 11 | 11 (+0.00%) | — |
| frames[k=10000, frame 11].t_s | 3.483333 | 3.483333 (+0.00%) | — |
| frames[k=10000, frame 11].cmd_x_m | 0.9933333 | 0.9933333 (+0.00%) | — |
| frames[k=10000, frame 11].actual_x_m | 0.9878047 | 0.9817932 (-0.61%) | — |
| frames[k=10000, frame 11].cube_x_m | 1.187839 | 1.176909 (-0.92%) | — |
| frames[k=10000, frame 11].cube_speed_mps | 0.4000574 | 0.4009153 (+0.21%) | — |
| frames[k=10000, frame 11].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 11].backoff_mm | 5.528682 | 11.54016 (+108.73%) | — |
| frames[k=10000, frame 11].mean_lum | 156.1021 | 167.4856 (+7.29%) | — |
| frames[k=10000, frame 12].i | 12 | 12 (+0.00%) | — |
| frames[k=10000, frame 12].t_s | 3.7 | 3.7 (+0.00%) | — |
| frames[k=10000, frame 12].cmd_x_m | 1.08 | 1.08 (-0.00%) | — |
| frames[k=10000, frame 12].actual_x_m | 1.074471 | 1.068455 (-0.56%) | — |
| frames[k=10000, frame 12].cube_x_m | 1.274504 | 1.263788 (-0.84%) | — |
| frames[k=10000, frame 12].cube_speed_mps | 0.3999215 | 0.4010001 (+0.27%) | — |
| frames[k=10000, frame 12].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 12].backoff_mm | 5.529122 | 11.5449 (+108.80%) | — |
| frames[k=10000, frame 12].mean_lum | 156.1017 | 167.4689 (+7.28%) | — |
| frames[k=10000, frame 13].i | 13 | 13 (+0.00%) | — |
| frames[k=10000, frame 13].t_s | 3.933333 | 3.933333 (+0.00%) | — |
| frames[k=10000, frame 13].cmd_x_m | 1.173333 | 1.173333 (+0.00%) | — |
| frames[k=10000, frame 13].actual_x_m | 1.167804 | 1.161788 (-0.52%) | — |
| frames[k=10000, frame 13].cube_x_m | 1.367838 | 1.357354 (-0.77%) | — |
| frames[k=10000, frame 13].cube_speed_mps | 0.3999573 | 0.4009991 (+0.26%) | — |
| frames[k=10000, frame 13].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 13].backoff_mm | 5.528973 | 11.54501 (+108.81%) | — |
| frames[k=10000, frame 13].mean_lum | 156.1028 | 167.4507 (+7.27%) | — |
| frames[k=10000, frame 14].i | 14 | 14 (+0.00%) | — |
| frames[k=10000, frame 14].t_s | 4.15 | 4.15 (+0.00%) | — |
| frames[k=10000, frame 14].cmd_x_m | 1.26 | 1.26 (+0.00%) | — |
| frames[k=10000, frame 14].actual_x_m | 1.254471 | 1.248455 (-0.48%) | — |
| frames[k=10000, frame 14].cube_x_m | 1.454505 | 1.444237 (-0.71%) | — |
| frames[k=10000, frame 14].cube_speed_mps | 0.400036 | 0.400999 (+0.24%) | — |
| frames[k=10000, frame 14].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 14].backoff_mm | 5.528579 | 11.54502 (+108.82%) | — |
| frames[k=10000, frame 14].mean_lum | 156.1008 | 167.4315 (+7.26%) | — |
| frames[k=10000, frame 15].i | 15 | 15 (+0.00%) | — |
| frames[k=10000, frame 15].t_s | 4.383333 | 4.383333 (+0.00%) | — |
| frames[k=10000, frame 15].cmd_x_m | 1.353333 | 1.353333 (+0.00%) | — |
| frames[k=10000, frame 15].actual_x_m | 1.347805 | 1.341788 (-0.45%) | — |
| frames[k=10000, frame 15].cube_x_m | 1.547839 | 1.537804 (-0.65%) | — |
| frames[k=10000, frame 15].cube_speed_mps | 0.4000646 | 0.400999 (+0.23%) | — |
| frames[k=10000, frame 15].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 15].backoff_mm | 5.52831 | 11.54502 (+108.83%) | — |
| frames[k=10000, frame 15].mean_lum | 156.1002 | 167.4111 (+7.25%) | — |
| frames[k=10000, frame 16].i | 16 | 16 (+0.00%) | — |
| frames[k=10000, frame 16].t_s | 4.6 | 4.6 (+0.00%) | — |
| frames[k=10000, frame 16].cmd_x_m | 1.44 | 1.44 (+0.00%) | — |
| frames[k=10000, frame 16].actual_x_m | 1.434471 | 1.428455 (-0.42%) | — |
| frames[k=10000, frame 16].cube_x_m | 1.634504 | 1.624687 (-0.60%) | — |
| frames[k=10000, frame 16].cube_speed_mps | 0.399943 | 0.400999 (+0.26%) | — |
| frames[k=10000, frame 16].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 16].backoff_mm | 5.529346 | 11.54502 (+108.80%) | — |
| frames[k=10000, frame 16].mean_lum | 156.1014 | 167.3976 (+7.24%) | — |
| frames[k=10000, frame 17].i | 17 | 17 (+0.00%) | — |
| frames[k=10000, frame 17].t_s | 4.833333 | 4.833333 (+0.00%) | — |
| frames[k=10000, frame 17].cmd_x_m | 1.533333 | 1.533333 (-0.00%) | — |
| frames[k=10000, frame 17].actual_x_m | 1.527804 | 1.521788 (-0.39%) | — |
| frames[k=10000, frame 17].cube_x_m | 1.727838 | 1.718253 (-0.55%) | — |
| frames[k=10000, frame 17].cube_speed_mps | 0.3999358 | 0.400999 (+0.27%) | — |
| frames[k=10000, frame 17].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 17].backoff_mm | 5.529078 | 11.54502 (+108.81%) | — |
| frames[k=10000, frame 17].mean_lum | 156.0997 | 167.3804 (+7.23%) | — |
| frames[k=10000, frame 18].i | 18 | 18 (+0.00%) | — |
| frames[k=10000, frame 18].t_s | 5.05 | 5.05 (+0.00%) | — |
| frames[k=10000, frame 18].cmd_x_m | 1.62 | 1.62 (+0.00%) | — |
| frames[k=10000, frame 18].actual_x_m | 1.614471 | 1.608455 (-0.37%) | — |
| frames[k=10000, frame 18].cube_x_m | 1.814505 | 1.805136 (-0.52%) | — |
| frames[k=10000, frame 18].cube_speed_mps | 0.4000503 | 0.400999 (+0.24%) | — |
| frames[k=10000, frame 18].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 18].backoff_mm | 5.528684 | 11.54503 (+108.82%) | — |
| frames[k=10000, frame 18].mean_lum | 156.0994 | 167.365 (+7.22%) | — |
| frames[k=10000, frame 19].i | 19 | 19 (+0.00%) | — |
| frames[k=10000, frame 19].t_s | 5.283333 | 5.283333 (+0.00%) | — |
| frames[k=10000, frame 19].cmd_x_m | 1.713333 | 1.713333 (+0.00%) | — |
| frames[k=10000, frame 19].actual_x_m | 1.707805 | 1.701788 (-0.35%) | — |
| frames[k=10000, frame 19].cube_x_m | 1.907839 | 1.898703 (-0.48%) | — |
| frames[k=10000, frame 19].cube_speed_mps | 0.4000646 | 0.400999 (+0.23%) | — |
| frames[k=10000, frame 19].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 19].backoff_mm | 5.528296 | 11.54503 (+108.84%) | — |
| frames[k=10000, frame 19].mean_lum | 156.0995 | 167.3476 (+7.21%) | — |
| frames[k=10000, frame 20].i | 20 | 20 (+0.00%) | — |
| frames[k=10000, frame 20].t_s | 5.5 | 5.5 (+0.00%) | — |
| frames[k=10000, frame 20].cmd_x_m | 1.8 | 1.8 (+0.00%) | — |
| frames[k=10000, frame 20].actual_x_m | 1.794471 | 1.788455 (-0.34%) | — |
| frames[k=10000, frame 20].cube_x_m | 1.994504 | 1.985586 (-0.45%) | — |
| frames[k=10000, frame 20].cube_speed_mps | 0.3999644 | 0.400999 (+0.26%) | — |
| frames[k=10000, frame 20].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 20].backoff_mm | 5.528855 | 11.54503 (+108.81%) | — |
| frames[k=10000, frame 20].mean_lum | 156.0989 | 167.3331 (+7.20%) | — |
| frames[k=10000, frame 21].i | 21 | 21 (+0.00%) | — |
| frames[k=10000, frame 21].t_s | 5.733333 | 5.733333 (+0.00%) | — |
| frames[k=10000, frame 21].cmd_x_m | 1.893333 | 1.893333 (+0.00%) | — |
| frames[k=10000, frame 21].actual_x_m | 1.887804 | 1.881788 (-0.32%) | — |
| frames[k=10000, frame 21].cube_x_m | 2.087837 | 2.079152 (-0.42%) | — |
| frames[k=10000, frame 21].cube_speed_mps | 0.399943 | 0.400999 (+0.26%) | — |
| frames[k=10000, frame 21].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 21].backoff_mm | 5.529302 | 11.54503 (+108.80%) | — |
| frames[k=10000, frame 21].mean_lum | 156.0978 | 167.315 (+7.19%) | — |
| frames[k=10000, frame 22].i | 22 | 22 (+0.00%) | — |
| frames[k=10000, frame 22].t_s | 5.95 | 5.95 (+0.00%) | — |
| frames[k=10000, frame 22].cmd_x_m | 1.98 | 1.98 (+0.00%) | — |
| frames[k=10000, frame 22].actual_x_m | 1.974472 | 1.968455 (-0.30%) | — |
| frames[k=10000, frame 22].cube_x_m | 2.174505 | 2.166035 (-0.39%) | — |
| frames[k=10000, frame 22].cube_speed_mps | 0.4000574 | 0.400999 (+0.24%) | — |
| frames[k=10000, frame 22].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 22].backoff_mm | 5.528431 | 11.54503 (+108.83%) | — |
| frames[k=10000, frame 22].mean_lum | 156.0973 | 167.3009 (+7.18%) | — |
| frames[k=10000, frame 23].i | 23 | 23 (+0.00%) | — |
| frames[k=10000, frame 23].t_s | 6.183333 | 6.183333 (+0.00%) | — |
| frames[k=10000, frame 23].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 23].actual_x_m | 2 | 1.999498 (-0.03%) | — |
| frames[k=10000, frame 23].cube_x_m | 2.20583 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 23].cube_speed_mps | 1.443302e-05 | 4.604823e-05 (+219.05%) | — |
| frames[k=10000, frame 23].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 23].backoff_mm | 0.0003576279 | 0.5024067 (+140383.09%) | — |
| frames[k=10000, frame 23].mean_lum | 156.0987 | 167.2801 (+7.16%) | — |
| frames[k=10000, frame 24].i | 24 | 24 (+0.00%) | — |
| frames[k=10000, frame 24].t_s | 6.4 | 6.4 (+0.00%) | — |
| frames[k=10000, frame 24].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 24].actual_x_m | 2 | 1.999494 (-0.03%) | — |
| frames[k=10000, frame 24].cube_x_m | 2.205829 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 24].cube_speed_mps | 1.445296e-05 | 4.081617e-05 (+182.41%) | — |
| frames[k=10000, frame 24].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 24].backoff_mm | 0.0003576279 | 0.5061543 (+141430.99%) | — |
| frames[k=10000, frame 24].mean_lum | 156.0991 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 25].i | 25 | 25 (+0.00%) | — |
| frames[k=10000, frame 25].t_s | 6.633333 | 6.633333 (+0.00%) | — |
| frames[k=10000, frame 25].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 25].actual_x_m | 2 | 1.999491 (-0.03%) | — |
| frames[k=10000, frame 25].cube_x_m | 2.205829 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 25].cube_speed_mps | 1.444371e-05 | 3.54586e-05 (+145.50%) | — |
| frames[k=10000, frame 25].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 25].backoff_mm | 0.0003576279 | 0.509473 (+142358.96%) | — |
| frames[k=10000, frame 25].mean_lum | 156.0984 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 26].i | 26 | 26 (+0.00%) | — |
| frames[k=10000, frame 26].t_s | 6.85 | 6.85 (+0.00%) | — |
| frames[k=10000, frame 26].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 26].actual_x_m | 2 | 1.999487 (-0.03%) | — |
| frames[k=10000, frame 26].cube_x_m | 2.205829 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 26].cube_speed_mps | 1.447056e-05 | 3.080426e-05 (+112.88%) | — |
| frames[k=10000, frame 26].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 26].backoff_mm | 0.0003576279 | 0.5128674 (+143308.12%) | — |
| frames[k=10000, frame 26].mean_lum | 156.0983 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 27].i | 27 | 27 (+0.00%) | — |
| frames[k=10000, frame 27].t_s | 7.083333 | 7.083333 (+0.00%) | — |
| frames[k=10000, frame 27].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 27].actual_x_m | 2 | 1.999484 (-0.03%) | — |
| frames[k=10000, frame 27].cube_x_m | 2.205829 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 27].cube_speed_mps | 1.444589e-05 | 2.676086e-05 (+85.25%) | — |
| frames[k=10000, frame 27].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 27].backoff_mm | 0.0003576279 | 0.5161998 (+144239.91%) | — |
| frames[k=10000, frame 27].mean_lum | 156.0991 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 28].i | 28 | 28 (+0.00%) | — |
| frames[k=10000, frame 28].t_s | 7.3 | 7.3 (+0.00%) | — |
| frames[k=10000, frame 28].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 28].actual_x_m | 2 | 1.999482 (-0.03%) | — |
| frames[k=10000, frame 28].cube_x_m | 2.205829 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 28].cube_speed_mps | 1.437127e-05 | 2.372026e-05 (+65.05%) | — |
| frames[k=10000, frame 28].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 28].backoff_mm | 0.0003576279 | 0.5183664 (+144845.76%) | — |
| frames[k=10000, frame 28].mean_lum | 156.0979 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 29].i | 29 | 29 (+0.00%) | — |
| frames[k=10000, frame 29].t_s | 7.533333 | 7.533333 (+0.00%) | — |
| frames[k=10000, frame 29].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 29].actual_x_m | 2 | 1.999479 (-0.03%) | — |
| frames[k=10000, frame 29].cube_x_m | 2.205829 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 29].cube_speed_mps | 1.492006e-05 | 2.040064e-05 (+36.73%) | — |
| frames[k=10000, frame 29].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 29].backoff_mm | 0.0003576279 | 0.5205814 (+145465.10%) | — |
| frames[k=10000, frame 29].mean_lum | 156.0982 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 30].i | 30 | 30 (+0.00%) | — |
| frames[k=10000, frame 30].t_s | 7.75 | 7.75 (+0.00%) | — |
| frames[k=10000, frame 30].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 30].actual_x_m | 2 | 1.999478 (-0.03%) | — |
| frames[k=10000, frame 30].cube_x_m | 2.20583 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 30].cube_speed_mps | 1.446641e-05 | 1.808271e-05 (+25.00%) | — |
| frames[k=10000, frame 30].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 30].backoff_mm | 0.0003576279 | 0.5217121 (+145781.28%) | — |
| frames[k=10000, frame 30].mean_lum | 156.0982 | 167.2798 (+7.16%) | — |
| frames[k=10000, frame 31].i | 31 | 31 (+0.00%) | — |
| frames[k=10000, frame 31].t_s | 7.983333 | 7.983333 (+0.00%) | — |
| frames[k=10000, frame 31].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=10000, frame 31].actual_x_m | 2 | 1.999476 (-0.03%) | — |
| frames[k=10000, frame 31].cube_x_m | 2.20583 | 2.199465 (-0.29%) | — |
| frames[k=10000, frame 31].cube_speed_mps | 1.433663e-05 | 1.602816e-05 (+11.80%) | — |
| frames[k=10000, frame 31].k | 10000 | 10000 (+0.00%) | — |
| frames[k=10000, frame 31].backoff_mm | 0.0003576279 | 0.5238289 (+146373.18%) | — |
| frames[k=10000, frame 31].mean_lum | 156.0973 | 167.2798 (+7.16%) | — |
| frames[k=1e+06, frame 0].i | 0 | 0 (0.00%) | — |
| frames[k=1e+06, frame 0].t_s | 1 | 1 (+0.00%) | — |
| frames[k=1e+06, frame 0].cmd_x_m | 0 | 0 (0.00%) | — |
| frames[k=1e+06, frame 0].actual_x_m | 0 | 0 (0.00%) | — |
| frames[k=1e+06, frame 0].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 0].cube_speed_mps | 7.417368e-06 | 0.000998365 (+13359.83%) | — |
| frames[k=1e+06, frame 0].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 0].backoff_mm | 0 | 0 (0.00%) | — |
| frames[k=1e+06, frame 0].mean_lum | 156.1228 | 167.5436 (+7.32%) | — |
| frames[k=1e+06, frame 1].i | 1 | 1 (+0.00%) | — |
| frames[k=1e+06, frame 1].t_s | 1.233333 | 1.233333 (+0.00%) | — |
| frames[k=1e+06, frame 1].cmd_x_m | 0.09333333 | 0.09333333 (+0.00%) | — |
| frames[k=1e+06, frame 1].actual_x_m | 0.09333266 | 0.09253333 (-0.86%) | — |
| frames[k=1e+06, frame 1].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 1].cube_speed_mps | 7.683034e-06 | 0.000908427 (+11723.80%) | — |
| frames[k=1e+06, frame 1].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 1].backoff_mm | 0.0006776055 | 0.8000003 (+117962.85%) | — |
| frames[k=1e+06, frame 1].mean_lum | 156.1267 | 167.512 (+7.29%) | — |
| frames[k=1e+06, frame 2].i | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 2].t_s | 1.45 | 1.45 (+0.00%) | — |
| frames[k=1e+06, frame 2].cmd_x_m | 0.18 | 0.18 (+0.00%) | — |
| frames[k=1e+06, frame 2].actual_x_m | 0.1799994 | 0.1792 (-0.44%) | — |
| frames[k=1e+06, frame 2].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 2].cube_speed_mps | 1.869927e-06 | 0.0007971637 (+42530.73%) | — |
| frames[k=1e+06, frame 2].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 2].backoff_mm | 0.0006484985 | 0.8000003 (+123261.93%) | — |
| frames[k=1e+06, frame 2].mean_lum | 156.1287 | 167.4821 (+7.27%) | — |
| frames[k=1e+06, frame 3].i | 3 | 3 (+0.00%) | — |
| frames[k=1e+06, frame 3].t_s | 1.683333 | 1.683333 (+0.00%) | — |
| frames[k=1e+06, frame 3].cmd_x_m | 0.2733333 | 0.2733333 (+0.00%) | — |
| frames[k=1e+06, frame 3].actual_x_m | 0.2733327 | 0.2725333 (-0.29%) | — |
| frames[k=1e+06, frame 3].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 3].cube_speed_mps | 7.672592e-06 | 0.0006925327 (+8926.06%) | — |
| frames[k=1e+06, frame 3].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 3].backoff_mm | 0.0006779035 | 0.8000003 (+117910.94%) | — |
| frames[k=1e+06, frame 3].mean_lum | 156.1277 | 167.4541 (+7.25%) | — |
| frames[k=1e+06, frame 4].i | 4 | 4 (+0.00%) | — |
| frames[k=1e+06, frame 4].t_s | 1.9 | 1.9 (+0.00%) | — |
| frames[k=1e+06, frame 4].cmd_x_m | 0.36 | 0.36 (+0.00%) | — |
| frames[k=1e+06, frame 4].actual_x_m | 0.3599993 | 0.3592 (-0.22%) | — |
| frames[k=1e+06, frame 4].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 4].cube_speed_mps | 1.449414e-05 | 0.000607712 (+4092.81%) | — |
| frames[k=1e+06, frame 4].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 4].backoff_mm | 0.0006711483 | 0.8000003 (+119098.74%) | — |
| frames[k=1e+06, frame 4].mean_lum | 156.1309 | 167.4204 (+7.23%) | — |
| frames[k=1e+06, frame 5].i | 5 | 5 (+0.00%) | — |
| frames[k=1e+06, frame 5].t_s | 2.133333 | 2.133333 (+0.00%) | — |
| frames[k=1e+06, frame 5].cmd_x_m | 0.4533333 | 0.4533333 (+0.00%) | — |
| frames[k=1e+06, frame 5].actual_x_m | 0.4533327 | 0.4525333 (-0.18%) | — |
| frames[k=1e+06, frame 5].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 5].cube_speed_mps | 2.84303e-06 | 0.0005279472 (+18469.88%) | — |
| frames[k=1e+06, frame 5].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 5].backoff_mm | 0.0006707509 | 0.8000003 (+119169.35%) | — |
| frames[k=1e+06, frame 5].mean_lum | 156.1351 | 167.3932 (+7.21%) | — |
| frames[k=1e+06, frame 6].i | 6 | 6 (+0.00%) | — |
| frames[k=1e+06, frame 6].t_s | 2.35 | 2.35 (+0.00%) | — |
| frames[k=1e+06, frame 6].cmd_x_m | 0.54 | 0.54 (+0.00%) | — |
| frames[k=1e+06, frame 6].actual_x_m | 0.5399993 | 0.5392 (-0.15%) | — |
| frames[k=1e+06, frame 6].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 6].cube_speed_mps | 7.319569e-06 | 0.0004632848 (+6229.40%) | — |
| frames[k=1e+06, frame 6].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 6].backoff_mm | 0.0006937981 | 0.8000003 (+115207.37%) | — |
| frames[k=1e+06, frame 6].mean_lum | 156.1365 | 167.3678 (+7.19%) | — |
| frames[k=1e+06, frame 7].i | 7 | 7 (+0.00%) | — |
| frames[k=1e+06, frame 7].t_s | 2.583333 | 2.583333 (+0.00%) | — |
| frames[k=1e+06, frame 7].cmd_x_m | 0.6333333 | 0.6333333 (+0.00%) | — |
| frames[k=1e+06, frame 7].actual_x_m | 0.6333327 | 0.6325333 (-0.13%) | — |
| frames[k=1e+06, frame 7].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 7].cube_speed_mps | 2.740691e-06 | 0.0004024767 (+14585.23%) | — |
| frames[k=1e+06, frame 7].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 7].backoff_mm | 0.0006635984 | 0.8000003 (+120454.89%) | — |
| frames[k=1e+06, frame 7].mean_lum | 156.1336 | 167.3573 (+7.19%) | — |
| frames[k=1e+06, frame 8].i | 8 | 8 (+0.00%) | — |
| frames[k=1e+06, frame 8].t_s | 2.8 | 2.8 (+0.00%) | — |
| frames[k=1e+06, frame 8].cmd_x_m | 0.72 | 0.72 (+0.00%) | — |
| frames[k=1e+06, frame 8].actual_x_m | 0.7199993 | 0.7192 (-0.11%) | — |
| frames[k=1e+06, frame 8].cube_x_m | 1.000003 | 1 (-0.00%) | — |
| frames[k=1e+06, frame 8].cube_speed_mps | 7.698639e-06 | 0.0003531818 (+4487.59%) | — |
| frames[k=1e+06, frame 8].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 8].backoff_mm | 0.0006866455 | 0.8000003 (+116408.49%) | — |
| frames[k=1e+06, frame 8].mean_lum | 156.1198 | 167.4339 (+7.25%) | — |
| frames[k=1e+06, frame 9].i | 9 | 9 (+0.00%) | — |
| frames[k=1e+06, frame 9].t_s | 3.033333 | 3.033333 (+0.00%) | — |
| frames[k=1e+06, frame 9].cmd_x_m | 0.8133333 | 0.8133333 (+0.00%) | — |
| frames[k=1e+06, frame 9].actual_x_m | 0.8133082 | 0.8085104 (-0.59%) | — |
| frames[k=1e+06, frame 9].cube_x_m | 1.013229 | 1.00266 (-1.04%) | — |
| frames[k=1e+06, frame 9].cube_speed_mps | 0.3681582 | 0.1596244 (-56.64%) | — |
| frames[k=1e+06, frame 9].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 9].backoff_mm | 0.02509435 | 4.822884 (+19119.00%) | — |
| frames[k=1e+06, frame 9].mean_lum | 156.1049 | 167.5031 (+7.30%) | — |
| frames[k=1e+06, frame 10].i | 10 | 10 (+0.00%) | — |
| frames[k=1e+06, frame 10].t_s | 3.25 | 3.25 (+0.00%) | — |
| frames[k=1e+06, frame 10].cmd_x_m | 0.9 | 0.9 (+0.00%) | — |
| frames[k=1e+06, frame 10].actual_x_m | 0.9000112 | 0.8976737 (-0.26%) | — |
| frames[k=1e+06, frame 10].cube_x_m | 1.100639 | 1.09204 (-0.78%) | — |
| frames[k=1e+06, frame 10].cube_speed_mps | 0.4436895 | 0.4035771 (-9.04%) | — |
| frames[k=1e+06, frame 10].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 10].backoff_mm | 0.01118183 | 2.326333 (+20704.58%) | — |
| frames[k=1e+06, frame 10].mean_lum | 156.1028 | 167.5034 (+7.30%) | — |
| frames[k=1e+06, frame 11].i | 11 | 11 (+0.00%) | — |
| frames[k=1e+06, frame 11].t_s | 3.483333 | 3.483333 (+0.00%) | — |
| frames[k=1e+06, frame 11].cmd_x_m | 0.9933333 | 0.9933333 (+0.00%) | — |
| frames[k=1e+06, frame 11].actual_x_m | 0.9933474 | 0.990977 (-0.24%) | — |
| frames[k=1e+06, frame 11].cube_x_m | 1.194197 | 1.185576 (-0.72%) | — |
| frames[k=1e+06, frame 11].cube_speed_mps | 0.4595508 | 0.4009947 (-12.74%) | — |
| frames[k=1e+06, frame 11].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 11].backoff_mm | 0.01407305 | 2.356348 (+16643.69%) | — |
| frames[k=1e+06, frame 11].mean_lum | 156.1032 | 167.4797 (+7.29%) | — |
| frames[k=1e+06, frame 12].i | 12 | 12 (+0.00%) | — |
| frames[k=1e+06, frame 12].t_s | 3.7 | 3.7 (+0.00%) | — |
| frames[k=1e+06, frame 12].cmd_x_m | 1.08 | 1.08 (-0.00%) | — |
| frames[k=1e+06, frame 12].actual_x_m | 1.079969 | 1.077644 (-0.22%) | — |
| frames[k=1e+06, frame 12].cube_x_m | 1.279885 | 1.27246 (-0.58%) | — |
| frames[k=1e+06, frame 12].cube_speed_mps | 0.3441193 | 0.4009991 (+16.53%) | — |
| frames[k=1e+06, frame 12].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 12].backoff_mm | 0.0309515 | 2.355921 (+7511.65%) | — |
| frames[k=1e+06, frame 12].mean_lum | 156.1019 | 167.4617 (+7.28%) | — |
| frames[k=1e+06, frame 13].i | 13 | 13 (+0.00%) | — |
| frames[k=1e+06, frame 13].t_s | 3.933333 | 3.933333 (+0.00%) | — |
| frames[k=1e+06, frame 13].cmd_x_m | 1.173333 | 1.173333 (+0.00%) | — |
| frames[k=1e+06, frame 13].actual_x_m | 1.173303 | 1.170977 (-0.20%) | — |
| frames[k=1e+06, frame 13].cube_x_m | 1.373221 | 1.366026 (-0.52%) | — |
| frames[k=1e+06, frame 13].cube_speed_mps | 0.3435683 | 0.400999 (+16.72%) | — |
| frames[k=1e+06, frame 13].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 13].backoff_mm | 0.03008684 | 2.355928 (+7730.43%) | — |
| frames[k=1e+06, frame 13].mean_lum | 156.1011 | 167.4446 (+7.27%) | — |
| frames[k=1e+06, frame 14].i | 14 | 14 (+0.00%) | — |
| frames[k=1e+06, frame 14].t_s | 4.15 | 4.15 (+0.00%) | — |
| frames[k=1e+06, frame 14].cmd_x_m | 1.26 | 1.26 (+0.00%) | — |
| frames[k=1e+06, frame 14].actual_x_m | 1.260014 | 1.257644 (-0.19%) | — |
| frames[k=1e+06, frame 14].cube_x_m | 1.460871 | 1.45291 (-0.54%) | — |
| frames[k=1e+06, frame 14].cube_speed_mps | 0.4598629 | 0.400999 (-12.80%) | — |
| frames[k=1e+06, frame 14].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 14].backoff_mm | 0.01393795 | 2.35593 (+16802.98%) | — |
| frames[k=1e+06, frame 14].mean_lum | 156.1033 | 167.426 (+7.25%) | — |
| frames[k=1e+06, frame 15].i | 15 | 15 (+0.00%) | — |
| frames[k=1e+06, frame 15].t_s | 4.383333 | 4.383333 (+0.00%) | — |
| frames[k=1e+06, frame 15].cmd_x_m | 1.353333 | 1.353333 (+0.00%) | — |
| frames[k=1e+06, frame 15].actual_x_m | 1.353345 | 1.350977 (-0.17%) | — |
| frames[k=1e+06, frame 15].cube_x_m | 1.553939 | 1.546476 (-0.48%) | — |
| frames[k=1e+06, frame 15].cube_speed_mps | 0.4416749 | 0.400999 (-9.21%) | — |
| frames[k=1e+06, frame 15].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 15].backoff_mm | 0.01158396 | 2.355931 (+20237.87%) | — |
| frames[k=1e+06, frame 15].mean_lum | 156.1021 | 167.4088 (+7.24%) | — |
| frames[k=1e+06, frame 16].i | 16 | 16 (+0.00%) | — |
| frames[k=1e+06, frame 16].t_s | 4.6 | 4.6 (+0.00%) | — |
| frames[k=1e+06, frame 16].cmd_x_m | 1.44 | 1.44 (+0.00%) | — |
| frames[k=1e+06, frame 16].actual_x_m | 1.43997 | 1.437644 (-0.16%) | — |
| frames[k=1e+06, frame 16].cube_x_m | 1.63989 | 1.633359 (-0.40%) | — |
| frames[k=1e+06, frame 16].cube_speed_mps | 0.3467494 | 0.400999 (+15.65%) | — |
| frames[k=1e+06, frame 16].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 16].backoff_mm | 0.0297451 | 2.355932 (+7820.40%) | — |
| frames[k=1e+06, frame 16].mean_lum | 156.1022 | 167.3926 (+7.23%) | — |
| frames[k=1e+06, frame 17].i | 17 | 17 (+0.00%) | — |
| frames[k=1e+06, frame 17].t_s | 4.833333 | 4.833333 (+0.00%) | — |
| frames[k=1e+06, frame 17].cmd_x_m | 1.533333 | 1.533333 (-0.00%) | — |
| frames[k=1e+06, frame 17].actual_x_m | 1.533303 | 1.530977 (-0.15%) | — |
| frames[k=1e+06, frame 17].cube_x_m | 1.733221 | 1.726925 (-0.36%) | — |
| frames[k=1e+06, frame 17].cube_speed_mps | 0.3452949 | 0.400999 (+16.13%) | — |
| frames[k=1e+06, frame 17].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 17].backoff_mm | 0.03043016 | 2.355933 (+7642.10%) | — |
| frames[k=1e+06, frame 17].mean_lum | 156.1014 | 167.3748 (+7.22%) | — |
| frames[k=1e+06, frame 18].i | 18 | 18 (+0.00%) | — |
| frames[k=1e+06, frame 18].t_s | 5.05 | 5.05 (+0.00%) | — |
| frames[k=1e+06, frame 18].cmd_x_m | 1.62 | 1.62 (+0.00%) | — |
| frames[k=1e+06, frame 18].actual_x_m | 1.620013 | 1.617644 (-0.15%) | — |
| frames[k=1e+06, frame 18].cube_x_m | 1.820621 | 1.813809 (-0.37%) | — |
| frames[k=1e+06, frame 18].cube_speed_mps | 0.4428666 | 0.400999 (-9.45%) | — |
| frames[k=1e+06, frame 18].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 18].backoff_mm | 0.01252174 | 2.355934 (+18714.75%) | — |
| frames[k=1e+06, frame 18].mean_lum | 156.1035 | 167.3595 (+7.21%) | — |
| frames[k=1e+06, frame 19].i | 19 | 19 (+0.00%) | — |
| frames[k=1e+06, frame 19].t_s | 5.283333 | 5.283333 (+0.00%) | — |
| frames[k=1e+06, frame 19].cmd_x_m | 1.713333 | 1.713333 (+0.00%) | — |
| frames[k=1e+06, frame 19].actual_x_m | 1.713347 | 1.710977 (-0.14%) | — |
| frames[k=1e+06, frame 19].cube_x_m | 1.914249 | 1.907375 (-0.36%) | — |
| frames[k=1e+06, frame 19].cube_speed_mps | 0.4623182 | 0.400999 (-13.26%) | — |
| frames[k=1e+06, frame 19].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 19].backoff_mm | 0.01386325 | 2.355935 (+16894.11%) | — |
| frames[k=1e+06, frame 19].mean_lum | 156.1026 | 167.3407 (+7.20%) | — |
| frames[k=1e+06, frame 20].i | 20 | 20 (+0.00%) | — |
| frames[k=1e+06, frame 20].t_s | 5.5 | 5.5 (+0.00%) | — |
| frames[k=1e+06, frame 20].cmd_x_m | 1.8 | 1.8 (+0.00%) | — |
| frames[k=1e+06, frame 20].actual_x_m | 1.79997 | 1.797644 (-0.13%) | — |
| frames[k=1e+06, frame 20].cube_x_m | 1.99988 | 1.994258 (-0.28%) | — |
| frames[k=1e+06, frame 20].cube_speed_mps | 0.3540758 | 0.400999 (+13.25%) | — |
| frames[k=1e+06, frame 20].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 20].backoff_mm | 0.03008842 | 2.355936 (+7730.04%) | — |
| frames[k=1e+06, frame 20].mean_lum | 156.1013 | 167.3275 (+7.19%) | — |
| frames[k=1e+06, frame 21].i | 21 | 21 (+0.00%) | — |
| frames[k=1e+06, frame 21].t_s | 5.733333 | 5.733333 (+0.00%) | — |
| frames[k=1e+06, frame 21].cmd_x_m | 1.893333 | 1.893333 (+0.00%) | — |
| frames[k=1e+06, frame 21].actual_x_m | 1.8933 | 1.890977 (-0.12%) | — |
| frames[k=1e+06, frame 21].cube_x_m | 2.093219 | 2.087825 (-0.26%) | — |
| frames[k=1e+06, frame 21].cube_speed_mps | 0.354932 | 0.400999 (+12.98%) | — |
| frames[k=1e+06, frame 21].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 21].backoff_mm | 0.03291925 | 2.355936 (+7056.71%) | — |
| frames[k=1e+06, frame 21].mean_lum | 156.1022 | 167.3089 (+7.18%) | — |
| frames[k=1e+06, frame 22].i | 22 | 22 (+0.00%) | — |
| frames[k=1e+06, frame 22].t_s | 5.95 | 5.95 (+0.00%) | — |
| frames[k=1e+06, frame 22].cmd_x_m | 1.98 | 1.98 (+0.00%) | — |
| frames[k=1e+06, frame 22].actual_x_m | 1.980015 | 1.977644 (-0.12%) | — |
| frames[k=1e+06, frame 22].cube_x_m | 2.180786 | 2.174708 (-0.28%) | — |
| frames[k=1e+06, frame 22].cube_speed_mps | 0.4536088 | 0.400999 (-11.60%) | — |
| frames[k=1e+06, frame 22].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 22].backoff_mm | 0.01468182 | 2.355937 (+15946.63%) | — |
| frames[k=1e+06, frame 22].mean_lum | 156.1021 | 167.2946 (+7.17%) | — |
| frames[k=1e+06, frame 23].i | 23 | 23 (+0.00%) | — |
| frames[k=1e+06, frame 23].t_s | 6.183333 | 6.183333 (+0.00%) | — |
| frames[k=1e+06, frame 23].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 23].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 23].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 23].cube_speed_mps | 1.597016e-05 | 4.65433e-05 (+191.44%) | — |
| frames[k=1e+06, frame 23].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 23].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 23].mean_lum | 156.1019 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 24].i | 24 | 24 (+0.00%) | — |
| frames[k=1e+06, frame 24].t_s | 6.4 | 6.4 (+0.00%) | — |
| frames[k=1e+06, frame 24].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 24].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 24].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 24].cube_speed_mps | 1.456984e-05 | 4.04343e-05 (+177.52%) | — |
| frames[k=1e+06, frame 24].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 24].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 24].mean_lum | 156.1007 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 25].i | 25 | 25 (+0.00%) | — |
| frames[k=1e+06, frame 25].t_s | 6.633333 | 6.633333 (+0.00%) | — |
| frames[k=1e+06, frame 25].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 25].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 25].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 25].cube_speed_mps | 2.870872e-05 | 3.512713e-05 (+22.36%) | — |
| frames[k=1e+06, frame 25].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 25].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 25].mean_lum | 156.1013 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 26].i | 26 | 26 (+0.00%) | — |
| frames[k=1e+06, frame 26].t_s | 6.85 | 6.85 (+0.00%) | — |
| frames[k=1e+06, frame 26].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 26].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 26].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 26].cube_speed_mps | 1.441644e-05 | 3.113615e-05 (+115.98%) | — |
| frames[k=1e+06, frame 26].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 26].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 26].mean_lum | 156.1017 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 27].i | 27 | 27 (+0.00%) | — |
| frames[k=1e+06, frame 27].t_s | 7.083333 | 7.083333 (+0.00%) | — |
| frames[k=1e+06, frame 27].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 27].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 27].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 27].cube_speed_mps | 2.866693e-05 | 2.732263e-05 (-4.69%) | — |
| frames[k=1e+06, frame 27].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 27].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 27].mean_lum | 156.1019 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 28].i | 28 | 28 (+0.00%) | — |
| frames[k=1e+06, frame 28].t_s | 7.3 | 7.3 (+0.00%) | — |
| frames[k=1e+06, frame 28].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 28].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 28].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 28].cube_speed_mps | 2.869741e-05 | 2.349906e-05 (-18.11%) | — |
| frames[k=1e+06, frame 28].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 28].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 28].mean_lum | 156.103 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 29].i | 29 | 29 (+0.00%) | — |
| frames[k=1e+06, frame 29].t_s | 7.533333 | 7.533333 (+0.00%) | — |
| frames[k=1e+06, frame 29].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 29].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 29].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 29].cube_speed_mps | 2.867999e-05 | 2.082921e-05 (-27.37%) | — |
| frames[k=1e+06, frame 29].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 29].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 29].mean_lum | 156.1024 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 30].i | 30 | 30 (+0.00%) | — |
| frames[k=1e+06, frame 30].t_s | 7.75 | 7.75 (+0.00%) | — |
| frames[k=1e+06, frame 30].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 30].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 30].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 30].cube_speed_mps | 2.866693e-05 | 1.791433e-05 (-37.51%) | — |
| frames[k=1e+06, frame 30].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 30].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 30].mean_lum | 156.1018 | 167.2722 (+7.16%) | — |
| frames[k=1e+06, frame 31].i | 31 | 31 (+0.00%) | — |
| frames[k=1e+06, frame 31].t_s | 7.983333 | 7.983333 (+0.00%) | — |
| frames[k=1e+06, frame 31].cmd_x_m | 2 | 2 (+0.00%) | — |
| frames[k=1e+06, frame 31].actual_x_m | 2 | 2 (-0.00%) | — |
| frames[k=1e+06, frame 31].cube_x_m | 2.200018 | 2.207689 (+0.35%) | — |
| frames[k=1e+06, frame 31].cube_speed_mps | 2.876696e-05 | 1.587899e-05 (-44.80%) | — |
| frames[k=1e+06, frame 31].k | 1000000 | 1000000 (+0.00%) | — |
| frames[k=1e+06, frame 31].backoff_mm | 0.0002384186 | 9.995161e-05 (-58.08%) | — |
| frames[k=1e+06, frame 31].mean_lum | 156.1006 | 167.2722 (+7.16%) | — |

</details>

## #209 · Visual and metric acceptance

Scene inventory, pose, dimensions, projection and frame statistics.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `02044fa20b5664854ab267511abb59328e75cdcf`, image `cyc/gazebo:test`, 2026-12-08T01:05:03.313316+00:00.
MuJoCo mujoco 3.12.0, revision `c0a9e19eeda00b50135f34c1be30b5e9c706a412`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:57:42.030496+00:00.

[Gazebo result](../test/results/209.json)
[Isaac recording](../test/isaac_ref/209-visual-metric.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/209.json)
[MuJoCo frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/artifacts/209-frame.png)
[Gazebo frame](../test/results/artifacts/209-frame.png)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| inventory | True · required | True ✓ | True ✓ | True ✓ |
| mean_lum | [12, 245] · inclusive interval | 147.2198 (Δ to band +0) ✓ | 161.9856 (Δ to band +0) ✓ | 88.74539 (Δ to band +0) ✓ |
| nonblack_frac | [0.5, 1] · inclusive interval | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | 0.5986198 (Δ to band +0) ✓ |
| channel_std | 10 · inclusive interval | 32.83087 (Δ +22.83) ✓ | 26.73142 (Δ +16.73) ✓ | 84.10057 (Δ +74.1) ✓ |
| lum_span | [40, 255] · inclusive interval | 177.6798 (Δ to band +0) ✓ | 137 (Δ to band +0) ✓ | 221.8068 (Δ to band +0) ✓ |
| pose_base | [0, 0.002] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| dims_base | [0, 0.01] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| ndc_base | True · required | — | True ✓ | True ✓ |
| pose_mast | [0, 0.002] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| dims_mast | [0, 0.01] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| ndc_mast | True · required | — | True ✓ | True ✓ |
| pose_fork_left | [0, 0.002] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| dims_fork_left | [0, 0.01] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| ndc_fork_left | True · required | — | True ✓ | True ✓ |
| pose_fork_right | [0, 0.002] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| dims_fork_right | [0, 0.01] · inclusive interval | — | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| ndc_fork_right | True · required | — | True ✓ | True ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

Ogre2 scene ambient substitutes for the Isaac dome. Colour and luminance depend on the renderer.

<details>
<summary>Isaac-matched numeric deviations for #209</summary>

Isaac dt = None s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| inventory.cubes | 148 | 148 (+0.00%) | 148 (+0.00%) |
| inventory.lights | 2 | 2 (+0.00%) | 2 (+0.00%) |
| inventory.cameras | 1 | 1 (+0.00%) | 1 (+0.00%) |
| inventory.materials | 5 | 5 (+0.00%) | 5 (+0.00%) |
| frame.mean_lum | 147.2198 | 161.9856 (+10.03%) | 88.74539 (-39.72%) |
| frame.nonblack_frac | 1 | 1 (+0.00%) | 0.5986198 (-40.14%) |
| frame.channel_std | 32.83087 | 26.73142 (-18.58%) | 84.10057 (+156.16%) |
| frame.lum_span | 177.6798 | 137 (-22.90%) | 221.8068 (+24.84%) |

</details>

## #94 · Model A primitive stability

Rigid chassis tracking, bounded clutter, settling and pallet engagement.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `02044fa20b5664854ab267511abb59328e75cdcf`, image `cyc/gazebo:test`, 2026-12-08T01:04:55.116096+00:00.
MuJoCo mujoco 3.12.0, revision `ec9b4606b63311a3682362987173f606c2e521e4`, image `cyc/mujoco-mujoco-scratch-b6b2e543b1e8:test`, 2026-12-08T00:57:46.873457+00:00.

[Gazebo result](../test/results/94.json)
[Isaac recording](../test/isaac_ref/94-modela-stability.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/7fe47cbbfb0f956cea19281684eff2bcb4f7ac87/test/results/94.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| track_pos_max_m | 1e-06 · strict upper bound | 2.639164e-07 (Δ -9.974e-05) ✓ | 5.489476e-12 (Δ -1e-06) ✓ | 1.171777e-07 (Δ -8.828e-07) ✓ |
| track_ang_max_deg | 0.0001 · strict upper bound | 3.415095e-06 (Δ -0.009997) ✓ | 1.619268e-05 (Δ -8.381e-05) ✓ | 4.517917e-07 (Δ -9.955e-05) ✓ |
| z_drift_m | 1e-06 · strict upper bound | 0 (Δ -1e-06) ✓ | 0 (Δ -1e-06) ✓ | 2.522863e-09 (Δ -9.975e-07) ✓ |
| roll_max_deg | 1e-06 · strict upper bound | 0 (Δ -1e-06) ✓ | 0 (Δ -1e-06) ✓ | 2.984683e-08 (Δ -9.702e-07) ✓ |
| pitch_max_deg | 1e-06 · strict upper bound | 0 (Δ -1e-06) ✓ | 0 (Δ -1e-06) ✓ | 7.798688e-08 (Δ -9.22e-07) ✓ |
| pallet | 0.05 · strict upper bound | 2.958593e-05 (Δ -0.04997) ✓ | 0.0003007161 (Δ -0.0497) ✓ | 1.002783e-11 (Δ -0.05) ✓ |
| light_a | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 4.169046e-05 (Δ -0.04996) ✓ | 1.63471e-10 (Δ -0.05) ✓ |
| light_b | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 0.0016357 (Δ -0.04836) ✓ | 1.634315e-10 (Δ -0.05) ✓ |
| medium_a | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 5.759221e-06 (Δ -0.04999) ✓ | 1.287972e-10 (Δ -0.05) ✓ |
| heavy_backstop | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 0.004517256 (Δ -0.04548) ✓ | 9.609626e-11 (Δ -0.05) ✓ |
| baffle_wall | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 1.22902e-07 (Δ -0.05) ✓ | 1.444568e-11 (Δ -0.05) ✓ |
| drop_a | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 8.55568e-06 (Δ -0.04999) ✓ | 1.347243e-10 (Δ -0.05) ✓ |
| drop_b | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 1.111537e-06 (Δ -0.05) ✓ | 1.347582e-10 (Δ -0.05) ✓ |
| drop_c | 0.05 · strict upper bound | 0 (Δ -0.05) ✓ | 1.111857e-06 (Δ -0.05) ✓ | 1.516655e-10 (Δ -0.05) ✓ |
| max_abs_coord | [0, 1000] · inclusive interval | 6.962605 (Δ to band +0) ✓ | 6.751676 (Δ to band +0) ✓ | 6.890888 (Δ to band +0) ✓ |
| pallet_displacement | 0.5 · strict lower bound | 4.805449 (Δ +4.305) ✓ | 4.691094 (Δ +4.191) ✓ | 4.762207 (Δ +4.262) ✓ |
| stable | True · required | True ✓ | True ✓ | True ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

The primitive fixed-link assembly models the unavailable Isaac USD. The pallet mass is assumed to be 15 kg.

<details>
<summary>Isaac-matched numeric deviations for #94</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) |
|---|---|---|---|
| chassis.track_pos_max_m | 2.639164e-07 | 3.130407e-10 (-99.88%) | 3.250687e-05 (+12217.11%) |
| chassis.track_ang_max_deg | 3.415095e-06 | 8.759438e-08 (-97.44%) | 0.0001248611 (+3556.15%) |
| chassis.z_drift_m | 0 | 0 (0.00%) | 6.352998e-07 (undefined (Δ +6.352998e-07)) |
| chassis.roll_max_deg | 0 | 0 (0.00%) | 1.743534e-05 (undefined (Δ +1.743534e-05)) |
| chassis.pitch_max_deg | 0 | 0 (0.00%) | 1.651287e-05 (undefined (Δ +1.651287e-05)) |
| bodies[pallet].settle_speed_mps | 2.958593e-05 | 4.180861e-07 (-98.59%) | 8.417853e-11 (-100.00%) |
| bodies[pallet].displacement_m | 4.805449 | 4.691083 (-2.38%) | 4.781161 (-0.51%) |
| bodies[light_a].settle_speed_mps | 0 | 1.917845e-06 (undefined (Δ +1.917845e-06)) | 5.739306e-10 (undefined (Δ +5.739306e-10)) |
| bodies[light_a].displacement_m | 0.3649741 | 4.183936 (+1046.37%) | 0.2471914 (-32.27%) |
| bodies[light_b].settle_speed_mps | 0 | 2.762148e-07 (undefined (Δ +2.762148e-07)) | 5.744117e-10 (undefined (Δ +5.744117e-10)) |
| bodies[light_b].displacement_m | 0.2991757 | 0.9578916 (+220.18%) | 0.3456842 (+15.55%) |
| bodies[medium_a].settle_speed_mps | 0 | 2.254034e-07 (undefined (Δ +2.254034e-07)) | 3.959015e-10 (undefined (Δ +3.959015e-10)) |
| bodies[medium_a].displacement_m | 1.018634e-06 | 0.002721903 (+267111.18%) | 1.278513e-10 (-99.99%) |
| bodies[heavy_backstop].settle_speed_mps | 0 | 0.009499503 (undefined (Δ +0.009499503)) | 1.075534e-10 (undefined (Δ +1.075534e-10)) |
| bodies[heavy_backstop].displacement_m | 0.3482776 | 0.4805079 (+37.97%) | 0.9177714 (+163.52%) |
| bodies[baffle_wall].settle_speed_mps | 0 | 2.222241e-07 (undefined (Δ +2.222241e-07)) | 3.925073e-11 (undefined (Δ +3.925073e-11)) |
| bodies[baffle_wall].displacement_m | 4.851711e-07 | 3.013178e-06 (+521.05%) | 0.2475162 (+51016166.90%) |
| bodies[drop_a].settle_speed_mps | 0 | 0.0002597299 (undefined (Δ +0.0002597299)) | 4.213949e-10 (undefined (Δ +4.213949e-10)) |
| bodies[drop_a].displacement_m | 0.8337409 | 0.8472951 (+1.63%) | 3.635886e-11 (-100.00%) |
| bodies[drop_b].settle_speed_mps | 0 | 6.673618e-08 (undefined (Δ +6.673618e-08)) | 4.230325e-10 (undefined (Δ +4.230325e-10)) |
| bodies[drop_b].displacement_m | 1.08375 | 1.097278 (+1.25%) | 1.050691e-10 (-100.00%) |
| bodies[drop_c].settle_speed_mps | 0 | 1.87411e-06 (undefined (Δ +1.87411e-06)) | 5.05678e-10 (undefined (Δ +5.05678e-10)) |
| bodies[drop_c].displacement_m | 0.7087409 | 0.7222778 (+1.91%) | 9.079763e-11 (-100.00%) |
| pallet_displacement_m | 4.805449 | 4.691083 (-2.38%) | 4.781161 (-0.51%) |
| max_abs_coord_m | 6.962605 | 6.751635 (-3.03%) | 6.9183 (-0.64%) |

</details>

## Roll-up

| Item | Isaac | Gazebo | MuJoCo | Agreement |
|---|---|---|---|---|
| P0 | N/A (no recording) | PASS | PASS | Recorded engines meet the applicable laws. No recording for Isaac. |
| A-212 | FAIL | PASS | PASS | Isaac deviates on the failed checks above. |
| A-227 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| A-216 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| A-219 | FAIL | PASS | PASS | Isaac deviates on the failed checks above. |
| A-189 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| B-215 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| B-218 | FAIL | PASS | PASS | Isaac deviates on the failed checks above. |
| B-220 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| C-221 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| C-229 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| D1 | FAIL | PASS | PASS | Isaac deviates on the failed checks above. |
| D2 | FAIL | PASS | PASS | Isaac deviates on the failed checks above. |
| D1-viz | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| #209 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
| #94 | PASS | PASS | PASS | Recorded engines meet the applicable laws. |
