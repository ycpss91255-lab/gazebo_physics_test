# Physics comparison

Isaac recording revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
MuJoCo peer revision `bea1736495c3f454a5ad199a2149b3cc6e3cb8e0`.
Gazebo and MuJoCo recording versions, source revisions, images and UTC dates appear below.
Gazebo recording host AMD Ryzen 9 5950X, x86-64 Linux.

## P0 · Velocity semantics

Travel = plate travel − v²/(2μg), within 10%. Teleport travel < 5%.

Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `03b3b69357510de28f8d5d2fe1d85ab5e3b75503`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T03:38:59.367346+00:00.
MuJoCo mujoco 3.12.0, revision `17a16c4d1d5eec0451ce8019fe67ed9c85e89198`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:46:11.098745+00:00.

[Gazebo result](../test/results/P0.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/P0.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| payload_travel_mu_0.2_v_0.5 | 0.9362895 · rel 0.1 | — | 0.9365394 (Δ +0.02669%) ✓ | 0.9355871 (Δ -0.07502%) ✓ |
| payload_travel_mu_0.2_v_1.8 | 2.774312 · rel 0.1 | — | 2.775212 (Δ +0.03244%) ✓ | 2.773329 (Δ -0.03544%) ✓ |
| payload_travel_mu_0.5_v_0.5 | 0.9745158 · rel 0.1 | — | 0.9747657 (Δ +0.02564%) ✓ | 0.9743191 (Δ -0.02018%) ✓ |
| payload_travel_mu_0.5_v_1.8 | 3.269725 · rel 0.1 | — | 3.270625 (Δ +0.02752%) ✓ | 3.270293 (Δ +0.01738%) ✓ |
| teleport_mu_0.2_v_0.5 | 0.05 · strict upper bound | — | 0 (Δ -0.05) ✓ | 2.694401e-06 (Δ -0.05) ✓ |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | — | 0.008357338 (Δ -0.04164) ✓ | 0.02537554 (Δ -0.02462) ✓ |
| teleport_mu_0.5_v_0.5 | 0.05 · strict upper bound | — | 0 (Δ -0.05) ✓ | 2.019701e-05 (Δ -0.04998) ✓ |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | — | 0.01030475 (Δ -0.0397) ✓ | 0.02147867 (Δ -0.02852) ✓ |
| **Law pass** | | **N/A** | **PASS** | **PASS** |

Isaac has no standalone P0 recording. Gazebo uses the same free-link pose and velocity overwrite as B-215, B-218, and B-220.

## A-212 · Single-joint sag

Sag = mg/k within 2%, log slope −1 ±0.02, drift ≤0.001 mm, damping spread ≤1%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `52dbe5c32697b58313f6fe753094adf3e97b12b2`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:04:09.134964+00:00.
MuJoCo mujoco 3.12.0, revision `17a16c4d1d5eec0451ce8019fe67ed9c85e89198`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:46:35.004539+00:00.

[Gazebo result](../test/results/A-212.json)
[Isaac recording](../test/isaac_ref/A-212-sag.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/A-212.json)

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

Isaac’s fit is −1.156. DART’s implicit spring at 1/60 s still gives mg/k. The PhysX-specific high-gain deviation has an unresolved cause.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| points[5000].settled_position_m | 0.280568 | 0.28038 (-0.1%) | 0.28038 (-0.1%) | 0.28038 (-0.1%) |  |
| points[5000].droop_mm | 19.4323 | 19.62 (+1.0%) | 19.62 (+1.0%) | 19.62 (+1.0%) |  |
| points[5000].drift_mm | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |  |
| points[10000].settled_position_m | 0.29037 | 0.29019 (-0.1%) | 0.29019 (-0.1%) | 0.29019 (-0.1%) |  |
| points[10000].droop_mm | 9.63019 | 9.81 (+1.9%) | 9.81 (+1.9%) | 9.81 (+1.9%) |  |
| points[10000].drift_mm | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |  |
| points[100000].stored_stiffness | 100000 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| points[100000].stored_target | 0.3 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| points[100000].dof_index | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| points[100000].settled_position_m | 0.299144 | 0.299019 (-0.0%) | N/A | 0.299019 (-0.0%) | Gazebo explicit PD: unstable (raw 0.145423) |
| points[100000].droop_mm | 0.856447 | 0.981 (+14.5%) | N/A | 0.981 (+14.5%) | Gazebo explicit PD: unstable (raw 154.577) |
| points[100000].drift_mm | 0 | 0 (0.0%) | N/A | 5.55112e-14 (undefined (zero reference)) | Gazebo explicit PD: unstable (raw 166.667) |
| points[500000].stored_stiffness | 500000 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| points[500000].stored_target | 0.3 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| points[500000].dof_index | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| points[500000].settled_position_m | 0.299882 | 0.299804 (-0.0%) | N/A | 0.299804 (-0.0%) | Gazebo explicit PD: unstable (raw 0.333334) |
| points[500000].droop_mm | 0.117528 | 0.1962 (+66.9%) | N/A | 0.1962 (+66.9%) | Gazebo explicit PD: unstable (raw -33.3337) |
| points[500000].drift_mm | 0 | 0 (0.0%) | N/A | 5.55112e-14 (undefined (zero reference)) | Gazebo explicit PD: unstable (raw 166.667) |
| points[1e+06].stored_stiffness | 1e+06 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| points[1e+06].stored_target | 0.3 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| points[1e+06].dof_index | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| points[1e+06].settled_position_m | 0.299962 | 0.299902 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.333334); MuJoCo: unstable (raw 0.000327494) |
| points[1e+06].droop_mm | 0.0378668 | 0.0981 (+159.1%) | N/A | N/A | Gazebo explicit PD: unstable (raw -33.3342); MuJoCo: unstable (raw 299.673) |
| points[1e+06].drift_mm | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 166.667); MuJoCo: unstable (raw 1.13026e+08) |
| damping_control.fixed_stiffness | 1e+06 | 1e+06 (+0.0%) | N/A | 1e+06 (+0.0%) | Gazebo explicit PD: unstable (raw 1e+06) |
| damping_control.damping_factors[0] | 0.25 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| damping_control.damping_factors[1] | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| damping_control.damping_factors[2] | 1 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| damping_control.damping_factors[3] | 2 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| damping_control.points[0.25×,1e+06].settled_position_m | 0.30001 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable (raw -1.04162) |
| damping_control.points[0.25×,1e+06].droop_mm | -0.0104129 | 0.0981 (+1042.1%) | N/A | N/A | Gazebo explicit PD: unstable (raw -33.3342); MuJoCo: unstable (raw 1341.62) |
| damping_control.points[0.25×,1e+06].drift_mm | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 166.667); MuJoCo: unstable (raw 4.87239e+08) |
| damping_control.points[0.5×,1e+06].settled_position_m | 0.299988 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable (raw -419.93) |
| damping_control.points[0.5×,1e+06].droop_mm | 0.0118196 | 0.0981 (+730.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw -33.3342); MuJoCo: unstable (raw 420230) |
| damping_control.points[0.5×,1e+06].drift_mm | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 166.667); MuJoCo: unstable (raw 1.90776e+08) |
| damping_control.points[1×,1e+06].settled_position_m | 0.299962 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable (raw 0.000327494) |
| damping_control.points[1×,1e+06].droop_mm | 0.0378668 | 0.0981 (+159.1%) | N/A | N/A | Gazebo explicit PD: unstable (raw -33.3342); MuJoCo: unstable (raw 299.673) |
| damping_control.points[1×,1e+06].drift_mm | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 166.667); MuJoCo: unstable (raw 1.13026e+08) |
| damping_control.points[2×,1e+06].settled_position_m | 0.299939 | N/A | N/A | 0.299902 (-0.0%) | Gazebo explicit PD: unstable |
| damping_control.points[2×,1e+06].droop_mm | 0.061202 | 0.0981 (+60.3%) | N/A | 0.0981 (+60.3%) | Gazebo explicit PD: unstable (raw -33.3342) |
| damping_control.points[2×,1e+06].drift_mm | 0 | 0 (0.0%) | N/A | 5.55112e-14 (undefined (zero reference)) | Gazebo explicit PD: unstable (raw 166.667) |
| damping_control.droop_spread_mm | 0.071615 | 5.55112e-14 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 3.07437e-06); MuJoCo: unstable (raw 420230) |
| loglog_slope | -1.15592 | -1 (+13.5%) | N/A | N/A | Gazebo explicit PD: unstable |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at damping_control, damping_control.points[0.25×,1e+06], damping_control.points[0.5×,1e+06], damping_control.points[1×,1e+06], damping_control.points[2×,1e+06], loglog_slope, points[100000], points[1e+06], points[500000] |
| — | — | — | — | — | MuJoCo: unstable evidence at damping_control.points[0.25×,1e+06], damping_control.points[0.5×,1e+06], damping_control.points[1×,1e+06], points[1e+06] |

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

At Isaac’s 1/60 s step, MuJoCo’s explicit drive is unstable at k = 1e6 for damping factors 0.25, 0.5 and 1. The 2× case settles to mg/k.

MuJoCo reported solver instability at gains 1e+06. Those resets leave no comparable measurement.

## A-212 load lane (#184)

A 10 kg payload transmits its weight through contact to a 0.1 kg lift. The predicted droop is the total weight divided by stiffness, with a 2% band.

| Quantity | Isaac | Gazebo (DART) | MuJoCo | Law prediction | Verdict |
|---|---:|---:|---:|---:|---|
| L2.5 droop at 100,000 N/m (mm) | 0.992 | 0.99081 | 0.99081 | 0.99081 ±2% | All pass |
| L3 droop at 5,000 N/m (mm) | 19.72 | 19.81620 | 19.81620 | 19.81620 ±2% | All pass |
| Mean payload contact force (N) | no record | 98.1 | 98.1 | 98.1 ±2% | Gazebo and MuJoCo pass |

Isaac droop values are the #184 revalidation values in the R8 handoff.

## A-227 · Serial-joint sag

Sag = supported weight / k within 5%. Held joints move >1 mm and return within 0.05 mm.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `a138d9f5ce5590b372ae367f71dcc4c271f501a5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:45:35.381339+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:43.337684+00:00.

[Gazebo result](../test/results/A-227.json)
[Isaac recording](../test/isaac_ref/A-227-multijoint.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/A-227.json)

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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| chain.per_joint[0].supported_mass_kg | 15 | 15 (+0.0%) | N/A | 15 (+0.0%) | Gazebo explicit PD: unstable (raw 15) |
| chain.per_joint[0].settled_position_m | -0.0303505 | -0.02943 (+3.0%) | N/A | -0.02943 (+3.0%) | Gazebo explicit PD: unstable (raw -23904.1) |
| chain.per_joint[0].sag_mm | 30.3505 | 29.43 (-3.0%) | N/A | 29.43 (-3.0%) | Gazebo explicit PD: unstable (raw 2.39041e+07) |
| chain.per_joint[0].drift_mm | 0 | 0 (0.0%) | N/A | 0 (0.0%) | Gazebo explicit PD: unstable (raw 1.33216e+08) |
| chain.per_joint[1].supported_mass_kg | 10 | 10 (+0.0%) | N/A | 10 (+0.0%) | Gazebo explicit PD: unstable (raw 10) |
| chain.per_joint[1].settled_position_m | -0.0200469 | -0.01962 (+2.1%) | N/A | -0.01962 (+2.1%) | Gazebo explicit PD: unstable (raw -23442) |
| chain.per_joint[1].sag_mm | 20.0469 | 19.62 (-2.1%) | N/A | 19.62 (-2.1%) | Gazebo explicit PD: unstable (raw 2.3442e+07) |
| chain.per_joint[1].drift_mm | 0 | 0 (0.0%) | N/A | 0 (0.0%) | Gazebo explicit PD: unstable (raw 2.46947e+08) |
| chain.per_joint[2].supported_mass_kg | 5 | 5 (+0.0%) | N/A | 5 (+0.0%) | Gazebo explicit PD: unstable (raw 5) |
| chain.per_joint[2].settled_position_m | -0.00980922 | -0.00981 (-0.0%) | N/A | -0.00981 (-0.0%) | Gazebo explicit PD: unstable (raw 48342.3) |
| chain.per_joint[2].sag_mm | 9.80922 | 9.81 (+0.0%) | N/A | 9.81 (+0.0%) | Gazebo explicit PD: unstable (raw -4.83423e+07) |
| chain.per_joint[2].drift_mm | 0 | 0 (0.0%) | N/A | 0 (0.0%) | Gazebo explicit PD: unstable (raw 1.62666e+08) |
| chain.cumulative_tip_error_mm | 60.2067 | 58.86 (-2.2%) | -996224 (-1654773.4%) | 58.86 (-2.2%) |  |
| chain.sum_of_predicted_mm | 58.86 | 58.86 (+0.0%) | 58.86 (+0.0%) | 58.86 (+0.0%) |  |
| chain.accumulation_ratio | 1.02288 | 1 (-2.2%) | -16925.3 (-1654773.4%) | 1 (-2.2%) |  |
| coupling.moved_from_m | -0.0303505 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| coupling.moved_target_m | 0.5 | 0.5 (+0.0%) | N/A | 0.5 (+0.0%) | Gazebo explicit PD: unstable (raw 0.5) |
| coupling.moved_settled_m | 0.469629 | 0.47057 (+0.2%) | N/A | 0.47057 (+0.2%) | Gazebo explicit PD: unstable (raw 56431.7) |
| coupling.moved_reached_mm_short | 30.3712 | 29.43 (-3.1%) | N/A | 29.43 (-3.1%) | Gazebo explicit PD: unstable (raw -5.64312e+07) |
| coupling.held_joints[0].held_target_m | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| coupling.held_joints[0].resting_position_m | -0.0200469 | -0.01962 (+2.1%) | N/A | -0.01962 (+2.1%) | Gazebo explicit PD: unstable (raw -23442) |
| coupling.held_joints[0].peak_transient_deviation_mm | 45.2321 | 36.0103 (-20.4%) | N/A | 43.9212 (-2.9%) | Gazebo explicit PD: unstable (raw 1.58273e+08) |
| coupling.held_joints[0].peak_at_step | 3 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| coupling.held_joints[0].residual_deviation_mm | 0.00225008 | 6.93889e-15 (-100.0%) | N/A | 3.46945e-15 (-100.0%) | Gazebo explicit PD: unstable (raw 7.71663e+07) |
| coupling.held_joints[0].peak_at_time_s | 0.0666667 | 0.0666667 (+0.0%) | N/A | 0.0666667 (+0.0%) | Gazebo explicit PD: unstable (raw 7.38333) |
| coupling.held_joints[1].held_target_m | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| coupling.held_joints[1].resting_position_m | -0.00980922 | -0.00981 (-0.0%) | N/A | -0.00981 (-0.0%) | Gazebo explicit PD: unstable (raw 48342.3) |
| coupling.held_joints[1].peak_transient_deviation_mm | 29.0982 | 22.3858 (-23.1%) | N/A | 28.2946 (-2.8%) | Gazebo explicit PD: unstable (raw 1.56993e+08) |
| coupling.held_joints[1].peak_at_step | 3 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| coupling.held_joints[1].residual_deviation_mm | 0.00190921 | 1.73472e-15 (-100.0%) | N/A | 3.46945e-15 (-100.0%) | Gazebo explicit PD: unstable (raw 3.93471e+07) |
| coupling.held_joints[1].peak_at_time_s | 0.0666667 | 0.0666667 (+0.0%) | N/A | 0.0666667 (+0.0%) | Gazebo explicit PD: unstable (raw 5.35) |
| coupling.max_peak_transient_deviation_mm | 45.2321 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| coupling.max_residual_deviation_mm | 0.00225008 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at chain.per_joint[0], chain.per_joint[1], chain.per_joint[2], coupling |

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

Transient peaks are resolved at 1 ms and can differ from Isaac's 1/60 s values.

## A-216 · Trajectory tracking

Sine RMS matches the linear ODE within 10%, with decade slope −0.5 ±0.1.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:15.881085+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:45.554710+00:00.

[Gazebo result](../test/results/A-216.json)
[Isaac recording](../test/isaac_ref/A-216-tracking.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/A-216.json)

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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| stiffness_sweep[28647.8898].step.step_rad | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].step.settled_rad | 0.499999 | 0.5 (+0.0%) | N/A | 0.5 (+0.0%) | Gazebo explicit PD: unstable (raw -850884) |
| stiffness_sweep[28647.8898].step.steady_state_error_rad | 5.36442e-07 | 0 (-100.0%) | N/A | 0 (-100.0%) | Gazebo explicit PD: unstable (raw 850884) |
| stiffness_sweep[28647.8898].step.steady_state_error_mrad | 0.000536442 | 0 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 8.50884e+08) |
| stiffness_sweep[28647.8898].step.residual_drift_mrad | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.77778e+09) |
| stiffness_sweep[28647.8898].step.overshoot_rad | -5.36442e-07 | 0 (+100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 538005) |
| stiffness_sweep[28647.8898].step.overshoot_frac | -1.07288e-06 | 0 (+100.0%) | N/A | 0 (+100.0%) | Gazebo explicit PD: unstable (raw 1.07601e+06) |
| stiffness_sweep[28647.8898].step.settle_step | 6 | 8 (+33.3%) | N/A | 4 (-33.3%) | Gazebo explicit PD: unstable (raw 180) |
| stiffness_sweep[28647.8898].sine.amp_rad | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].sine.freq_hz | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].sine.sine_steps | 240 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].sine.max_tracking_error_rad | 0.0328407 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].sine.max_tracking_error_mrad | 32.8407 | 44.1477 (+34.4%) | N/A | 18.2176 (-44.5%) | Gazebo explicit PD: unstable (raw 2.23977e+09) |
| stiffness_sweep[28647.8898].sine.rms_tracking_error_rad | 0.0229285 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].sine.rms_tracking_error_mrad | 22.9285 | 30.7362 (+34.1%) | N/A | 12.7662 (-44.3%) | Gazebo explicit PD: unstable (raw 1.62881e+09) |
| stiffness_sweep[28647.8898].sine.amplitude_ratio | 0.996054 | 0.993819 (-0.2%) | N/A | 0.99829 (+0.2%) | Gazebo explicit PD: unstable (raw 2.64816e-10) |
| stiffness_sweep[28647.8898].sine.phase_lag_rad | 0.0523599 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[28647.8898].sine.phase_lag_deg | 3 | 5.06408 (+68.8%) | N/A | 2.08747 (-30.4%) | Gazebo explicit PD: unstable (raw -90.4517) |
| stiffness_sweep[286478.898].step.step_rad | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].step.settled_rad | 0.5 | 0.5 (+0.0%) | N/A | 0.5 (+0.0%) | Gazebo explicit PD: unstable (raw 1.46772e+06) |
| stiffness_sweep[286478.898].step.steady_state_error_rad | 2.08616e-07 | 0 (-100.0%) | N/A | -3.98015e-13 (-100.0%) | Gazebo explicit PD: unstable (raw -1.46772e+06) |
| stiffness_sweep[286478.898].step.steady_state_error_mrad | 0.000208616 | 0 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw -1.46772e+09) |
| stiffness_sweep[286478.898].step.residual_drift_mrad | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.77778e+09) |
| stiffness_sweep[286478.898].step.overshoot_rad | -2.08616e-07 | 0 (+100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.7709e+06) |
| stiffness_sweep[286478.898].step.overshoot_frac | -4.17233e-07 | 0 (+100.0%) | N/A | 0.859037 (+205889343.1%) | Gazebo explicit PD: unstable (raw 5.5418e+06) |
| stiffness_sweep[286478.898].step.settle_step | 2 | 3 (+50.0%) | N/A | 24 (+1100.0%) | Gazebo explicit PD: unstable (raw 180) |
| stiffness_sweep[286478.898].sine.amp_rad | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].sine.freq_hz | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].sine.sine_steps | 240 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].sine.max_tracking_error_rad | 0.00507915 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].sine.max_tracking_error_mrad | 5.07915 | 14.0322 (+176.3%) | N/A | 25.6976 (+405.9%) | Gazebo explicit PD: unstable (raw 2.76402e+09) |
| stiffness_sweep[286478.898].sine.rms_tracking_error_rad | 0.00357155 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].sine.rms_tracking_error_mrad | 3.57155 | 9.84241 (+175.6%) | N/A | 8.75386 (+145.1%) | Gazebo explicit PD: unstable (raw 1.95448e+09) |
| stiffness_sweep[286478.898].sine.amplitude_ratio | 0.999631 | 0.998875 (-0.1%) | N/A | 1.00005 (+0.0%) | Gazebo explicit PD: unstable (raw 3.70134e-10) |
| stiffness_sweep[286478.898].sine.phase_lag_rad | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| stiffness_sweep[286478.898].sine.phase_lag_deg | 0 | 1.60764 (undefined (zero reference)) | N/A | -1.39 (undefined (zero reference)) | Gazebo explicit PD: unstable (raw 66.9631) |
| stiffness_sweep[2864788.98].step.step_rad | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].step.settled_rad | 0.5 | 0.5 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1.38044e+06); MuJoCo: unstable (raw 193.415) |
| stiffness_sweep[2864788.98].step.steady_state_error_rad | -1.19209e-07 | 0 (+100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw -1.38044e+06); MuJoCo: unstable (raw -192.915) |
| stiffness_sweep[2864788.98].step.steady_state_error_mrad | -0.000119209 | 0 (+100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw -1.38044e+09); MuJoCo: unstable |
| stiffness_sweep[2864788.98].step.residual_drift_mrad | 0 | 0 (0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.77778e+09); MuJoCo: unstable |
| stiffness_sweep[2864788.98].step.overshoot_rad | 1.78814e-06 | 0 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.72726e+06); MuJoCo: unstable |
| stiffness_sweep[2864788.98].step.overshoot_frac | 3.57628e-06 | 0 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 5.45452e+06); MuJoCo: unstable (raw 2788.86) |
| stiffness_sweep[2864788.98].step.settle_step | 0 | 2 (undefined (zero reference)) | N/A | N/A | Gazebo explicit PD: unstable (raw 180); MuJoCo: unstable (raw 180) |
| stiffness_sweep[2864788.98].sine.amp_rad | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].sine.freq_hz | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].sine.sine_steps | 240 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].sine.max_tracking_error_rad | 0.00010654 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].sine.max_tracking_error_mrad | 0.10654 | 4.44051 (+4067.9%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.67674e+09); MuJoCo: unstable (raw 1.39464e+06) |
| stiffness_sweep[2864788.98].sine.rms_tracking_error_rad | 7.50305e-05 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].sine.rms_tracking_error_mrad | 0.0750305 | 3.12313 (+4062.5%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1.89409e+09); MuJoCo: unstable (raw 429706) |
| stiffness_sweep[2864788.98].sine.amplitude_ratio | 0.999994 | 0.999728 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 3.70306e-10); MuJoCo: unstable (raw 2787.7) |
| stiffness_sweep[2864788.98].sine.phase_lag_rad | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable |
| stiffness_sweep[2864788.98].sine.phase_lag_deg | 0 | 0.508754 (undefined (zero reference)) | N/A | N/A | Gazebo explicit PD: unstable (raw 67.4286); MuJoCo: unstable (raw 13.0196) |
| repeatability.runs | 3 | 3 (+0.0%) | 3 (+0.0%) | 3 (+0.0%) |  |
| repeatability.rms_spread_mrad | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |  |
| repeatability.ss_spread_mrad | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |  |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at stiffness_sweep[28647.8898], stiffness_sweep[286478.898], stiffness_sweep[2864788.98] |
| — | — | — | — | — | MuJoCo: unstable evidence at stiffness_sweep[2864788.98] |

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

Isaac 6.2.0 uses effective damping ratio 7.57 and a coarser step.
Isaac 6.2.0 uses effective damping ratio 7.57 and a coarser step.
Uses Isaac's stored angular gains converted to SI and the recorded overdamping.

MuJoCo reported solver instability at gains 2.86479e+06. Those resets leave no comparable measurement.

## A-219 · Drive limits

Drive force = min(mg, Fmax) within 1%. Position settles and peaks within 2 mm of the upper limit.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `a138d9f5ce5590b372ae367f71dcc4c271f501a5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:45:40.755886+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:46.105401+00:00.

[Gazebo result](../test/results/A-219.json)
[Isaac recording](../test/isaac_ref/A-219-limits.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/A-219.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| held_0 | True · must hold | True ✓ | True ✓ | True ✓ |
| hold_droop_0 | 0.981 · rel 0.02 | 0.8564889 (Δ -12.69%) ✗ | 0.981 (Δ +2.929e-11%) ✓ | 0.981 (Δ -1.599e-11%) ✓ |
| drive_force_0 | 98.1 · rel 0.01 | N/A (Isaac measured the joint reaction) | 98.1 (Δ +0%) ✓ | 98.1 (Δ +0%) ✓ |
| held_1 | True · must hold | True ✓ | True ✓ | True ✓ |
| hold_droop_1 | 0.981 · rel 0.02 | 0.8564889 (Δ -12.69%) ✗ | 0.981 (Δ +2.929e-11%) ✓ | 0.981 (Δ -3.296e-11%) ✓ |
| drive_force_1 | 98.1 · rel 0.01 | N/A (Isaac measured the joint reaction) | 98.1 (Δ +0%) ✓ | 98.1 (Δ +0%) ✓ |
| lower_limit | [-2.005, -1.995] · inclusive interval | -1.999998 (Δ to band +0) ✓ | -2 (Δ to band +0) ✓ | -2.000207 (Δ to band +0) ✓ |
| drive_force_2 | 49.05 · rel 0.01 | N/A (Isaac measured the joint reaction) | 49.05 (Δ +8.882e-13%) ✓ | 49.05 (Δ -3.331e-14%) ✓ |
| settled_limit | [0.498, 0.502] · inclusive interval | 0.5013219 (Δ to band +0) ✓ | 0.5 (Δ to band +0) ✓ | 0.5000061 (Δ to band +0) ✓ |
| peak_limit | [0, 2] · inclusive interval | 1.328588 (Δ to band +0) ✓ | 6.194689e-08 (Δ to band +0) ✓ | 0.2838488 (Δ to band +0) ✓ |
| low_velocity_limit | [0, 0.315] · inclusive interval | 0.3267208 (Δ to band +0.01172) ✗ | 0.3 (Δ to band +0) ✓ | — |
| high_velocity_limit | 3.15 · strict lower bound | 69.06216 (Δ +65.91) ✓ | 76.28431 (Δ +73.13) ✓ | — |
| iteration_independence | None · DART Dantzig is a direct solver | 0.09807944 (Δ to band +0) ✓ | N/A (DART Dantzig is a direct solver) | 0 (Δ to band +0) ✓ |
| effort_source_0 | True · required | — | True ✓ | True ✓ |
| effort_source_1 | True · required | — | True ✓ | True ✓ |
| effort_source_2 | True · required | — | True ✓ | True ✓ |
| velocity_limit | None · MuJoCo has no joint velocity limit | — | — | N/A (MuJoCo has no joint velocity limit) |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac deviates on hold droop. PhysX drive behavior is a hypothesis. Its reported force includes the limit reaction.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| effort_clamp.points[1e+06N].max_force_N | 1e+06 | 1e+06 (+0.0%) | N/A | 1e+06 (+0.0%) | Gazebo explicit PD: unstable (raw 1e+06) |
| effort_clamp.points[1e+06N].max_force_vs_load | 10193.7 | 10193.7 (+0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 10193.7) |
| effort_clamp.points[1e+06N].stored_max_force | 1e+06 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| effort_clamp.points[1e+06N].load_force_N | 98.1 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| effort_clamp.points[1e+06N].target_m | 0.5 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| effort_clamp.points[1e+06N].settled_position_m | 0.499144 | 0.499019 (-0.0%) | N/A | 0.499019 (-0.0%) | Gazebo explicit PD: unstable (raw 14.0782) |
| effort_clamp.points[1e+06N].droop_mm | 0.856489 | 0.981 (+14.5%) | N/A | 0.981 (+14.5%) | Gazebo explicit PD: unstable (raw -13578.2) |
| effort_clamp.points[1e+06N].measured_effort_N | 98.1 | N/A | N/A | N/A | Gazebo explicit PD: unstable |
| effort_clamp.points[117.72N].max_force_N | 117.72 | 117.72 (+0.0%) | 117.72 (+0.0%) | 117.72 (+0.0%) |  |
| effort_clamp.points[117.72N].max_force_vs_load | 1.2 | 1.2 (+0.0%) | 1.2 (+0.0%) | N/A |  |
| effort_clamp.points[117.72N].settled_position_m | 0.499144 | 0.499019 (-0.0%) | 0.497982 (-0.2%) | 0.499019 (-0.0%) |  |
| effort_clamp.points[117.72N].droop_mm | 0.856489 | 0.981 (+14.5%) | 2.01826 (+135.6%) | 0.981 (+14.5%) |  |
| effort_clamp.points[49.05N].max_force_N | 49.05 | N/A | 49.05 (-0.0%) | 49.05 (+0.0%) |  |
| effort_clamp.points[49.05N].max_force_vs_load | 0.5 | N/A | 0.5 (-0.0%) | N/A |  |
| effort_clamp.points[49.05N].settled_position_m | -2 | N/A | -2 (-0.0%) | -2.00046 (-0.0%) |  |
| effort_clamp.points[49.05N].droop_mm | 2500 | N/A | 2500 (+0.0%) | 2500.46 (+0.0%) |  |
| velocity_clamp.high_limit_peak_velocity_mps | 69.0622 | 37.5 (-45.7%) | 129.128 (+87.0%) | N/A |  |
| velocity_clamp.low_limit_peak_velocity_mps | 0.326721 | 0.3 (-8.2%) | 0.3 (-8.2%) | N/A |  |
| velocity_clamp.low_limit_setting_mps | 0.3 | 0.3 (+0.0%) | 0.3 (+0.0%) | N/A |  |
| position_limit.upper_limit_m | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) | N/A |  |
| position_limit.commanded_target_m | 2 | 2 (+0.0%) | 2 (+0.0%) | N/A |  |
| position_limit.settled_position_m | 0.501322 | 0.5 (-0.3%) | 0.5 (-0.3%) | 1.03536 (+106.5%) |  |
| position_limit.peak_position_m | 0.501329 | 0.5 (-0.3%) | 0.5 (-0.3%) | 2.1871 (+336.3%) |  |
| position_limit.overshoot_past_limit_mm | 1.32859 | 6.55867e-07 (-100.0%) | 5.05283e-06 (-100.0%) | 1687.1 (+126884.2%) |  |
| position_limit.settled_error_from_limit_mm | 1.32191 | 5.85554e-07 (-100.0%) | 4.16394e-06 (-100.0%) | 535.364 (+40399.2%) |  |
| solver_iterations.droop_spread_mm | 0.0980794 | N/A | N/A | 0 (-100.0%) |  |
| solver_iterations.points[1].settled_position_m | 0.480568 | N/A | N/A | 0.48038 (-0.0%) |  |
| solver_iterations.points[1].droop_mm | 19.4319 | N/A | N/A | 19.62 (+1.0%) |  |
| solver_iterations.points[1].drift_mm | 0 | N/A | N/A | 0 (0.0%) |  |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at effort_clamp.points[1e+06N] |

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

The passive spring tests equilibrium droop without an actuator effort cap.

MuJoCo has no native velocity clamp. Joint-stop and constraint-solver semantics differ.

## A-189 · Gain units

SI read-back equals config within 10⁻⁶ relative. Load / deflection equals stiffness within 1%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:25.389479+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:43.448058+00:00.

[Gazebo result](../test/results/A-189.json)
[Isaac recording](../test/isaac_ref/A-189-gain.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/A-189.json)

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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| cases[import_path,hinge,800].stored_K | 800 | 800 (-0.0%) | 800 (-0.0%) |
| cases[import_path,hinge,800].stored_D | 40 | 40 (+0.0%) | 40 (+0.0%) |
| cases[runtime_apply_path,hinge,800].stored_K | 800 | 800 (-0.0%) | 800 (-0.0%) |
| cases[runtime_apply_path,hinge,800].stored_D | 40 | 40 (+0.0%) | 40 (+0.0%) |
| cases[import_path,hinge,180].stored_K | 180 | 180 (-0.0%) | 180 (-0.0%) |
| cases[import_path,hinge,180].stored_D | 90 | 90 (-0.0%) | 90 (-0.0%) |
| cases[runtime_apply_path,hinge,180].stored_K | 180 | 180 (-0.0%) | 180 (-0.0%) |
| cases[runtime_apply_path,hinge,180].stored_D | 90 | 90 (-0.0%) | 90 (-0.0%) |
| cases[drive_limits,slide,800].stored_K | 800 | N/A | 800 (+0.0%) |

MuJoCo stages expose SI gains. Isaac angular readback is converted to SI before computing deviation.

## B-215 · L2 pose tracking

Position <10⁻⁶ m, angle <10⁻⁴°, with contact on all shapes.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:35.831428+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:47.973507+00:00.

[Gazebo result](../test/results/B-215.json)
[Isaac recording](../test/isaac_ref/B-215-hold.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/B-215.json)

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
| velocity_leaf_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.408809e-10, 5.169769e-09, 5999] ✓ | [3.63486e-11, 7.81869e-08, 5959] ✓ |
| velocity_leaf_link_finite | True · finite | — | True ✓ | True ✓ |
| velocity_internal_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.40881e-10, 5.169767e-09, 5999] ✓ | [3.646921e-11, 6.329519e-08, 5979] ✓ |
| velocity_internal_link_finite | True · finite | — | True ✓ | True ✓ |
| velocity_base_link_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.408804e-10, 7.499909e-09, 5999] ✓ | [3.665831e-11, 5.822187e-09, 5959] ✓ |
| velocity_base_link_finite | True · finite | — | True ✓ | True ✓ |
| velocity_odd_shape_pose | [1e-06, 0.0001, 0] · position and angle strictly below bounds, contact frames > 0 | — | [1.342608e-10, 9.326744e-09, 6000] ✓ | [3.701638e-11, 1.961018e-08, 5957] ✓ |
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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| lanes[teleport].shapes[leaf].max_position_error_m | 6.10103e-08 | 1.57009e-16 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[leaf].max_angle_error_deg | 4.51775e-06 | 4.58706e-14 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[leaf].contact_frames | 16 | 11 (-31.2%) | 17 (+6.2%) |
| lanes[teleport].shapes[leaf].pusher_final_z_m | 0.0599999 | 0.0465158 (-22.5%) | 0.0597242 (-0.5%) |
| lanes[teleport].shapes[internal].max_position_error_m | 1.27689e-07 | 9.15513e-16 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[internal].max_angle_error_deg | 4.51775e-06 | 4.58706e-14 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[internal].contact_frames | 18 | 16 (-11.1%) | 19 (+5.6%) |
| lanes[teleport].shapes[internal].pusher_final_z_m | 0.0599998 | 0.0257007 (-57.2%) | 0.0597242 (-0.5%) |
| lanes[teleport].shapes[base].max_position_error_m | 2.40394e-07 | 1.98603e-15 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[base].max_angle_error_deg | 4.51775e-06 | 4.58706e-14 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[base].contact_frames | 40 | 33 (-17.5%) | 40 (+0.0%) |
| lanes[teleport].shapes[base].pusher_final_z_m | 0.0600001 | -0.00458435 (-107.6%) | 0.0597242 (-0.5%) |
| lanes[teleport].shapes[odd].max_position_error_m | 4.61006e-07 | 3.63672e-15 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[odd].max_angle_error_deg | 4.51775e-06 | 4.58706e-14 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].shapes[odd].contact_frames | 25 | 17 (-32.0%) | 27 (+8.0%) |
| lanes[teleport].shapes[odd].pusher_final_z_m | 0.0599999 | 0.0597275 (-0.5%) | 0.0597242 (-0.5%) |

Uses the recorded zero-velocity pose setter and the same height proxy for contact frames.

## B-218 · L2 carry speed

Critical speed = √(2μgL), L = 1.1 m. Carried lag = v²/(2μg), both within 10%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `03b3b69357510de28f8d5d2fe1d85ab5e3b75503`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T03:38:43.998467+00:00.
MuJoCo mujoco 3.12.0, revision `e53ed69fb720b31709f4446338eb3b816ff422e3`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T03:37:19.285603+00:00.

[Gazebo result](../test/results/B-218.json)
[Isaac recording](../test/isaac_ref/B-218-carry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/B-218.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| critical_speed_mu_0.2 | 2.077595 · bracket within 10% | [1.8, 2.4] ✓ | [1.973715, 2.025655] ✓ | [1.921775, 1.973715] ✓ |
| slip_mu_0.2_v_0.6 | 0.09174312 · rel 0.1 | 0.08731968 (Δ -4.822%) ✓ | 0.09144327 (Δ -0.3268%) ✓ | 0.09307056 (Δ +1.447%) ✓ |
| slip_mu_0.2_v_1.2 | 0.3669725 · rel 0.1 | 0.3609512 (Δ -1.641%) ✓ | 0.3663727 (Δ -0.1634%) ✓ | 0.3716902 (Δ +1.286%) ✓ |
| slip_mu_0.2_v_1.8 | 0.8256881 · rel 0.1 | 0.8239892 (Δ -0.2058%) ✓ | 0.8247882 (Δ -0.109%) ✓ | 0.8389313 (Δ +1.604%) ✓ |
| critical_speed_mu_0.5 | 3.284966 · bracket within 10% | [3, 3.6] ✓ | [3.038593, 3.120717] ✓ | [3.038593, 3.120717] ✓ |
| slip_mu_0.5_v_1.2 | 0.146789 · rel 0.1 | 0.1376059 (Δ -6.256%) ✓ | 0.1461895 (Δ -0.4084%) ✓ | 0.1473432 (Δ +0.3775%) ✓ |
| slip_mu_0.5_v_1.8 | 0.3302752 · rel 0.1 | 0.3176215 (Δ -3.831%) ✓ | 0.3293753 (Δ -0.2725%) ✓ | 0.3322924 (Δ +0.6108%) ✓ |
| slip_mu_0.5_v_2.4 | 0.587156 · rel 0.1 | 0.5723536 (Δ -2.521%) ✓ | 0.5859563 (Δ -0.2043%) ✓ | 0.5913997 (Δ +0.7228%) ✓ |
| slip_mu_0.5_v_3 | 0.9174312 · rel 0.1 | 0.9024356 (Δ -1.635%) ✓ | 0.9159314 (Δ -0.1635%) ✓ | 0.9259024 (Δ +0.9234%) ✓ |
| critical_speed_mu_1.0 | None · Coulomb law outside sliding regime | N/A (Coulomb law outside sliding regime) | N/A (Coulomb law outside sliding regime) | N/A (Coulomb law outside sliding regime) |
| regime_mu_1.0_v_0.18 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_0.6 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_1.2 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_1.8 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_2.4 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_3 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_3.6 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.5 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | tip ✓ |
| regime_mu_1.0_v_6 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| regime_mu_1.0_v_12 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | slide ✓ |
| friction_monotonic | True · required | True ✓ | True ✓ | True ✓ |
| teleport_control | None · Isaac result contains no teleport lane | N/A (Isaac result contains no teleport lane) | — | — |
| bracket_width_mu_0.2 | 0.1038797 · at most 5% of critical speed | — | 0.05193987 (Δ -0.05194) ✓ | 0.05193987 (Δ -0.05194) ✓ |
| slip_mu_0.2_v_1.7659555 | 0.79475 · rel 0.1 | — | 0.793867 (Δ -0.1111%) ✓ | 0.8076598 (Δ +1.624%) ✓ |
| slip_mu_0.2_v_1.8178954 | 0.8421875 · rel 0.1 | — | 0.8412787 (Δ -0.1079%) ✓ | 0.8552879 (Δ +1.556%) ✓ |
| slip_mu_0.2_v_1.8698353 | 0.891 · rel 0.1 | — | 0.890065 (Δ -0.1049%) ✓ | 0.9067582 (Δ +1.769%) ✓ |
| slip_mu_0.2_v_1.9217752 | 0.9411875 · rel 0.1 | — | 0.9402267 (Δ -0.1021%) ✓ | 0.9570161 (Δ +1.682%) ✓ |
| slip_mu_0.2_v_1.973715 | 0.99275 · rel 0.1 | — | 0.9878448 (Δ -0.4941%) ✓ | — |
| bracket_width_mu_0.5 | 0.1642483 · at most 5% of critical speed | — | 0.08212414 (Δ -0.08212) ✓ | 0.08212414 (Δ -0.08212) ✓ |
| slip_mu_0.5_v_2.7922209 | 0.79475 · rel 0.1 | — | 0.7933541 (Δ -0.1756%) ✓ | 0.8016781 (Δ +0.8717%) ✓ |
| slip_mu_0.5_v_2.874345 | 0.8421875 · rel 0.1 | — | 0.84075 (Δ -0.1707%) ✓ | 0.8497421 (Δ +0.897%) ✓ |
| slip_mu_0.5_v_2.9564692 | 0.891 · rel 0.1 | — | 0.8895219 (Δ -0.1659%) ✓ | 0.8990631 (Δ +0.905%) ✓ |
| slip_mu_0.5_v_3.0385933 | 0.9411875 · rel 0.1 | — | 0.9396684 (Δ -0.1614%) ✓ | 0.9508996 (Δ +1.032%) ✓ |
| regime_mu_1.0_v_3.9487967 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.0649377 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.1810788 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.2972199 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.413361 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.529502 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.6456431 | slide or tip · pitch threshold 10° | — | slide ✓ | slide ✓ |
| regime_mu_1.0_v_4.7617842 | slide or tip · pitch threshold 10° | — | slide ✓ | slide ✓ |
| regime_mu_1.0_v_4.8779253 | slide or tip · pitch threshold 10° | — | slide ✓ | slide ✓ |
| regime_mu_1.0_v_4.9940664 | slide or tip · pitch threshold 10° | — | slide ✓ | slide ✓ |
| regime_mu_1.0_v_5.1102074 | slide or tip · pitch threshold 10° | — | slide ✓ | slide ✓ |
| teleport_mu_0.2_v_0.6 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 2.84%) ✓ | 2.919259e-11 (Δ -0.05) (full sweep 0.323%) ✓ |
| teleport_mu_0.2_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.329%) ✓ | 2.300682e-12 (Δ -0.05) (full sweep 0.0398%) ✓ |
| teleport_mu_0.5_v_0.6 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 8.29%) ✓ | 1.931901e-11 (Δ -0.05) (full sweep 0.577%) ✓ |
| teleport_mu_0.5_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.416%) ✓ | 2.128439e-12 (Δ -0.05) (full sweep 0.27%) ✓ |
| teleport_mu_1.0_v_0.6 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 8.29%) ✓ | 3.562161e-13 (Δ -0.05) (full sweep 1.22%) ✓ |
| teleport_mu_1.0_v_1.8 | 0.05 · strict upper bound | — | 0 (Δ -0.05) (full sweep 0.385%) ✓ | 3.955179e-14 (Δ -0.05) (full sweep 0.277%) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

| μ | Predicted critical speed (m/s) | Isaac bracket (m/s) | Gazebo bracket (m/s) |
|---|---|---|---|
| 0.2 | 2.07759 | [1.8, 2.4] (-13.4%, +15.5%) | [1.973715, 2.025655] (-5.0%, -2.5%) |
| 0.5 | 3.28497 | [3, 3.6] (-8.7%, +9.6%) | [3.038593, 3.120717] (-7.5%, -5.0%) |
| 1.0 | N/A (tipping regime) | N/A (orientation unavailable) | See pitch cases above |

### B-218 teleport phase trace

The static control sends a pose command at every step. Gazebo applies it as a free-group pose update. The plate reports zero speed in each control, and the payload stays at its starting x while the nominal footprint is fully supported. [Gazebo Sim 8.11.0 source](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2450)

The 0.6 m/s, μ = 0.5 run records the following checkpoints.

| Event | Time since motion start (s) | Plate travel (m) | Payload travel (m) | Payload z (m) | Payload vx (m/s) | Pitch (°) | Plate contact |
|---|---:|---:|---:|---:|---:|---:|---|
| Nominal footprint reaches trailing edge | 1.501 | 0.9006 | +0.000000 | 0.80000 | 4.142467e-19 | 7.321085e-18 | True |
| First vx below −0.01 m/s | 1.690 | 1.0140 | -0.000085 | 0.79998 | -0.01000167 | -0.04865339 | True |
| Payload drops below support height | 1.800 | 1.0800 | -0.011759 | 0.78973 | -0.225139 | -6.994899 | False |
| Payload approaches the ground | 2.178 | 1.3068 | -0.146230 | 0.10431 | -1.30419 | -87.91081 | False |
| Last constant-speed sample | 5.000 | 3.0000 | -0.248846 | 0.10000 | 1.106973e-06 | -90.00006 | False |

Backward motion develops as the payload tips over the moving edge, then continues through the fall and landing. The formal check uses maximum horizontal excursion during top support divided by plate travel. The complete-sweep excursion is informational.

At μ = 1 the payload reaches the tipping threshold. The pinned Isaac recording has no orientation or teleport control.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| half_length_m | 1.1 | 1.1 (+0.0%) | N/A |
| pairs[0.2μ,0.18m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,0.18m/s].lag_m | 0.00685701 | 0.00683407 (-0.3%) | 0.00866708 (+26.4%) |
| pairs[0.2μ,0.18m/s].plate_travel_m | 0.9 | 0.9 (+0.0%) | 0.9 (+0.0%) |
| pairs[0.2μ,0.18m/s].payload_travel_m | 0.893143 | 0.893166 (+0.0%) | 0.891333 (-0.2%) |
| pairs[0.2μ,0.18m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799971 (-0.0%) |
| pairs[0.2μ,0.6m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,0.6m/s].lag_m | 0.0873197 | 0.087246 (-0.1%) | 0.0888251 (+1.7%) |
| pairs[0.2μ,0.6m/s].plate_travel_m | 3 | 3 (-0.0%) | 3 (-0.0%) |
| pairs[0.2μ,0.6m/s].payload_travel_m | 2.91268 | 2.91275 (+0.0%) | 2.91117 (-0.1%) |
| pairs[0.2μ,0.6m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799906 (-0.0%) |
| pairs[0.2μ,1.2m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,1.2m/s].lag_m | 0.360951 | 0.360682 (-0.1%) | 0.362487 (+0.4%) |
| pairs[0.2μ,1.2m/s].plate_travel_m | 6 | 6 (-0.0%) | 6 (-0.0%) |
| pairs[0.2μ,1.2m/s].payload_travel_m | 5.63905 | 5.63932 (+0.0%) | 5.63751 (-0.0%) |
| pairs[0.2μ,1.2m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799709 (-0.0%) |
| pairs[0.2μ,1.8m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,1.8m/s].lag_m | 0.823989 | 0.823354 (-0.1%) | 0.827608 (+0.4%) |
| pairs[0.2μ,1.8m/s].plate_travel_m | 9 | 9 (-0.0%) | 9 (-0.0%) |
| pairs[0.2μ,1.8m/s].payload_travel_m | 8.17601 | 8.17665 (+0.0%) | 8.17239 (-0.0%) |
| pairs[0.2μ,1.8m/s].payload_final_z_m | 0.8 | 0.79991 (-0.0%) | 0.799367 (-0.1%) |
| pairs[0.2μ,2.4m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,2.4m/s].lag_m | 11.2574 | 11.204 (-0.5%) | 11.0581 (-1.8%) |
| pairs[0.2μ,2.4m/s].plate_travel_m | 12 | 12 (-0.0%) | 12 (-0.0%) |
| pairs[0.2μ,2.4m/s].payload_travel_m | 0.742632 | 0.796033 (+7.2%) | 0.941867 (+26.8%) |
| pairs[0.2μ,2.4m/s].payload_final_z_m | 0.1 | 0.0788536 (-21.1%) | 0.0999527 (-0.0%) |
| pairs[0.2μ,3m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,3m/s].lag_m | 14.4083 | 14.3306 (-0.5%) | 14.5873 (+1.2%) |
| pairs[0.2μ,3m/s].plate_travel_m | 15 | 15 (-0.0%) | 15 (+0.0%) |
| pairs[0.2μ,3m/s].payload_travel_m | 0.591745 | 0.669436 (+13.1%) | 0.412713 (-30.3%) |
| pairs[0.2μ,3m/s].payload_final_z_m | 0.1 | 0.0756617 (-24.3%) | 0.0999527 (-0.0%) |
| pairs[0.2μ,3.6m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,3.6m/s].lag_m | 17.5193 | 17.4126 (-0.6%) | 17.7384 (+1.3%) |
| pairs[0.2μ,3.6m/s].plate_travel_m | 18 | 18 (-0.0%) | 18 (+0.0%) |
| pairs[0.2μ,3.6m/s].payload_travel_m | 0.480665 | 0.587407 (+22.2%) | 0.261631 (-45.6%) |
| pairs[0.2μ,3.6m/s].payload_final_z_m | 0.1 | 0.0792348 (-20.8%) | 0.0999527 (-0.0%) |
| pairs[0.2μ,4.5m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,4.5m/s].lag_m | 22.0762 | 21.9865 (-0.4%) | 22.1 (+0.1%) |
| pairs[0.2μ,4.5m/s].plate_travel_m | 22.5 | 22.5 (-0.0%) | 22.5 (+0.0%) |
| pairs[0.2μ,4.5m/s].payload_travel_m | 0.423814 | 0.513525 (+21.2%) | 0.39999 (-5.6%) |
| pairs[0.2μ,4.5m/s].payload_final_z_m | 0.1 | 0.0653676 (-34.6%) | 0.0999527 (-0.0%) |
| pairs[0.2μ,6m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,6m/s].lag_m | 29.6711 | 29.6298 (-0.1%) | 29.8565 (+0.6%) |
| pairs[0.2μ,6m/s].plate_travel_m | 30 | 30 (-0.0%) | 30 (+0.0%) |
| pairs[0.2μ,6m/s].payload_travel_m | 0.328907 | 0.370224 (+12.6%) | 0.143501 (-56.4%) |
| pairs[0.2μ,6m/s].payload_final_z_m | 0.1 | 0.0699528 (-30.0%) | 0.0999527 (-0.0%) |
| pairs[0.2μ,12m/s].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| pairs[0.2μ,12m/s].lag_m | 59.922 | 59.9143 (-0.0%) | 59.6383 (-0.5%) |
| pairs[0.2μ,12m/s].plate_travel_m | 60 | 60 (-0.0%) | 60 (+0.0%) |
| pairs[0.2μ,12m/s].payload_travel_m | 0.0780293 | 0.0857361 (+9.9%) | 0.361663 (+363.5%) |
| pairs[0.2μ,12m/s].payload_final_z_m | 0.1 | 0.0566197 (-43.4%) | 0.0999527 (-0.0%) |
| pairs[0.5μ,0.18m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,0.18m/s].lag_m | 0.00201782 | 0.00191364 (-5.2%) | 0.00250282 (+24.0%) |
| pairs[0.5μ,0.18m/s].plate_travel_m | 0.9 | 0.9 (+0.0%) | 0.9 (+0.0%) |
| pairs[0.5μ,0.18m/s].payload_travel_m | 0.897982 | 0.898086 (+0.0%) | 0.897497 (-0.1%) |
| pairs[0.5μ,0.18m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799953 (-0.0%) |
| pairs[0.5μ,0.6m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,0.6m/s].lag_m | 0.0320339 | 0.0319136 (-0.4%) | 0.0320634 (+0.1%) |
| pairs[0.5μ,0.6m/s].plate_travel_m | 3 | 3 (-0.0%) | 3 (-0.0%) |
| pairs[0.5μ,0.6m/s].payload_travel_m | 2.96797 | 2.96809 (+0.0%) | 2.96794 (-0.0%) |
| pairs[0.5μ,0.6m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799953 (-0.0%) |
| pairs[0.5μ,1.2m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,1.2m/s].lag_m | 0.137606 | 0.137456 (-0.1%) | 0.139085 (+1.1%) |
| pairs[0.5μ,1.2m/s].plate_travel_m | 6 | 6 (-0.0%) | 6 (-0.0%) |
| pairs[0.5μ,1.2m/s].payload_travel_m | 5.86239 | 5.86254 (+0.0%) | 5.86091 (-0.0%) |
| pairs[0.5μ,1.2m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799953 (-0.0%) |
| pairs[0.5μ,1.8m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,1.8m/s].lag_m | 0.317621 | 0.3173 (-0.1%) | 0.317799 (+0.1%) |
| pairs[0.5μ,1.8m/s].plate_travel_m | 9 | 9 (-0.0%) | 9 (-0.0%) |
| pairs[0.5μ,1.8m/s].payload_travel_m | 8.68238 | 8.6827 (+0.0%) | 8.6822 (-0.0%) |
| pairs[0.5μ,1.8m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799953 (-0.0%) |
| pairs[0.5μ,2.4m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,2.4m/s].lag_m | 0.572354 | 0.571916 (-0.1%) | 0.573355 (+0.2%) |
| pairs[0.5μ,2.4m/s].plate_travel_m | 12 | 12 (-0.0%) | 12 (-0.0%) |
| pairs[0.5μ,2.4m/s].payload_travel_m | 11.4276 | 11.4281 (+0.0%) | 11.4266 (-0.0%) |
| pairs[0.5μ,2.4m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799953 (-0.0%) |
| pairs[0.5μ,3m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,3m/s].lag_m | 0.902436 | 0.901706 (-0.1%) | 0.903105 (+0.1%) |
| pairs[0.5μ,3m/s].plate_travel_m | 15 | 15 (-0.0%) | 15 (-0.0%) |
| pairs[0.5μ,3m/s].payload_travel_m | 14.0976 | 14.0983 (+0.0%) | 14.0969 (-0.0%) |
| pairs[0.5μ,3m/s].payload_final_z_m | 0.8 | 0.799909 (-0.0%) | 0.799953 (-0.0%) |
| pairs[0.5μ,3.6m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,3.6m/s].lag_m | 16.7251 | 16.7206 (-0.0%) | 16.6783 (-0.3%) |
| pairs[0.5μ,3.6m/s].plate_travel_m | 18 | 18 (-0.0%) | 18 (+0.0%) |
| pairs[0.5μ,3.6m/s].payload_travel_m | 1.27486 | 1.27935 (+0.4%) | 1.32173 (+3.7%) |
| pairs[0.5μ,3.6m/s].payload_final_z_m | 0.1 | 0.0887544 (-11.2%) | 0.0999527 (-0.0%) |
| pairs[0.5μ,4.5m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,4.5m/s].lag_m | 21.5974 | 21.5781 (-0.1%) | 21.8821 (+1.3%) |
| pairs[0.5μ,4.5m/s].plate_travel_m | 22.5 | 22.5 (-0.0%) | 22.5 (+0.0%) |
| pairs[0.5μ,4.5m/s].payload_travel_m | 0.902626 | 0.921851 (+2.1%) | 0.617898 (-31.5%) |
| pairs[0.5μ,4.5m/s].payload_final_z_m | 0.1 | 0.0848371 (-15.2%) | 0.0999527 (-0.0%) |
| pairs[0.5μ,6m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,6m/s].lag_m | 29.419 | 29.3843 (-0.1%) | 29.08 (-1.2%) |
| pairs[0.5μ,6m/s].plate_travel_m | 30 | 30 (-0.0%) | 30 (+0.0%) |
| pairs[0.5μ,6m/s].payload_travel_m | 0.580994 | 0.615696 (+6.0%) | 0.919988 (+58.3%) |
| pairs[0.5μ,6m/s].payload_final_z_m | 0.1 | 0.0896482 (-10.4%) | 0.0999527 (-0.0%) |
| pairs[0.5μ,12m/s].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| pairs[0.5μ,12m/s].lag_m | 59.6627 | 59.5924 (-0.1%) | 57.1588 (-4.2%) |
| pairs[0.5μ,12m/s].plate_travel_m | 60 | 60 (-0.0%) | 60 (+0.0%) |
| pairs[0.5μ,12m/s].payload_travel_m | 0.337293 | 0.40763 (+20.9%) | 2.84121 (+742.4%) |
| pairs[0.5μ,12m/s].payload_final_z_m | 0.1 | 0.0854867 (-14.5%) | 0.0999527 (-0.0%) |
| pairs[1μ,0.18m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,0.18m/s].lag_m | 0.000283616 | 0.000275011 (-3.0%) | 0.000420458 (+48.2%) |
| pairs[1μ,0.18m/s].plate_travel_m | 0.9 | 0.9 (+0.0%) | 0.9 (+0.0%) |
| pairs[1μ,0.18m/s].payload_travel_m | 0.899716 | 0.899725 (+0.0%) | 0.89958 (-0.0%) |
| pairs[1μ,0.18m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799724 (-0.0%) |
| pairs[1μ,0.6m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,0.6m/s].lag_m | 0.012799 | 0.0136591 (+6.7%) | 0.0141229 (+10.3%) |
| pairs[1μ,0.6m/s].plate_travel_m | 3 | 3 (-0.0%) | 3 (-0.0%) |
| pairs[1μ,0.6m/s].payload_travel_m | 2.9872 | 2.98634 (-0.0%) | 2.98588 (-0.0%) |
| pairs[1μ,0.6m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799724 (-0.0%) |
| pairs[1μ,1.2m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,1.2m/s].lag_m | 0.0622012 | 0.0638272 (+2.6%) | 0.06054 (-2.7%) |
| pairs[1μ,1.2m/s].plate_travel_m | 6 | 6 (-0.0%) | 6 (-0.0%) |
| pairs[1μ,1.2m/s].payload_travel_m | 5.9378 | 5.93617 (-0.0%) | 5.93946 (+0.0%) |
| pairs[1μ,1.2m/s].payload_final_z_m | 0.8 | 0.799912 (-0.0%) | 0.799724 (-0.0%) |
| pairs[1μ,1.8m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,1.8m/s].lag_m | 0.146915 | 0.150651 (+2.5%) | 0.136727 (-6.9%) |
| pairs[1μ,1.8m/s].plate_travel_m | 9 | 9 (-0.0%) | 9 (-0.0%) |
| pairs[1μ,1.8m/s].payload_travel_m | 8.85308 | 8.84935 (-0.0%) | 8.86327 (+0.1%) |
| pairs[1μ,1.8m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799723 (-0.0%) |
| pairs[1μ,2.4m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,2.4m/s].lag_m | 0.265154 | 0.274911 (+3.7%) | 0.263618 (-0.6%) |
| pairs[1μ,2.4m/s].plate_travel_m | 12 | 12 (-0.0%) | 12 (-0.0%) |
| pairs[1μ,2.4m/s].payload_travel_m | 11.7348 | 11.7251 (-0.1%) | 11.7364 (+0.0%) |
| pairs[1μ,2.4m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799724 (-0.0%) |
| pairs[1μ,3m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,3m/s].lag_m | 0.411918 | 0.43623 (+5.9%) | 0.407022 (-1.2%) |
| pairs[1μ,3m/s].plate_travel_m | 15 | 15 (-0.0%) | 15 (-0.0%) |
| pairs[1μ,3m/s].payload_travel_m | 14.5881 | 14.5638 (-0.2%) | 14.593 (+0.0%) |
| pairs[1μ,3m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799724 (-0.0%) |
| pairs[1μ,3.6m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,3.6m/s].lag_m | 0.579356 | 0.634601 (+9.5%) | 0.61365 (+5.9%) |
| pairs[1μ,3.6m/s].plate_travel_m | 18 | 18 (-0.0%) | 18 (-0.0%) |
| pairs[1μ,3.6m/s].payload_travel_m | 17.4206 | 17.3654 (-0.3%) | 17.3864 (-0.2%) |
| pairs[1μ,3.6m/s].payload_final_z_m | 0.8 | 0.799911 (-0.0%) | 0.799724 (-0.0%) |
| pairs[1μ,4.5m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,4.5m/s].lag_m | 19.929 | 19.5438 (-1.9%) | 20.3315 (+2.0%) |
| pairs[1μ,4.5m/s].plate_travel_m | 22.5 | 22.5 (-0.0%) | 22.5 (+0.0%) |
| pairs[1μ,4.5m/s].payload_travel_m | 2.57103 | 2.95617 (+15.0%) | 2.1685 (-15.7%) |
| pairs[1μ,4.5m/s].payload_final_z_m | 0.1 | 0.0654132 (-34.6%) | 0.0997242 (-0.3%) |
| pairs[1μ,6m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,6m/s].lag_m | 28.7406 | 28.6497 (-0.3%) | 27.4033 (-4.7%) |
| pairs[1μ,6m/s].plate_travel_m | 30 | 30 (-0.0%) | 30 (+0.0%) |
| pairs[1μ,6m/s].payload_travel_m | 1.25936 | 1.35026 (+7.2%) | 2.59669 (+106.2%) |
| pairs[1μ,6m/s].payload_final_z_m | 0.1 | 0.0951346 (-4.9%) | 0.0997242 (-0.3%) |
| pairs[1μ,12m/s].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| pairs[1μ,12m/s].lag_m | 59.5023 | 59.3418 (-0.3%) | 51.507 (-13.4%) |
| pairs[1μ,12m/s].plate_travel_m | 60 | 60 (-0.0%) | 60 (+0.0%) |
| pairs[1μ,12m/s].payload_travel_m | 0.497671 | 0.658177 (+32.3%) | 8.49303 (+1606.6%) |
| pairs[1μ,12m/s].payload_final_z_m | 0.1 | 0.0908922 (-9.1%) | 0.0997242 (-0.3%) |
| thresholds[0.2μ].mu | 0.2 | 0.2 (+0.0%) | 0.2 (+0.0%) |
| thresholds[0.2μ].carried_max_v | 1.8 | 1.8 (+0.0%) | 1.8 (+0.0%) |
| thresholds[0.2μ].failed_min_v | 2.4 | 2.4 (+0.0%) | 2.4 (+0.0%) |
| thresholds[0.5μ].mu | 0.5 | 0.5 (+0.0%) | 0.5 (+0.0%) |
| thresholds[0.5μ].carried_max_v | 3 | 3 (+0.0%) | 3 (+0.0%) |
| thresholds[0.5μ].failed_min_v | 3.6 | 3.6 (+0.0%) | 3.6 (+0.0%) |
| thresholds[1μ].mu | 1 | 1 (+0.0%) | 1 (+0.0%) |
| thresholds[1μ].carried_max_v | 3.6 | 3.6 (+0.0%) | 3.6 (+0.0%) |
| thresholds[1μ].failed_min_v | 4.5 | 4.5 (+0.0%) | 4.5 (+0.0%) |

The pyramidal contact cone and contact softness can perturb slip near the edge.
Teleport acceptance uses peak horizontal excursion before trailing-edge overhang.

## B-220 · L2 push

Geometric push 1.2 ±0.02 m, peak speed 0.36–0.48 m/s, final height 0.15 ±0.005 m.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:42.204631+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:48.479584+00:00.

[Gazebo result](../test/results/B-220.json)
[Isaac recording](../test/isaac_ref/B-220-push.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/B-220.json)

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
| velocity_fixed_axes | 1e-06 · strict upper bound | — | 3.825495e-12 (Δ -1e-06) ✓ | 0 (Δ +0) ✓ |
| velocity_fixed_angle | 0.0001 · strict upper bound | — | 3.4349e-08 (Δ -9.997e-05) ✓ | — |
| teleport_fixed_axes | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | 0 (Δ +0) ✓ |
| teleport_fixed_angle | 0.0001 · strict upper bound | — | 0 (Δ -0.0001) ✓ | — |
| plate_lock_error | 1e-06 · strict upper bound | — | 3.825495e-12 (Δ -1e-06) ✓ | — |
| plate_angle_error | 0.0001 · strict upper bound | — | 3.4349e-08 (Δ -9.997e-05) ✓ | — |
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


| Gazebo recipe | Payload damping (1/s) | Cube travel (m) | Contact-normal impulse magnitude (N·s) | Peak x overlap (m) |
|---|---:|---:|---:|---:|
| velocity | 0 | 1.21611 | 15.11521 | 5.554299e-09 |
| teleport | 0 | 2.969904e-06 | 4.90703 | 0.1 |
| velocity | 0.2 | 1.215933 | 15.35511 | 5.643258e-09 |
| teleport | 0.2 | 2.969904e-06 | 4.907228 | 0.1 |
| nonstatic_teleport | 0.2 | 2.969307e-06 | 4.907105 | 0.1 |
| servo | 0.2 | 1.215933 | 15.35492 | 1.480705e-06 |

### B-220 pose-only teleport attempts

Isaac's reference displacement is 1.193331 m. Both carriers receive only pose commands.
The non-static carrier has a mass of 10⁶ kg. Cube travel is measured from its settled position.
[Gazebo measurements](../test/results/B-220-teleport.json)

| Configuration | Step (ms) | Static carrier: cube travel (m) | Non-static carrier: cube travel (m) |
|---|---:|---:|---:|
| bullet-featherstone-1ms | 1 | 1.1804 | 1.67925 |
| bullet-featherstone-60hz | 16.6667 | 0.0903165 | 0.0219347 |
| dart-60hz | 16.6667 | 1.65187e-05 | 1.49566e-05 |
| dart-240hz | 4.16667 | 4.16586e-06 | 9.00606e-08 |
| dart-1ms | 1 | 2.9699e-06 | 2.58653e-06 |
| dart-025ms | 0.25 | 2.72247e-06 | 2.10418e-06 |
| dart-fcl-dantzig | 1 | -0.000324138 | 0.000105624 |
| dart-bullet-pgs | 1 | 0.000923518 | 0.000413974 |
| dart-ode-dantzig-surface | 1 | 2.9699e-06 | 2.58653e-06 |
| dart-dart-pgs-surface | 1 | 5.43152e-06 | 3.72482e-06 |

Gazebo Bullet Featherstone static pose-only teleport matches Isaac displacement within 5% at 1 ms. The default DART pose-only lane moves the cube ~3 µm (engine/solver dependent). The 60 Hz trials do not agree.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| lanes[teleport].plate_max_pos_error_m | 6.0006e-08 | 0 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].plate_max_pos_error_during_contact_m | 6.0006e-08 | 0 (-100.0%) | 0 (-100.0%) |
| lanes[teleport].contact_frames | 182 | 61 (-66.5%) | 182 (+0.0%) |
| lanes[teleport].cube.start_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |
| lanes[teleport].cube.final_x_m | 2.19333 | 1.00002 (-54.4%) | 2.12516 (-3.1%) |
| lanes[teleport].cube.displacement_m | 1.19333 | 1.65187e-05 (-100.0%) | 1.12516 (-5.7%) |
| lanes[teleport].cube.geometric_expected_m | 1.2 | 1.2 (+0.0%) | 1.2 (+0.0%) |
| lanes[teleport].cube.peak_speed_mps | 0.40008 | 0.1635 (-59.1%) | 0.488347 (+22.1%) |
| lanes[teleport].cube.final_z_m | 0.150001 | 0.149911 (-0.1%) | 0.148127 (-1.2%) |

The mocap lane moves the cube by penetration recovery.

## C-221 · L2 weld

Rigid tree and loop attachment, with spring give mg/k as a control.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `a433af4742eda5b0be17ee53ae029a3dd9f1c2e8`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:48.756217+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:00.312411+00:00.

[Gazebo result](../test/results/C-221.json)
[Isaac recording](../test/isaac_ref/C-221-seam.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/C-221.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| stable_0 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_0 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | < 1e-6 m (readback floor) ✓ | — |
| loop_follow_0 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| stable_1 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_1 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | < 1e-6 m (readback floor) ✓ | — |
| loop_follow_1 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| stable_2 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_2 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | < 1e-6 m (readback floor) ✓ | — |
| loop_follow_2 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| stable_3 | True · required | True ✓ | True ✓ | True ✓ |
| loop_static_3 | 0.001 · strict upper bound | 2.384186e-08 (Δ -0.001) ✓ | < 1e-6 m (readback floor) ✓ | — |
| loop_follow_3 | [0.999, 1.001] · inclusive interval | 0.9999999 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | — |
| loop_mass_independence_default | 2 · upper bound | 2.384186e-08 (Δ -9.762e-07) ✓ | — | 1.006876 (Δ -0.9931) ✓ |
| tree | None · Articulation variant failed in the backend | N/A (Articulation variant failed in the backend) | — | — |
| spring_control | None · No spring control recorded | N/A (No spring control recorded) | — | — |
| stable_4 | True · required | — | True ✓ | True ✓ |
| tree_static_4 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_4 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_4 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_5 | True · required | — | True ✓ | True ✓ |
| tree_static_5 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_5 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_5 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_6 | True · required | — | True ✓ | True ✓ |
| tree_static_6 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_6 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_6 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_7 | True · required | — | True ✓ | True ✓ |
| tree_static_7 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_motion_7 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 1.110223e-16 (Δ -1e-06) ✓ |
| tree_follow_7 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_8 | True · required | — | True ✓ | True ✓ |
| spring_8 | 0.000981 · rel 0.05 | — | 0.0009807643 (Δ -0.02403%) ✓ | — |
| stable_9 | True · required | — | True ✓ | True ✓ |
| spring_9 | 0.00981 · rel 0.05 | — | 0.009809209 (Δ -0.008062%) ✓ | — |
| stable_10 | True · required | — | True ✓ | True ✓ |
| spring_10 | 0.0981 · rel 0.05 | — | 0.09809718 (Δ -0.002874%) ✓ | — |
| stable_11 | True · required | — | True ✓ | True ✓ |
| loop_static_11 | 0.001 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 0.0003682573 (Δ -0.0006317) ✓ |
| loop_follow_11 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_12 | True · required | — | True ✓ | True ✓ |
| loop_static_12 | 0.001 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 0.0003697498 (Δ -0.0006303) ✓ |
| loop_follow_12 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1.000001 (Δ to band +0) ✓ |
| stable_13 | True · required | — | True ✓ | True ✓ |
| loop_static_13 | 0.001 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 0.0003679867 (Δ -0.000632) ✓ |
| loop_follow_13 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_14 | True · required | — | True ✓ | True ✓ |
| loop_static_14 | 0.001 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | 0.000368011 (Δ -0.000632) ✓ |
| loop_follow_14 | [0.999, 1.001] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| stable_15 | True · required | — | True ✓ | True ✓ |
| tree_static_15 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_motion_15 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_follow_15 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_16 | True · required | — | True ✓ | True ✓ |
| tree_static_16 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_motion_16 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_follow_16 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_17 | True · required | — | True ✓ | True ✓ |
| tree_static_17 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_motion_17 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_follow_17 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_18 | True · required | — | True ✓ | True ✓ |
| tree_static_18 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_motion_18 | 1e-06 · strict upper bound | — | < 1e-6 m (readback floor) ✓ | — |
| tree_follow_18 | [0.9999, 1.0001] · inclusive interval | — | 1 (Δ to band +0) ✓ | — |
| stable_19 | True · required | — | True ✓ | True ✓ |
| spring_19 | 0.000981 · rel 0.05 | — | 0.0009807643 (Δ -0.02403%) ✓ | — |
| stable_20 | True · required | — | True ✓ | True ✓ |
| spring_20 | 0.00981 · rel 0.05 | — | 0.009809209 (Δ -0.008062%) ✓ | — |
| stable_21 | True · required | — | True ✓ | True ✓ |
| spring_21 | 0.0981 · rel 0.05 | — | 0.09809718 (Δ -0.002874%) ✓ | — |
| loop_mass_independence_impulse | 1e-06 · strict upper bound | — | 0 (Δ -1e-06) ✓ | — |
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
| loop_mass_independence_default_ramp | 2 · upper bound | — | — | 1.006876 (Δ -0.9931) ✓ |
| loop_mass_independence_stiff | 1e-06 · strict upper bound | — | — | 4.05078e-07 (Δ -5.949e-07) ✓ |
| loop_mass_independence_stiff_ramp | 1e-06 · strict upper bound | — | — | 4.05078e-07 (Δ -5.949e-07) ✓ |
| spring_monotonic_default | True · required | — | — | True ✓ |
| spring_monotonic_default_ramp | True · required | — | — | True ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

Isaac's static give is at its float32 read-back floor. Gazebo measures its fixed-link tree, detachable weld and compliant spring seam.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| lanes[1kg,loop,impulse].static_give_mean_m | 2.38419e-08 | 0 (-100.0%) | 0.00067475 (+2830004.9%) |
| lanes[1kg,loop,impulse].static_give_max_m | 2.38419e-08 | 0 (-100.0%) | 0.000677306 (+2840726.0%) |
| lanes[1kg,loop,impulse].motion_give_max_m | 3.58422e-07 | 0 (-100.0%) | 0.000681228 (+189963.3%) |
| lanes[1kg,loop,impulse].follow_ratio | 1 | 1 (+0.0%) | 1 (+0.0%) |
| lanes[1kg,loop,impulse].lag_m | 3.57628e-07 | 0 (-100.0%) | 9.27963e-05 (+25847.7%) |
| lanes[1kg,loop,impulse].anchor_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[1kg,loop,impulse].body_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[10kg,loop,impulse].static_give_mean_m | 2.38419e-08 | 0 (-100.0%) | 0.000675106 (+2831501.3%) |
| lanes[10kg,loop,impulse].static_give_max_m | 2.38419e-08 | 0 (-100.0%) | 0.000675238 (+2832054.7%) |
| lanes[10kg,loop,impulse].motion_give_max_m | 3.58422e-07 | 0 (-100.0%) | 0.000681395 (+190009.8%) |
| lanes[10kg,loop,impulse].follow_ratio | 1 | 1 (+0.0%) | 1 (+0.0%) |
| lanes[10kg,loop,impulse].lag_m | 3.57628e-07 | 0 (-100.0%) | 9.25929e-05 (+25790.8%) |
| lanes[10kg,loop,impulse].anchor_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[10kg,loop,impulse].body_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[100kg,loop,impulse].static_give_mean_m | 2.38419e-08 | 0 (-100.0%) | 0.00067507 (+2831348.4%) |
| lanes[100kg,loop,impulse].static_give_max_m | 2.38419e-08 | 0 (-100.0%) | 0.000675092 (+2831441.3%) |
| lanes[100kg,loop,impulse].motion_give_max_m | 3.58422e-07 | 0 (-100.0%) | 0.000681393 (+190009.3%) |
| lanes[100kg,loop,impulse].follow_ratio | 1 | 1 (+0.0%) | 1 (+0.0%) |
| lanes[100kg,loop,impulse].lag_m | 3.57628e-07 | 0 (-100.0%) | 9.26137e-05 (+25796.7%) |
| lanes[100kg,loop,impulse].anchor_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[100kg,loop,impulse].body_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[1000kg,loop,impulse].static_give_mean_m | 2.38419e-08 | 0 (-100.0%) | 0.000675404 (+2832748.2%) |
| lanes[1000kg,loop,impulse].static_give_max_m | 2.38419e-08 | 0 (-100.0%) | 0.000675406 (+2832757.9%) |
| lanes[1000kg,loop,impulse].motion_give_max_m | 3.58422e-07 | 0 (-100.0%) | 0.000681698 (+190094.4%) |
| lanes[1000kg,loop,impulse].follow_ratio | 1 | 1 (+0.0%) | 1 (+0.0%) |
| lanes[1000kg,loop,impulse].lag_m | 3.57628e-07 | 0 (-100.0%) | 9.24235e-05 (+25743.5%) |
| lanes[1000kg,loop,impulse].anchor_travel_m | 2 | N/A | 2 (+0.0%) |
| lanes[1000kg,loop,impulse].body_travel_m | 2 | N/A | 2 (+0.0%) |

MuJoCo weld impedance allows deflection at finite compliance. Isaac's static value is near its readback floor.

## C-229 · L2 base and arm

Jointed arm follows and matches the driven-pendulum ODE. The unjointed arm stays.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `a433af4742eda5b0be17ee53ae029a3dd9f1c2e8`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:51.780423+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:00.464593+00:00.

[Gazebo result](../test/results/C-229.json)
[Isaac recording](../test/isaac_ref/C-229-basecarry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/C-229.json)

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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| revolute[57295.78,2].accel | 2 | 2 (+0.0%) | N/A | 2 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].base_travel_m | 1 | 1 (-0.0%) | N/A | 1 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].arm_travel_m | 1 | 1 (-0.0%) | N/A | 1 (-0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].follow_ratio | 1 | 1 (-0.0%) | N/A | 1 (-0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].ride_error_max_m | 7.29204e-07 | 6.46989e-07 (-11.3%) | N/A | 0 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].peak_dev_accel_rad | 0.0087859 | 0.0128587 (+46.4%) | N/A | 2.79214e-05 (-99.7%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].peak_dev_decel_rad | 0.00878642 | 0.0128576 (+46.3%) | N/A | 2.79214e-05 (-99.7%) | Gazebo explicit PD: unstable |
| revolute[57295.78,2].residual_rad | 2.06e-06 | 1.90368e-06 (-7.6%) | N/A | 8.16357e-22 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].accel | 5 | 5 (+0.0%) | N/A | 5 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].base_travel_m | 2.5 | 2.5 (-0.0%) | N/A | 2.5 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].arm_travel_m | 2.5 | 2.5 (-0.0%) | N/A | 2.5 (-0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].follow_ratio | 1 | 1 (-0.0%) | N/A | 1 (-0.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].ride_error_max_m | 1.43244e-06 | 7.90206e-07 (-44.8%) | N/A | 0 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].peak_dev_accel_rad | 0.0219623 | 0.032103 (+46.2%) | N/A | 6.98036e-05 (-99.7%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].peak_dev_decel_rad | 0.0219636 | 0.0321002 (+46.2%) | N/A | 6.98036e-05 (-99.7%) | Gazebo explicit PD: unstable |
| revolute[57295.78,5].residual_rad | 4.76985e-06 | 4.74939e-06 (-0.4%) | N/A | 2.04056e-21 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].accel | 2 | 2 (+0.0%) | N/A | 2 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].base_travel_m | 1 | 1 (-0.0%) | N/A | 1 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].arm_travel_m | 1 | 1 (-0.0%) | N/A | 1 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].follow_ratio | 1 | 1 (-0.0%) | N/A | 1 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].ride_error_max_m | 7.88474e-07 | 6.91673e-07 (-12.3%) | N/A | 0 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].peak_dev_accel_rad | 0.00351599 | 0.00761054 (+116.5%) | N/A | 4.10113e-06 (-99.9%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].peak_dev_decel_rad | 0.00351431 | 0.00761108 (+116.6%) | N/A | 4.10113e-06 (-99.9%) | Gazebo explicit PD: unstable |
| revolute[572957.8,2].residual_rad | 6.16244e-07 | 6.27259e-07 (+1.8%) | N/A | 1.42855e-26 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].accel | 5 | 5 (+0.0%) | N/A | 5 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].base_travel_m | 2.5 | 2.5 (-0.0%) | N/A | 2.5 (+0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].arm_travel_m | 2.5 | 2.5 (-0.0%) | N/A | 2.5 (-0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].follow_ratio | 1 | 1 (-0.0%) | N/A | 1 (-0.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].ride_error_max_m | 1.81907e-06 | 7.85526e-07 (-56.8%) | N/A | 0 (-100.0%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].peak_dev_accel_rad | 0.00878984 | 0.0190169 (+116.4%) | N/A | 1.02528e-05 (-99.9%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].peak_dev_decel_rad | 0.0087858 | 0.0190182 (+116.5%) | N/A | 1.02528e-05 (-99.9%) | Gazebo explicit PD: unstable |
| revolute[572957.8,5].residual_rad | 2.19867e-06 | 1.56757e-06 (-28.7%) | N/A | 3.57129e-26 (-100.0%) | Gazebo explicit PD: unstable |
| accel_monotonic[0].peak_ratio | 2.49971 | 2.49659 (-0.1%) | N/A | N/A | Gazebo explicit PD: unstable |
| accel_monotonic[1].peak_ratio | 2.49996 | 2.49876 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable |
| hierarchy.lanes[physics].base_travel_m | 2.5 | 2.5 (-0.0%) | N/A | 2.5 (+0.0%) | Gazebo explicit PD: unstable |
| hierarchy.lanes[physics].arm_travel_m | -1.9387e-24 | 0 (+100.0%) | N/A | 0 (+100.0%) | Gazebo explicit PD: unstable |
| hierarchy.lanes[physics].follow_ratio | -7.75482e-25 | 0 (+100.0%) | N/A | 0 (+100.0%) | Gazebo explicit PD: unstable |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at whole run |

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

Maximal-coordinate pendulum uses Isaac drive gains and the authored box inertia. USD hierarchy uses the 6.0.1 reference.

Gazebo explicit PD diverged (DART/ODE collision AABB overflow (aabbBound assertion)).

## D1 · L2.5 push

Following lag 2v√(m/k), contact back-off F/k, cube travel 1.2 m.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `76b2dc6ce2fdd703a7eecc40899f9fe1eb8133ab`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:09:58.868043+00:00.
MuJoCo mujoco 3.12.0, revision `17a16c4d1d5eec0451ce8019fe67ed9c85e89198`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:46:33.424479+00:00.

[Gazebo result](../test/results/D1.json)
[Isaac recording](../test/isaac_ref/D1-l25-push.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/D1.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| control_lag_0 | 8 · rel 0.03 | 3.887446 (Δ -51.41%) ✗ | 8 (Δ +1.756e-11%) ✓ | 8 (Δ +1.599e-11%) ✓ |
| cube_travel_0 | [1.18, 1.22] · inclusive interval | 1.207127 (Δ to band +0) ✓ | 1.208346 (Δ to band +0) ✓ | 1.209037 (Δ to band +0) ✓ |
| cube_height_0 | [0.145, 0.155] · inclusive interval | 0.15 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_0 | [0.416925, 0.564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.4904934 (Δ to band +0) ✓ | 0.5456279 (Δ to band +0) ✓ |
| control_lag_1 | 0.08 · strict upper bound | 2.397858 (Δ -5.216%) ✗ | 1.391266e-12 (Δ -0.08) ✓ | 2.529822 (Δ +7.425e-11%) ✓ |
| cube_travel_1 | [1.18, 1.22] · inclusive interval | 1.200133 (Δ to band +0) ✓ | 1.21562 (Δ to band +0) ✓ | 1.214115 (Δ to band +0) ✓ |
| cube_height_1 | [0.145, 0.155] · inclusive interval | 0.15 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_1 | [0.416925, 0.564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.4904751 (Δ to band +0) ✓ | 0.05309409 (Δ to band +0) ✓ |
| control_lag_2 | 2.529822 · rel 0.03 | 0.7999196 (Δ -0.01005%) ✓ | 2.529817 (Δ -0.0002207%) ✓ | 0.8 (Δ -1.719e-10%) ✓ |
| cube_travel_2 | [1.18, 1.22] · inclusive interval | 1.199998 (Δ to band +0) ✓ | 1.213781 (Δ to band +0) ✓ | 1.2151 (Δ to band +0) ✓ |
| cube_height_2 | [0.145, 0.155] · inclusive interval | 0.1499999 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_2 | [0.0416925, 0.0564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.04904826 (Δ to band +0) ✓ | 0.005245314 (Δ to band +0) ✓ |
| control_lag_3 | 0.02529822 · strict upper bound | 0.2531401 (Δ +0.06242%) ✓ | 5.569037e-06 (Δ -0.02529) ✓ | 0.2529822 (Δ -6.697e-10%) ✓ |
| cube_travel_3 | [1.18, 1.22] · inclusive interval | 1.2004 (Δ to band +0) ✓ | 1.216242 (Δ to band +0) ✓ | 1.217293 (Δ to band +0) ✓ |
| cube_height_3 | [0.145, 0.155] · inclusive interval | 0.1499996 (Δ to band +0) ✓ | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_3 | [0.0416925, 0.0564075] · inclusive interval | N/A (No steady-window contact back-off) | 0.04904826 (Δ to band +0) ✓ | 0.0006074156 (Δ to band +0) ✓ |
| stable_0 | True · required | — | True ✓ | True ✓ |
| stable_1 | True · required | — | True ✓ | True ✓ |
| stable_2 | True · required | — | True ✓ | True ✓ |
| stable_3 | True · required | — | True ✓ | True ✓ |
| stable_4 | True · required | — | True ✓ | True ✓ |
| control_lag_4 | 0.8 · rel 0.03 | — | 0.8 (Δ -1.782e-10%) ✓ | 1.280377e-12 (Δ -0.08) ✓ |
| cube_travel_4 | [1.18, 1.22] · inclusive interval | — | 1.215525 (Δ to band +0) ✓ | 1.215706 (Δ to band +0) ✓ |
| cube_height_4 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_4 | [0.00416925, 0.00564075] · inclusive interval | — | 0.004904835 (Δ to band +0) ✓ | 0.5456358 (Δ to band +0) ✓ |
| stable_5 | True · required | — | True ✓ | True ✓ |
| control_lag_5 | 0.008 · strict upper bound | — | 1.435607e-12 (Δ -0.008) ✓ | 1.871017e-12 (Δ -0.0253) ✓ |
| cube_travel_5 | [1.18, 1.22] · inclusive interval | — | 1.216285 (Δ to band +0) ✓ | 1.216102 (Δ to band +0) ✓ |
| cube_height_5 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_5 | [0.00416925, 0.00564075] · inclusive interval | — | 0.004904835 (Δ to band +0) ✓ | 0.05309185 (Δ to band +0) ✓ |
| stable_6 | True · required | — | True ✓ | True ✓ |
| control_lag_6 | 0.2529822 · rel 0.03 | — | 0.2529822 (Δ -6.833e-11%) ✓ | 1.363906e-12 (Δ -0.008) ✓ |
| cube_travel_6 | [1.18, 1.22] · inclusive interval | — | 1.216058 (Δ to band +0) ✓ | 1.215342 (Δ to band +0) ✓ |
| cube_height_6 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_6 | [0.0002905, 0.0006905] · inclusive interval | — | 0.0004904838 (Δ to band +0) ✓ | 0.005242429 (Δ to band +0) ✓ |
| stable_7 | True · required | — | True ✓ | True ✓ |
| control_lag_7 | 0.002529822 · strict upper bound | — | 1.708195e-13 (Δ -0.00253) ✓ | 1.696464e-12 (Δ -0.00253) ✓ |
| cube_travel_7 | [1.18, 1.22] · inclusive interval | — | 1.216311 (Δ to band +0) ✓ | 1.217547 (Δ to band +0) ✓ |
| cube_height_7 | [0.145, 0.155] · inclusive interval | — | 0.15 (Δ to band +0) ✓ | 0.1499829 (Δ to band +0) ✓ |
| backoff_7 | [0.0002905, 0.0006905] · inclusive interval | — | 0.0004904838 (Δ to band +0) ✓ | 0.0006073647 (Δ to band +0) ✓ |
| slope_noFF | [-1.1, -0.9] · inclusive interval | — | -1.000002 (Δ to band +0) ✓ | -0.9865506 (Δ to band +0) ✓ |
| slope_FF | [-1.1, -0.9] · inclusive interval | — | -0.9999976 (Δ to band +0) ✓ | -0.9865855 (Δ to band +0) ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac’s low-gain lag differs and its maxima cannot establish the steady contact increment.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| points[10000,noFF].control.max_lag_mm | 3.88745 | 8 (+105.8%) | N/A | 2.39316 (-38.4%) | Gazebo explicit PD: unstable (raw 2.02889e+08) |
| points[10000,noFF].cube.max_lag_mm | 3.88745 | 14.943 (+284.4%) | N/A | 4.36041 (+12.2%) | Gazebo explicit PD: unstable (raw 2.02889e+08) |
| points[10000,noFF].cube.max_contact_lag_mm | 3.0218 | 14.943 (+394.5%) | N/A | 4.36041 (+44.3%) | Gazebo explicit PD: unstable (raw 0) |
| points[10000,noFF].cube.max_minus_max_mm | 0 | N/A | N/A | 1.96725 (undefined (zero reference)) | Gazebo explicit PD: unstable |
| points[10000,noFF].cube.settle_lag_mm | 0.0103891 | 0.682173 (+6466.2%) | N/A | 0.031004 (+198.4%) | Gazebo explicit PD: unstable (raw 9.13059e+07) |
| points[10000,noFF].cube.contact_frames | 303 | 297 (-2.0%) | N/A | 302 (-0.3%) | Gazebo explicit PD: unstable (raw 0) |
| points[10000,noFF].cube.displacement_m | 1.20713 | 1.19946 (-0.6%) | N/A | 1.20828 (+0.1%) | Gazebo explicit PD: unstable (raw 0) |
| points[10000,noFF].cube.peak_speed_mps | 0.435226 | 0.454843 (+4.5%) | N/A | 0.889786 (+104.4%) | Gazebo explicit PD: unstable (raw 0.1635) |
| points[10000,noFF].cube.final_z_m | 0.15 | 0.149971 (-0.0%) | N/A | 0.149953 (-0.0%) | Gazebo explicit PD: unstable (raw 0.149971) |
| points[100000,noFF].control.max_lag_mm | 2.39786 | 2.52982 (+5.5%) | N/A | N/A | Gazebo explicit PD: unstable (raw 7.59425e+08); MuJoCo: unstable (raw 7.06903e+07) |
| points[100000,noFF].cube.max_lag_mm | 2.52611 | 7.87995 (+211.9%) | N/A | N/A | Gazebo explicit PD: unstable (raw 7.59425e+08); MuJoCo: unstable (raw 7.06903e+07) |
| points[100000,noFF].cube.max_contact_lag_mm | 2.52611 | 7.87995 (+211.9%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw 6.4196e+07) |
| points[100000,noFF].cube.max_minus_max_mm | 0.128252 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable (raw 0) |
| points[100000,noFF].cube.settle_lag_mm | 0.000647704 | 0.0499332 (+7609.3%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1.42384e+08); MuJoCo: unstable (raw 8.15967e+06) |
| points[100000,noFF].cube.contact_frames | 303 | 180 (-40.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw 195) |
| points[100000,noFF].cube.displacement_m | 1.20013 | 1.2072 (+0.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw -6.81566e-13) |
| points[100000,noFF].cube.peak_speed_mps | 0.431649 | 0.477764 (+10.7%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.1635); MuJoCo: unstable (raw 0.160118) |
| points[100000,noFF].cube.final_z_m | 0.15 | 0.149971 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.149971); MuJoCo: unstable (raw 0.148565) |
| points[1e+06,noFF].control.max_lag_mm | 0.79992 | 0.8 (+0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1e+09); MuJoCo: unstable (raw 6.11376e+07) |
| points[1e+06,noFF].cube.max_lag_mm | 0.815043 | 5.73627 (+603.8%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1e+09); MuJoCo: unstable (raw 6.11376e+07) |
| points[1e+06,noFF].cube.max_contact_lag_mm | 0.815043 | 5.73627 (+603.8%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw 5.76799e+07) |
| points[1e+06,noFF].cube.max_minus_max_mm | 0.0151239 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable (raw 0) |
| points[1e+06,noFF].cube.settle_lag_mm | 0.000459949 | 0.0218845 (+4658.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.20597e+08); MuJoCo: unstable (raw 6.82758e+06) |
| points[1e+06,noFF].cube.contact_frames | 303 | 180 (-40.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw 203) |
| points[1e+06,noFF].cube.displacement_m | 1.2 | 1.20769 (+0.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw -6.81677e-13) |
| points[1e+06,noFF].cube.peak_speed_mps | 0.463544 | 0.494706 (+6.7%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.1635); MuJoCo: unstable (raw 0.160118) |
| points[1e+06,noFF].cube.final_z_m | 0.15 | 0.149971 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.149971); MuJoCo: unstable (raw 0.148914) |
| points[1e+07,noFF].control.max_lag_mm | 0.25314 | 0.252982 (-0.1%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1e+09); MuJoCo: unstable (raw 2.39214e+07) |
| points[1e+07,noFF].cube.max_lag_mm | 0.253131 | 5.03645 (+1889.7%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1e+09); MuJoCo: unstable (raw 2.39214e+07) |
| points[1e+07,noFF].cube.max_contact_lag_mm | 0.253131 | 5.03645 (+1889.7%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw 2.39214e+07) |
| points[1e+07,noFF].cube.max_minus_max_mm | 0 | N/A | N/A | N/A | Gazebo explicit PD: unstable; MuJoCo: unstable (raw 0) |
| points[1e+07,noFF].cube.settle_lag_mm | 3.67562e-05 | 0.014644 (+39741.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 7.11111e+08); MuJoCo: unstable (raw 437402) |
| points[1e+07,noFF].cube.contact_frames | 303 | 180 (-40.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw 177) |
| points[1e+07,noFF].cube.displacement_m | 1.2004 | 1.20781 (+0.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0); MuJoCo: unstable (raw -6.81233e-13) |
| points[1e+07,noFF].cube.peak_speed_mps | 0.474755 | 0.498918 (+5.1%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.1635); MuJoCo: unstable (raw 237383) |
| points[1e+07,noFF].cube.final_z_m | 0.15 | 0.149971 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.149971); MuJoCo: unstable (raw 0.147284) |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at points[10000,FF], points[10000,noFF], points[100000,FF], points[100000,noFF], points[1e+06,FF], points[1e+06,noFF], points[1e+07,FF], points[1e+07,noFF] |
| — | — | — | — | — | MuJoCo: unstable evidence at points[100000,noFF], points[100000,noFF].control, points[100000,noFF].cube, points[1e+06,noFF], points[1e+06,noFF].control, points[1e+06,noFF].cube, points[1e+07,noFF], points[1e+07,noFF].control, points[1e+07,noFF].cube |

The Isaac driver requested feed-forward. Gazebo applies the requested velocity term. The MuJoCo matched lane uses zero target velocity to model the inert feed-forward observed in PhysX. Rows use stiffness and the matched command profile.

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

Uses the post-step absolute maximum and settle-mean measurements. The PhysX velocity target was inert in the reference.

Gazebo explicit PD reported solver instability at gains 10000, 10000, 100000, 100000, 1e+06, 1e+06, 1e+07, 1e+07. Those resets leave no comparable measurement.

MuJoCo reported solver instability at gains 100000, 1e+06, 1e+07. Those resets leave no comparable measurement.

## D2 · L2.5 delivery

Payload lag <1 mm. Carrier follows the loaded ODE.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `3208793aca8e1a5ae3ebd366f16de7c53a0a4b63`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:48:10.101939+00:00.
MuJoCo mujoco 3.12.0, revision `3ff24633f9c16a3a7ca7499314bd8b78ab6f4074`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:11:14.346868+00:00.

[Gazebo result](../test/results/D2.json)
[Isaac recording](../test/isaac_ref/D2-l25-carry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/D2.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| payload_lag_0 | 1 · strict upper bound | 0.02711036 (Δ -0.9729) ✓ | 0.0001136173 (Δ -0.9999) ✓ | 2.031264e-09 (Δ -1) ✓ |
| riding_0 | 0.45 · strict lower bound | 0.8000018 (Δ +0.35) ✓ | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_0 | 0.001 · strict upper bound | 0.002761682 (Δ +0.001762) ✗ | 7.993606e-12 (Δ -0.001) ✓ | 1.687539e-10 (Δ -0.001) ✓ |
| carrier_0 | 37.42783 · rel 0.1 | N/A (ODE reference was not measured) | 37.42053 (Δ -0.01952%) ✓ | 37.43512 (Δ +0.03123%) ✓ |
| payload_lag_1 | 1 · strict upper bound | 153.8777 (Δ +152.9) ✗ | 0.0001375451 (Δ -0.9999) ✓ | 5.096013e-08 (Δ -1) ✓ |
| riding_1 | 0.45 · strict lower bound | 0.8000068 (Δ +0.35) ✓ | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_1 | 0.001 · strict upper bound | 0.001629194 (Δ +0.0006292) ✗ | 7.993606e-12 (Δ -0.001) ✓ | 1.776357e-12 (Δ -0.001) ✓ |
| carrier_1 | 0.1629633 · rel 0.1 | N/A (ODE reference was not measured) | 0.1528732 (Δ -6.192%) ✓ | 11.85204 (Δ +0.007491%) ✓ |
| payload_lag_2 | 1 · strict upper bound | 203.5892 (Δ +202.6) ✗ | 0.0005487696 (Δ -0.9995) ✓ | 4.493383e-08 (Δ -1) ✓ |
| riding_2 | 0.45 · strict lower bound | 0.8000069 (Δ +0.35) ✓ | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_2 | 0.001 · strict upper bound | 0.0006278356 (Δ -0.0003722) ✓ | 7.993606e-12 (Δ -0.001) ✓ | 7.105427e-12 (Δ -0.001) ✓ |
| carrier_2 | 11.85136 · rel 0.1 | N/A (ODE reference was not measured) | 11.85059 (Δ -0.006443%) ✓ | 3.74935 (Δ +0.003091%) ✓ |
| payload_lag_3 | 1 · strict upper bound | 198.1573 (Δ +197.2) ✗ | 0.0002222961 (Δ -0.9998) ✓ | 5.159784e-08 (Δ -1) ✓ |
| riding_3 | 0.45 · strict lower bound | 0.8000018 (Δ +0.35) ✓ | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_3 | 0.001 · strict upper bound | 0.0002503395 (Δ -0.0007497) ✓ | 7.993606e-12 (Δ -0.001) ✓ | 7.993606e-12 (Δ -0.001) ✓ |
| carrier_3 | 0.01629633 · rel 0.1 | N/A (ODE reference was not measured) | 0.01528729 (Δ -6.192%) ✓ | 1.185789 (Δ +0.0009307%) ✓ |
| monotonic_noFF | True · required | True ✓ | True ✓ | True ✓ |
| payload_lag_4 | 1 · strict upper bound | — | 0.0002887719 (Δ -0.9997) ✓ | 1.706191e-09 (Δ -1) ✓ |
| riding_4 | 0.45 · strict lower bound | — | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_4 | 0.001 · strict upper bound | — | 6.217249e-12 (Δ -0.001) ✓ | 2.069456e-10 (Δ -0.001) ✓ |
| carrier_4 | 3.749278 · rel 0.1 | — | 3.749205 (Δ -0.001949%) ✓ | 0.1568501 (Δ -3.751%) ✓ |
| payload_lag_5 | 1 · strict upper bound | — | 0.0002179384 (Δ -0.9998) ✓ | 1.815987e-07 (Δ -1) ✓ |
| riding_5 | 0.45 · strict lower bound | — | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_5 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 8.881784e-13 (Δ -0.001) ✓ |
| carrier_5 | 0.001629633 · rel 0.1 | — | 0.001528732 (Δ -6.192%) ✓ | 0.01580201 (Δ -3.033%) ✓ |
| payload_lag_6 | 1 · strict upper bound | — | 0.0002292843 (Δ -0.9998) ✓ | 4.511413e-08 (Δ -1) ✓ |
| riding_6 | 0.45 · strict lower bound | — | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_6 | 0.001 · strict upper bound | — | 0 (Δ -0.001) ✓ | 7.105427e-12 (Δ -0.001) ✓ |
| carrier_6 | 1.185783 · rel 0.1 | — | 1.185775 (Δ -0.0006649%) ✓ | 0.001659228 (Δ +1.816%) ✓ |
| payload_lag_7 | 1 · strict upper bound | — | 7.928689e-05 (Δ -0.9999) ✓ | 5.173195e-08 (Δ -1) ✓ |
| riding_7 | 0.45 · strict lower bound | — | 0.8 (Δ +0.35) ✓ | 0.7999999 (Δ +0.35) ✓ |
| settle_7 | 0.001 · strict upper bound | — | 7.993606e-12 (Δ -0.001) ✓ | 7.993606e-12 (Δ -0.001) ✓ |
| carrier_7 | 0.0001629633 · rel 0.1 | — | 0.0001528726 (Δ -6.192%) ✓ | 0.0001783377 (Δ +9.434%) ✓ |
| monotonic_FF | True · required | — | True ✓ | True ✓ |
| stable_0 | True · required | — | — | True ✓ |
| stable_1 | True · required | — | — | True ✓ |
| stable_2 | True · required | — | — | True ✓ |
| stable_3 | True · required | — | — | True ✓ |
| stable_4 | True · required | — | — | True ✓ |
| stable_5 | True · required | — | — | True ✓ |
| stable_6 | True · required | — | — | True ✓ |
| stable_7 | True · required | — | — | True ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

Isaac’s fine-step control reduces payload lag at 1e5 and 1e6 N/m, while lag grows at 1e7 N/m. [Fine-step evidence](../test/isaac_ref/D2-fine-dt-6.0.1.json).

### Isaac-matched measurements

| Quantity | Isaac | Gazebo native spring (Δ vs Isaac) | Gazebo explicit PD (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|---|
| points[10000,noFF].carrier.travel_m | 4.6875 | 4.6875 (-0.0%) | N/A | 4.6875 (-0.0%) | Gazebo explicit PD: unstable (raw 186447) |
| points[10000,noFF].carrier.err_max_mm | 14.08 | 37.7657 (+168.2%) | N/A | 6.37083 (-54.8%) | Gazebo explicit PD: unstable (raw 1.96413e+08) |
| points[10000,noFF].carrier.err_plateau_mean_mm | 7.63463 | 20.6833 (+170.9%) | N/A | 3.53748 (-53.7%) | Gazebo explicit PD: unstable (raw 1.24877e+08) |
| points[10000,noFF].carrier.err_settle_mm | 0.00276168 | 0.0154206 (+458.4%) | N/A | 0.0101605 (+267.9%) | Gazebo explicit PD: unstable (raw 1.1861e+08) |
| points[10000,noFF].payload.travel_m | 4.68747 | 4.6875 (+0.0%) | N/A | 4.6875 (+0.0%) | Gazebo explicit PD: unstable (raw 0.0893109) |
| points[10000,noFF].payload.lag_mm | 0.0271104 | -4.00277e-05 (-100.1%) | N/A | -0.0048451 (-117.9%) | Gazebo explicit PD: unstable (raw 1.86447e+08) |
| points[10000,noFF].payload.final_z_m | 0.800002 | 0.799971 (-0.0%) | N/A | 0.799991 (-0.0%) | Gazebo explicit PD: unstable (raw 0.0530865) |
| points[100000,noFF].carrier.travel_m | 4.6875 | 4.6875 (-0.0%) | N/A | 4.68744 (-0.0%) | Gazebo explicit PD: unstable (raw -551254) |
| points[100000,noFF].carrier.err_max_mm | 10.1984 | 12.0914 (+18.6%) | N/A | 19.4194 (+90.4%) | Gazebo explicit PD: unstable (raw 8.68703e+08) |
| points[100000,noFF].carrier.err_plateau_mean_mm | 5.58908 | 6.71553 (+20.2%) | N/A | 10.6005 (+89.7%) | Gazebo explicit PD: unstable (raw 2.84743e+08) |
| points[100000,noFF].carrier.err_settle_mm | 0.00162919 | 0.00734089 (+350.6%) | N/A | 0.0449353 (+2658.1%) | Gazebo explicit PD: unstable (raw 2.58907e+08) |
| points[100000,noFF].payload.travel_m | 4.53363 | 4.6875 (+3.4%) | N/A | 4.67846 (+3.2%) | Gazebo explicit PD: unstable (raw -8.9661e-12) |
| points[100000,noFF].payload.lag_mm | 153.878 | -3.97116e-05 (-100.0%) | N/A | 8.98547 (-94.2%) | Gazebo explicit PD: unstable (raw -5.51254e+08) |
| points[100000,noFF].payload.final_z_m | 0.800007 | 0.799971 (-0.0%) | N/A | 0.798614 (-0.2%) | Gazebo explicit PD: unstable (raw 0.0531447) |
| points[1e+06,noFF].carrier.travel_m | 4.6875 | 4.6875 (+0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw -11972.4); MuJoCo: unstable (raw -9455.26) |
| points[1e+06,noFF].carrier.err_max_mm | 3.74866 | 3.96933 (+5.9%) | N/A | N/A | Gazebo explicit PD: unstable (raw 4.3144e+08); MuJoCo: unstable (raw 6.13942e+07) |
| points[1e+06,noFF].carrier.err_plateau_mean_mm | 2.05496 | 2.26933 (+10.4%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1.95604e+08); MuJoCo: unstable (raw 4.21277e+06) |
| points[1e+06,noFF].carrier.err_settle_mm | 0.000627836 | 0.00547925 (+772.7%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.00719e+08); MuJoCo: unstable (raw 2.20438e+06) |
| points[1e+06,noFF].payload.travel_m | 4.48391 | 4.6875 (+4.5%) | N/A | N/A | Gazebo explicit PD: unstable (raw -8.96652e-12); MuJoCo: unstable (raw 868.041) |
| points[1e+06,noFF].payload.lag_mm | 203.589 | -3.95976e-05 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw -1.19724e+07); MuJoCo: unstable (raw -1.03233e+07) |
| points[1e+06,noFF].payload.final_z_m | 0.800007 | 0.799971 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.0531447); MuJoCo: unstable (raw 1736.84) |
| points[1e+07,noFF].carrier.travel_m | 4.6875 | 4.6875 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 9443.89); MuJoCo: unstable (raw -2436.65) |
| points[1e+07,noFF].carrier.err_max_mm | 1.18613 | 1.39799 (+17.9%) | N/A | N/A | Gazebo explicit PD: unstable (raw 8.06236e+08); MuJoCo: unstable (raw 2.37051e+07) |
| points[1e+07,noFF].carrier.err_plateau_mean_mm | 0.649444 | 0.860403 (+32.5%) | N/A | N/A | Gazebo explicit PD: unstable (raw 1.9414e+08); MuJoCo: unstable (raw 2.46869e+06) |
| points[1e+07,noFF].carrier.err_settle_mm | 0.00025034 | 0.00509078 (+1933.6%) | N/A | N/A | Gazebo explicit PD: unstable (raw 2.93429e+08); MuJoCo: unstable (raw 847768) |
| points[1e+07,noFF].payload.travel_m | 4.48934 | 4.6875 (+4.4%) | N/A | N/A | Gazebo explicit PD: unstable (raw 8.96648e-12); MuJoCo: unstable (raw 4340.2) |
| points[1e+07,noFF].payload.lag_mm | 198.157 | -3.9565e-05 (-100.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 9.44389e+06); MuJoCo: unstable (raw -6.77684e+06) |
| points[1e+07,noFF].payload.final_z_m | 0.800002 | 0.799971 (-0.0%) | N/A | N/A | Gazebo explicit PD: unstable (raw 0.0531447); MuJoCo: unstable (raw 8681.12) |
| — | — | — | — | — | Gazebo explicit PD: unstable evidence at points[10000,FF], points[10000,noFF], points[100000,FF], points[100000,noFF], points[1e+06,FF], points[1e+06,noFF], points[1e+07,FF], points[1e+07,noFF] |
| — | — | — | — | — | MuJoCo: unstable evidence at points[1e+06,noFF], points[1e+07,noFF] |

The Isaac driver requested feed-forward. Gazebo applies the requested velocity term. The MuJoCo matched lane uses zero target velocity to model the inert feed-forward observed in PhysX. Rows use stiffness and the matched command profile.

Gazebo native spring uses DART’s implicit spring and damper with a target-force offset. Gazebo explicit PD computes the feedback force from the prior state.

Uses the post-step absolute tracking error and Isaac's coarse step. Coarse steps can destabilize MuJoCo's explicit stiffness.

MuJoCo reported solver instability at gains 1e+06, 1e+07. Those resets leave no comparable measurement.

## D1-viz · D1 visualization

Frame statistics, steady following lag and visible reference gap.

Isaac isaac_sim 6.0.1, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `7ff1922345e68ab7caf6c6dc1bd418b8531d4a00`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:11:04.287548+00:00.
MuJoCo mujoco 3.12.0, revision `3ff24633f9c16a3a7ca7499314bd8b78ab6f4074`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:11:24.527037+00:00.

[Gazebo result](../test/results/D1-viz.json)
[Isaac recording](../test/isaac_ref/D1-viz-6.0.1.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/D1-viz.json)
[MuJoCo frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/artifacts/D1-frames/D1-1e+04-00.png)
[MuJoCo video](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/artifacts/D1-viz.mp4)
[Gazebo frame](../test/results/artifacts/D1-10000-08.png)
[Gazebo frame](../test/results/artifacts/D1-1000000-08.png)
[Gazebo video](../test/results/artifacts/D1-side-by-side.mp4)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| gap | None · Historical Isaac trace has no calibrated pixel edges | N/A (Historical Isaac trace has no calibrated pixel edges) | — | — |
| frame_checks | None · Historical Isaac trace has no full image statistics | N/A (Historical Isaac trace has no full image statistics) | — | — |
| contact_lag | None · Historical Isaac trace has no synchronized contact measurement | N/A (Historical Isaac trace has no synchronized contact measurement) | — | — |
| sample_time_0 | 0.009 · rel 1e-08 | 1 (Δ +0%) ✓ | 0.009 (Δ +0%) ✓ | 0 (Δ +0) ✓ |
| sample_time_1 | 0.153 · rel 1e-08 | 1.233333 (Δ +0%) ✓ | 0.153 (Δ +0%) ✓ | 0.161 (Δ +0%) ✓ |
| sample_time_2 | 0.329 · rel 1e-08 | 1.45 (Δ +0%) ✓ | 0.329 (Δ +0%) ✓ | 0.321 (Δ +0%) ✓ |
| sample_time_3 | 0.489 · rel 1e-08 | 1.683333 (Δ +0%) ✓ | 0.489 (Δ +0%) ✓ | 0.482 (Δ +0%) ✓ |
| lag_3 | 8 · rel 0.03 | 4.977934 (Δ -37.78%) ✗ | — | — |
| sample_time_4 | 0.649 · rel 1e-08 | 1.9 (Δ +0%) ✓ | 0.649 (Δ +0%) ✓ | 0.643 (Δ +0%) ✓ |
| lag_4 | 8 · rel 0.03 | 4.977927 (Δ -37.78%) ✗ | 8 (Δ -1.998e-12%) ✓ | 8 (Δ -5.995e-13%) ✓ |
| sample_time_5 | 0.809 · rel 1e-08 | 2.133333 (Δ +0%) ✓ | 0.809 (Δ +0%) ✓ | 0.803 (Δ +0%) ✓ |
| lag_5 | 8 · rel 0.03 | 4.977927 (Δ -37.78%) ✗ | 8 (Δ -4.075e-12%) ✓ | 8 (Δ -3.375e-12%) ✓ |
| sample_time_6 | 0.969 · rel 1e-08 | 2.35 (Δ +0%) ✓ | 0.969 (Δ +0%) ✓ | 0.964 (Δ +0%) ✓ |
| lag_6 | 8 · rel 0.03 | 4.978158 (Δ -37.77%) ✗ | 8 (Δ -4.075e-12%) ✓ | 8 (Δ -4.075e-12%) ✓ |
| sample_time_7 | 1.129 · rel 1e-08 | 2.583333 (Δ +0%) ✓ | 1.129 (Δ +0%) ✓ | 1.125 (Δ +0%) ✓ |
| lag_7 | 8 · rel 0.03 | 4.978247 (Δ -37.77%) ✗ | 8 (Δ -4.774e-12%) ✓ | 8 (Δ -3.375e-12%) ✓ |
| sample_time_8 | 1.289 · rel 1e-08 | 2.8 (Δ +0%) ✓ | 1.289 (Δ +0%) ✓ | 1.285 (Δ +0%) ✓ |
| lag_8 | 8 · rel 0.03 | 4.978211 (Δ -37.77%) ✗ | 8 (Δ +2.864e-12%) ✓ | 8 (Δ +4.263e-12%) ✓ |
| sample_time_9 | 1.449 · rel 1e-08 | 3.033333 (Δ +0%) ✓ | 1.449 (Δ +0%) ✓ | 1.446 (Δ +0%) ✓ |
| sample_time_10 | 1.609 · rel 1e-08 | 3.25 (Δ +0%) ✓ | 1.609 (Δ +0%) ✓ | 1.606 (Δ +0%) ✓ |
| sample_time_11 | 1.769 · rel 1e-08 | 3.483333 (Δ +0%) ✓ | 1.769 (Δ +0%) ✓ | 1.767 (Δ +0%) ✓ |
| sample_time_12 | 1.929 · rel 1e-08 | 3.7 (Δ +0%) ✓ | 1.929 (Δ +0%) ✓ | 1.928 (Δ +0%) ✓ |
| sample_time_13 | 2.089 · rel 1e-08 | 3.933333 (Δ +0%) ✓ | 2.089 (Δ +0%) ✓ | 2.088 (Δ +0%) ✓ |
| sample_time_14 | 2.249 · rel 1e-08 | 4.15 (Δ +0%) ✓ | 2.249 (Δ +0%) ✓ | 2.249 (Δ +0%) ✓ |
| sample_time_15 | 2.409 · rel 1e-08 | 4.383333 (Δ +0%) ✓ | 2.409 (Δ +0%) ✓ | 2.41 (Δ +0%) ✓ |
| sample_time_16 | 2.569 · rel 1e-08 | 4.6 (Δ +0%) ✓ | 2.569 (Δ +0%) ✓ | 2.57 (Δ +0%) ✓ |
| sample_time_17 | 2.729 · rel 1e-08 | 4.833333 (Δ +0%) ✓ | 2.729 (Δ +0%) ✓ | 2.731 (Δ +0%) ✓ |
| sample_time_18 | 2.889 · rel 1e-08 | 5.05 (Δ +0%) ✓ | 2.889 (Δ +0%) ✓ | 2.892 (Δ +0%) ✓ |
| sample_time_19 | 3.049 · rel 1e-08 | 5.283333 (Δ +0%) ✓ | 3.049 (Δ +0%) ✓ | 3.052 (Δ +0%) ✓ |
| sample_time_20 | 3.209 · rel 1e-08 | 5.5 (Δ +0%) ✓ | 3.209 (Δ +0%) ✓ | 3.213 (Δ +0%) ✓ |
| sample_time_21 | 3.369 · rel 1e-08 | 5.733333 (Δ +0%) ✓ | 3.369 (Δ +0%) ✓ | 3.374 (Δ +0%) ✓ |
| sample_time_22 | 3.529 · rel 1e-08 | 5.95 (Δ +0%) ✓ | 3.529 (Δ +0%) ✓ | 3.534 (Δ +0%) ✓ |
| sample_time_23 | 3.689 · rel 1e-08 | 6.183333 (Δ +0%) ✓ | 3.689 (Δ +0%) ✓ | 3.695 (Δ +0%) ✓ |
| sample_time_24 | 3.849 · rel 1e-08 | 6.4 (Δ +0%) ✓ | 3.849 (Δ +0%) ✓ | 3.855 (Δ +0%) ✓ |
| sample_time_25 | 4.009 · rel 1e-08 | 6.633333 (Δ +0%) ✓ | 4.009 (Δ +0%) ✓ | 4.016 (Δ +0%) ✓ |
| sample_time_26 | 4.169 · rel 1e-08 | 6.85 (Δ +0%) ✓ | 4.169 (Δ +0%) ✓ | 4.177 (Δ +0%) ✓ |
| sample_time_27 | 4.345 · rel 1e-08 | 7.083333 (Δ +0%) ✓ | 4.345 (Δ +0%) ✓ | 4.337 (Δ +0%) ✓ |
| sample_time_28 | 4.505 · rel 1e-08 | 7.3 (Δ +0%) ✓ | 4.505 (Δ +0%) ✓ | 4.498 (Δ +0%) ✓ |
| sample_time_29 | 4.665 · rel 1e-08 | 7.533333 (Δ +0%) ✓ | 4.665 (Δ +0%) ✓ | 4.659 (Δ +0%) ✓ |
| sample_time_30 | 4.825 · rel 1e-08 | 7.75 (Δ +0%) ✓ | 4.825 (Δ +0%) ✓ | 4.819 (Δ +0%) ✓ |
| sample_time_31 | 4.985 · rel 1e-08 | 7.983333 (Δ +0%) ✓ | 4.985 (Δ +0%) ✓ | 4.98 (Δ +0%) ✓ |
| sample_time_32 | 0.0087 · rel 1e-08 | 1 (Δ +0%) ✓ | 0.0087 (Δ +0%) ✓ | 0 (Δ +0) ✓ |
| sample_time_33 | 0.1527 · rel 1e-08 | 1.233333 (Δ +0%) ✓ | 0.1527 (Δ +0%) ✓ | 0.1606 (Δ +0%) ✓ |
| sample_time_34 | 0.3287 · rel 1e-08 | 1.45 (Δ +0%) ✓ | 0.3287 (Δ +0%) ✓ | 0.3213 (Δ +0%) ✓ |
| sample_time_35 | 0.4887 · rel 1e-08 | 1.683333 (Δ +0%) ✓ | 0.4887 (Δ +0%) ✓ | 0.4819 (Δ +0%) ✓ |
| lag_35 | 0.8 · rel 0.03 | 0.0006779035 (Δ -99.92%) ✗ | — | — |
| sample_time_36 | 0.6487 · rel 1e-08 | 1.9 (Δ +0%) ✓ | 0.6487 (Δ +0%) ✓ | 0.6426 (Δ +0%) ✓ |
| lag_36 | 0.8 · rel 0.03 | 0.0006711483 (Δ -99.92%) ✗ | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +3.062e-11%) ✓ |
| sample_time_37 | 0.8087 · rel 1e-08 | 2.133333 (Δ +0%) ✓ | 0.8087 (Δ +0%) ✓ | 0.8032 (Δ +0%) ✓ |
| lag_37 | 0.8 · rel 0.03 | 0.0006707509 (Δ -99.92%) ✗ | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +2.367e-11%) ✓ |
| sample_time_38 | 0.9687 · rel 1e-08 | 2.35 (Δ +0%) ✓ | 0.9687 (Δ +0%) ✓ | 0.9639 (Δ +0%) ✓ |
| lag_38 | 0.8 · rel 0.03 | 0.0006937981 (Δ -99.91%) ✗ | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +3.062e-11%) ✓ |
| sample_time_39 | 1.1287 · rel 1e-08 | 2.583333 (Δ +0%) ✓ | 1.1287 (Δ +0%) ✓ | 1.1245 (Δ +0%) ✓ |
| lag_39 | 0.8 · rel 0.03 | 0.0006635984 (Δ -99.92%) ✗ | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +2.367e-11%) ✓ |
| sample_time_40 | 1.2887 · rel 1e-08 | 2.8 (Δ +0%) ✓ | 1.2887 (Δ +0%) ✓ | 1.2852 (Δ +0%) ✓ |
| lag_40 | 0.8 · rel 0.03 | 0.0006866455 (Δ -99.91%) ✗ | 0.8 (Δ -2.489e-11%) ✓ | 0.8 (Δ -3.877e-11%) ✓ |
| sample_time_41 | 1.4487 · rel 1e-08 | 3.033333 (Δ +0%) ✓ | 1.4487 (Δ +0%) ✓ | 1.4458 (Δ +0%) ✓ |
| sample_time_42 | 1.6087 · rel 1e-08 | 3.25 (Δ +0%) ✓ | 1.6087 (Δ +0%) ✓ | 1.6065 (Δ +0%) ✓ |
| sample_time_43 | 1.7687 · rel 1e-08 | 3.483333 (Δ +0%) ✓ | 1.7687 (Δ +0%) ✓ | 1.7671 (Δ +0%) ✓ |
| sample_time_44 | 1.9287 · rel 1e-08 | 3.7 (Δ +0%) ✓ | 1.9287 (Δ +0%) ✓ | 1.9277 (Δ +0%) ✓ |
| sample_time_45 | 2.0887 · rel 1e-08 | 3.933333 (Δ +0%) ✓ | 2.0887 (Δ +0%) ✓ | 2.0884 (Δ +0%) ✓ |
| sample_time_46 | 2.2487 · rel 1e-08 | 4.15 (Δ +0%) ✓ | 2.2487 (Δ +0%) ✓ | 2.249 (Δ +0%) ✓ |
| sample_time_47 | 2.4087 · rel 1e-08 | 4.383333 (Δ +0%) ✓ | 2.4087 (Δ +0%) ✓ | 2.4097 (Δ +0%) ✓ |
| sample_time_48 | 2.5687 · rel 1e-08 | 4.6 (Δ +0%) ✓ | 2.5687 (Δ +0%) ✓ | 2.5703 (Δ +0%) ✓ |
| sample_time_49 | 2.7287 · rel 1e-08 | 4.833333 (Δ +0%) ✓ | 2.7287 (Δ +0%) ✓ | 2.731 (Δ +0%) ✓ |
| sample_time_50 | 2.8887 · rel 1e-08 | 5.05 (Δ +0%) ✓ | 2.8887 (Δ +0%) ✓ | 2.8916 (Δ +0%) ✓ |
| sample_time_51 | 3.0487 · rel 1e-08 | 5.283333 (Δ +0%) ✓ | 3.0487 (Δ +0%) ✓ | 3.0523 (Δ +0%) ✓ |
| sample_time_52 | 3.2087 · rel 1e-08 | 5.5 (Δ +0%) ✓ | 3.2087 (Δ +0%) ✓ | 3.2129 (Δ +0%) ✓ |
| sample_time_53 | 3.3687 · rel 1e-08 | 5.733333 (Δ +0%) ✓ | 3.3687 (Δ +0%) ✓ | 3.3735 (Δ +0%) ✓ |
| sample_time_54 | 3.5287 · rel 1e-08 | 5.95 (Δ +0%) ✓ | 3.5287 (Δ +0%) ✓ | 3.5342 (Δ +0%) ✓ |
| sample_time_55 | 3.6887 · rel 1e-08 | 6.183333 (Δ +0%) ✓ | 3.6887 (Δ +0%) ✓ | 3.6948 (Δ +0%) ✓ |
| sample_time_56 | 3.8487 · rel 1e-08 | 6.4 (Δ +0%) ✓ | 3.8487 (Δ +0%) ✓ | 3.8555 (Δ +0%) ✓ |
| sample_time_57 | 4.0087 · rel 1e-08 | 6.633333 (Δ +0%) ✓ | 4.0087 (Δ +0%) ✓ | 4.0161 (Δ +0%) ✓ |
| sample_time_58 | 4.1847 · rel 1e-08 | 6.85 (Δ +0%) ✓ | 4.1847 (Δ +0%) ✓ | 4.1768 (Δ +0%) ✓ |
| sample_time_59 | 4.3447 · rel 1e-08 | 7.083333 (Δ +0%) ✓ | 4.3447 (Δ +0%) ✓ | 4.3374 (Δ +0%) ✓ |
| sample_time_60 | 4.5047 · rel 1e-08 | 7.3 (Δ +0%) ✓ | 4.5047 (Δ +0%) ✓ | 4.4981 (Δ +0%) ✓ |
| sample_time_61 | 4.6647 · rel 1e-08 | 7.533333 (Δ +0%) ✓ | 4.6647 (Δ +0%) ✓ | 4.6587 (Δ +0%) ✓ |
| sample_time_62 | 4.8247 · rel 1e-08 | 7.75 (Δ +0%) ✓ | 4.8247 (Δ +0%) ✓ | 4.8194 (Δ +0%) ✓ |
| sample_time_63 | 4.9847 · rel 1e-08 | 7.983333 (Δ +0%) ✓ | 4.9847 (Δ +0%) ✓ | 4.98 (Δ +0%) ✓ |
| mean_lum_0 | [12, 245] · inclusive interval | — | 150.2264 (Δ to band +0) ✓ | 128.5975 (Δ to band +0) ✓ |
| nonblack_frac_0 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_0 | 10 · inclusive interval | — | 23.9365 (Δ +13.94) ✓ | 56.25159 (Δ +46.25) ✓ |
| lum_span_0 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_1 | [12, 245] · inclusive interval | — | 149.8874 (Δ to band +0) ✓ | 128.5716 (Δ to band +0) ✓ |
| nonblack_frac_1 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_1 | 10 · inclusive interval | — | 24.72325 (Δ +14.72) ✓ | 56.24117 (Δ +46.24) ✓ |
| lum_span_1 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_2 | [12, 245] · inclusive interval | — | 149.8849 (Δ to band +0) ✓ | 128.5595 (Δ to band +0) ✓ |
| nonblack_frac_2 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_2 | 10 · inclusive interval | — | 24.7265 (Δ +14.73) ✓ | 56.23985 (Δ +46.24) ✓ |
| lum_span_2 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_3 | [12, 245] · inclusive interval | — | 149.8856 (Δ to band +0) ✓ | 128.5478 (Δ to band +0) ✓ |
| nonblack_frac_3 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_3 | 10 · inclusive interval | — | 24.72576 (Δ +14.73) ✓ | 56.23676 (Δ +46.24) ✓ |
| lum_span_3 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_4 | [12, 245] · inclusive interval | — | 149.886 (Δ to band +0) ✓ | 128.5353 (Δ to band +0) ✓ |
| nonblack_frac_4 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_4 | 10 · inclusive interval | — | 24.72511 (Δ +14.73) ✓ | 56.23496 (Δ +46.23) ✓ |
| lum_span_4 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_4 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_5 | [12, 245] · inclusive interval | — | 148.3486 (Δ to band +0) ✓ | 128.524 (Δ to band +0) ✓ |
| nonblack_frac_5 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_5 | 10 · inclusive interval | — | 31.82643 (Δ +21.83) ✓ | 56.23324 (Δ +46.23) ✓ |
| lum_span_5 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_5 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_6 | [12, 245] · inclusive interval | — | 145.8582 (Δ to band +0) ✓ | 128.5126 (Δ to band +0) ✓ |
| nonblack_frac_6 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_6 | 10 · inclusive interval | — | 40.50413 (Δ +30.5) ✓ | 56.23221 (Δ +46.23) ✓ |
| lum_span_6 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_6 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_7 | [12, 245] · inclusive interval | — | 144.0325 (Δ to band +0) ✓ | 128.5001 (Δ to band +0) ✓ |
| nonblack_frac_7 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_7 | 10 · inclusive interval | — | 46.23923 (Δ +36.24) ✓ | 56.23137 (Δ +46.23) ✓ |
| lum_span_7 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_7 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_8 | [12, 245] · inclusive interval | — | 142.1832 (Δ to band +0) ✓ | 128.4888 (Δ to band +0) ✓ |
| nonblack_frac_8 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_8 | 10 · inclusive interval | — | 51.04224 (Δ +41.04) ✓ | 56.2301 (Δ +46.23) ✓ |
| lum_span_8 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_8 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_9 | [12, 245] · inclusive interval | — | 140.3474 (Δ to band +0) ✓ | 128.47 (Δ to band +0) ✓ |
| nonblack_frac_9 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_9 | 10 · inclusive interval | — | 52.07789 (Δ +42.08) ✓ | 56.23713 (Δ +46.24) ✓ |
| lum_span_9 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| lag_9 | 8 · rel 0.03 | — | 8 (Δ +1.465e-12%) ✓ | 8 (Δ +2.864e-12%) ✓ |
| gap_9 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_10 | [12, 245] · inclusive interval | — | 138.4948 (Δ to band +0) ✓ | 128.4386 (Δ to band +0) ✓ |
| nonblack_frac_10 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_10 | 10 · inclusive interval | — | 52.09002 (Δ +42.09) ✓ | 56.23661 (Δ +46.24) ✓ |
| lum_span_10 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| lag_10 | 8 · rel 0.03 | — | 8 (Δ +1.465e-12%) ✓ | 8 (Δ +4.263e-12%) ✓ |
| gap_10 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_11 | [12, 245] · inclusive interval | — | 137.4952 (Δ to band +0) ✓ | 128.441 (Δ to band +0) ✓ |
| nonblack_frac_11 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_11 | 10 · inclusive interval | — | 52.09495 (Δ +42.09) ✓ | 56.24382 (Δ +46.24) ✓ |
| lum_span_11 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| lag_11 | 8 · rel 0.03 | — | 8 (Δ +2.864e-12%) ✓ | 8 (Δ +2.864e-12%) ✓ |
| gap_11 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_12 | [12, 245] · inclusive interval | — | 138.3277 (Δ to band +0) ✓ | 128.4003 (Δ to band +0) ✓ |
| nonblack_frac_12 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_12 | 10 · inclusive interval | — | 52.14058 (Δ +42.14) ✓ | 56.26895 (Δ +46.27) ✓ |
| lum_span_12 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_13 | [12, 245] · inclusive interval | — | 139.5251 (Δ to band +0) ✓ | 128.3805 (Δ to band +0) ✓ |
| nonblack_frac_13 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_13 | 10 · inclusive interval | — | 52.09472 (Δ +42.09) ✓ | 56.28483 (Δ +46.28) ✓ |
| lum_span_13 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_14 | [12, 245] · inclusive interval | — | 139.5132 (Δ to band +0) ✓ | 128.4072 (Δ to band +0) ✓ |
| nonblack_frac_14 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_14 | 10 · inclusive interval | — | 52.09748 (Δ +42.1) ✓ | 56.28492 (Δ +46.28) ✓ |
| lum_span_14 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 153 (Δ to band +0) ✓ |
| mean_lum_15 | [12, 245] · inclusive interval | — | 139.514 (Δ to band +0) ✓ | 128.4328 (Δ to band +0) ✓ |
| nonblack_frac_15 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_15 | 10 · inclusive interval | — | 52.09752 (Δ +42.1) ✓ | 56.28661 (Δ +46.29) ✓ |
| lum_span_15 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| mean_lum_16 | [12, 245] · inclusive interval | — | 139.5162 (Δ to band +0) ✓ | 128.4403 (Δ to band +0) ✓ |
| nonblack_frac_16 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_16 | 10 · inclusive interval | — | 52.09689 (Δ +42.1) ✓ | 56.28713 (Δ +46.29) ✓ |
| lum_span_16 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_16 | True · required | — | True ✓ | True ✓ |
| lag_16 | 8.4905 · rel 0.03 | — | 8.490398 (Δ -0.001203%) ✓ | 8.511431 (Δ +0.1522%) ✓ |
| gap_16 | [11.74434, 15.74434] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_17 | [12, 245] · inclusive interval | — | 139.5161 (Δ to band +0) ✓ | 128.4309 (Δ to band +0) ✓ |
| nonblack_frac_17 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_17 | 10 · inclusive interval | — | 52.09688 (Δ +42.1) ✓ | 56.28314 (Δ +46.28) ✓ |
| lum_span_17 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_17 | True · required | — | True ✓ | True ✓ |
| lag_17 | 8.4905 · rel 0.03 | — | 8.49048 (Δ -0.0002408%) ✓ | 8.571312 (Δ +0.8568%) ✓ |
| gap_17 | [11.74448, 15.74448] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_18 | [12, 245] · inclusive interval | — | 139.5175 (Δ to band +0) ✓ | 128.4184 (Δ to band +0) ✓ |
| nonblack_frac_18 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_18 | 10 · inclusive interval | — | 52.09657 (Δ +42.1) ✓ | 56.28437 (Δ +46.28) ✓ |
| lum_span_18 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_18 | True · required | — | True ✓ | True ✓ |
| lag_18 | 8.4905 · rel 0.03 | — | 8.490496 (Δ -4.821e-05%) ✓ | 8.536373 (Δ +0.4456%) ✓ |
| gap_18 | [11.7445, 15.7445] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_19 | [12, 245] · inclusive interval | — | 139.5166 (Δ to band +0) ✓ | 128.4055 (Δ to band +0) ✓ |
| nonblack_frac_19 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_19 | 10 · inclusive interval | — | 52.09679 (Δ +42.1) ✓ | 56.28625 (Δ +46.29) ✓ |
| lum_span_19 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_19 | True · required | — | True ✓ | True ✓ |
| lag_19 | 8.4905 · rel 0.03 | — | 8.490499 (Δ -9.629e-06%) ✓ | 8.556657 (Δ +0.6843%) ✓ |
| gap_19 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_20 | [12, 245] · inclusive interval | — | 139.5154 (Δ to band +0) ✓ | 128.3892 (Δ to band +0) ✓ |
| nonblack_frac_20 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_20 | 10 · inclusive interval | — | 52.09714 (Δ +42.1) ✓ | 56.29011 (Δ +46.29) ✓ |
| lum_span_20 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_20 | True · required | — | True ✓ | True ✓ |
| lag_20 | 8.4905 · rel 0.03 | — | 8.4905 (Δ -1.904e-06%) ✓ | 8.565455 (Δ +0.7878%) ✓ |
| gap_20 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_21 | [12, 245] · inclusive interval | — | 139.5134 (Δ to band +0) ✓ | 128.376 (Δ to band +0) ✓ |
| nonblack_frac_21 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_21 | 10 · inclusive interval | — | 52.0976 (Δ +42.1) ✓ | 56.29895 (Δ +46.3) ✓ |
| lum_span_21 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_21 | True · required | — | True ✓ | True ✓ |
| lag_21 | 8.4905 · rel 0.03 | — | 8.4905 (Δ -3.579e-07%) ✓ | 8.534201 (Δ +0.4201%) ✓ |
| gap_21 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_22 | [12, 245] · inclusive interval | — | 139.5152 (Δ to band +0) ✓ | 128.3467 (Δ to band +0) ✓ |
| nonblack_frac_22 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_22 | 10 · inclusive interval | — | 52.09716 (Δ +42.1) ✓ | 56.30281 (Δ +46.3) ✓ |
| lum_span_22 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_22 | True · required | — | True ✓ | True ✓ |
| lag_22 | 8.4905 · rel 0.03 | — | 8.4905 (Δ -4.863e-08%) ✓ | 8.53075 (Δ +0.3795%) ✓ |
| gap_22 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_23 | [12, 245] · inclusive interval | — | 139.5172 (Δ to band +0) ✓ | 128.3162 (Δ to band +0) ✓ |
| nonblack_frac_23 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_23 | 10 · inclusive interval | — | 52.09659 (Δ +42.1) ✓ | 56.30415 (Δ +46.3) ✓ |
| lum_span_23 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_23 | True · required | — | True ✓ | True ✓ |
| lag_23 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +1.31e-08%) ✓ | 8.532915 (Δ +0.405%) ✓ |
| gap_23 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_24 | [12, 245] · inclusive interval | — | 139.5169 (Δ to band +0) ✓ | 128.2907 (Δ to band +0) ✓ |
| nonblack_frac_24 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_24 | 10 · inclusive interval | — | 52.09665 (Δ +42.1) ✓ | 56.30654 (Δ +46.31) ✓ |
| lum_span_24 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_24 | True · required | — | True ✓ | True ✓ |
| lag_24 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.534e-08%) ✓ | 8.549744 (Δ +0.603%) ✓ |
| gap_24 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_25 | [12, 245] · inclusive interval | — | 139.5162 (Δ to band +0) ✓ | 128.2672 (Δ to band +0) ✓ |
| nonblack_frac_25 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_25 | 10 · inclusive interval | — | 52.09693 (Δ +42.1) ✓ | 56.30771 (Δ +46.31) ✓ |
| lum_span_25 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_25 | True · required | — | True ✓ | True ✓ |
| lag_25 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.772e-08%) ✓ | 8.500053 (Δ +0.01828%) ✓ |
| gap_25 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_26 | [12, 245] · inclusive interval | — | 139.5153 (Δ to band +0) ✓ | 128.2407 (Δ to band +0) ✓ |
| nonblack_frac_26 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_26 | 10 · inclusive interval | — | 52.09712 (Δ +42.1) ✓ | 56.30962 (Δ +46.31) ✓ |
| lum_span_26 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_26 | True · required | — | True ✓ | True ✓ |
| lag_26 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.815e-08%) ✓ | 8.525202 (Δ +0.3142%) ✓ |
| gap_26 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_27 | [12, 245] · inclusive interval | — | 139.5154 (Δ to band +0) ✓ | 128.2047 (Δ to band +0) ✓ |
| nonblack_frac_27 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_27 | 10 · inclusive interval | — | 52.09715 (Δ +42.1) ✓ | 56.30987 (Δ +46.31) ✓ |
| lum_span_27 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_27 | True · required | — | True ✓ | True ✓ |
| lag_27 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.825e-08%) ✓ | 8.545122 (Δ +0.5486%) ✓ |
| gap_27 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_28 | [12, 245] · inclusive interval | — | 139.5153 (Δ to band +0) ✓ | 128.1524 (Δ to band +0) ✓ |
| nonblack_frac_28 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_28 | 10 · inclusive interval | — | 52.09712 (Δ +42.1) ✓ | 56.30819 (Δ +46.31) ✓ |
| lum_span_28 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_28 | True · required | — | True ✓ | True ✓ |
| lag_28 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.579123 (Δ +0.9487%) ✓ |
| gap_28 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_29 | [12, 245] · inclusive interval | — | 139.5177 (Δ to band +0) ✓ | 128.0927 (Δ to band +0) ✓ |
| nonblack_frac_29 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_29 | 10 · inclusive interval | — | 52.0965 (Δ +42.1) ✓ | 56.30784 (Δ +46.31) ✓ |
| lum_span_29 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_29 | True · required | — | True ✓ | True ✓ |
| lag_29 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.573997 (Δ +0.8884%) ✓ |
| gap_29 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_30 | [12, 245] · inclusive interval | — | 139.5177 (Δ to band +0) ✓ | 128.0431 (Δ to band +0) ✓ |
| nonblack_frac_30 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_30 | 10 · inclusive interval | — | 52.09648 (Δ +42.1) ✓ | 56.31026 (Δ +46.31) ✓ |
| lum_span_30 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_30 | True · required | — | True ✓ | True ✓ |
| lag_30 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.583345 (Δ +0.9983%) ✓ |
| gap_30 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_31 | [12, 245] · inclusive interval | — | 139.5139 (Δ to band +0) ✓ | 128.0206 (Δ to band +0) ✓ |
| nonblack_frac_31 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_31 | 10 · inclusive interval | — | 52.09737 (Δ +42.1) ✓ | 56.31163 (Δ +46.31) ✓ |
| lum_span_31 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_31 | True · required | — | True ✓ | True ✓ |
| lag_31 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.52011 (Δ +0.2543%) ✓ |
| gap_31 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_32 | [12, 245] · inclusive interval | — | 150.3871 (Δ to band +0) ✓ | 128.5975 (Δ to band +0) ✓ |
| nonblack_frac_32 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_32 | 10 · inclusive interval | — | 23.63242 (Δ +13.63) ✓ | 56.25159 (Δ +46.25) ✓ |
| lum_span_32 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_33 | [12, 245] · inclusive interval | — | 150.3878 (Δ to band +0) ✓ | 128.5702 (Δ to band +0) ✓ |
| nonblack_frac_33 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_33 | 10 · inclusive interval | — | 23.63156 (Δ +13.63) ✓ | 56.24064 (Δ +46.24) ✓ |
| lum_span_33 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_34 | [12, 245] · inclusive interval | — | 150.3895 (Δ to band +0) ✓ | 128.5582 (Δ to band +0) ✓ |
| nonblack_frac_34 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_34 | 10 · inclusive interval | — | 23.62923 (Δ +13.63) ✓ | 56.23919 (Δ +46.24) ✓ |
| lum_span_34 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_35 | [12, 245] · inclusive interval | — | 150.3896 (Δ to band +0) ✓ | 128.5464 (Δ to band +0) ✓ |
| nonblack_frac_35 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_35 | 10 · inclusive interval | — | 23.62885 (Δ +13.63) ✓ | 56.23638 (Δ +46.24) ✓ |
| lum_span_35 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_36 | [12, 245] · inclusive interval | — | 150.3911 (Δ to band +0) ✓ | 128.5343 (Δ to band +0) ✓ |
| nonblack_frac_36 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_36 | 10 · inclusive interval | — | 23.62659 (Δ +13.63) ✓ | 56.2346 (Δ +46.23) ✓ |
| lum_span_36 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_36 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_37 | [12, 245] · inclusive interval | — | 148.8595 (Δ to band +0) ✓ | 128.5221 (Δ to band +0) ✓ |
| nonblack_frac_37 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_37 | 10 · inclusive interval | — | 31.02992 (Δ +21.03) ✓ | 56.23251 (Δ +46.23) ✓ |
| lum_span_37 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_37 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_38 | [12, 245] · inclusive interval | — | 146.3589 (Δ to band +0) ✓ | 128.5106 (Δ to band +0) ✓ |
| nonblack_frac_38 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_38 | 10 · inclusive interval | — | 39.96187 (Δ +29.96) ✓ | 56.23257 (Δ +46.23) ✓ |
| lum_span_38 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_38 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_39 | [12, 245] · inclusive interval | — | 144.5318 (Δ to band +0) ✓ | 128.4989 (Δ to band +0) ✓ |
| nonblack_frac_39 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_39 | 10 · inclusive interval | — | 45.82599 (Δ +35.83) ✓ | 56.23068 (Δ +46.23) ✓ |
| lum_span_39 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_39 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_40 | [12, 245] · inclusive interval | — | 142.6946 (Δ to band +0) ✓ | 128.4873 (Δ to band +0) ✓ |
| nonblack_frac_40 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_40 | 10 · inclusive interval | — | 50.72096 (Δ +40.72) ✓ | 56.2304 (Δ +46.23) ✓ |
| lum_span_40 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| gap_40 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_41 | [12, 245] · inclusive interval | — | 140.8501 (Δ to band +0) ✓ | 128.4677 (Δ to band +0) ✓ |
| nonblack_frac_41 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_41 | 10 · inclusive interval | — | 51.9746 (Δ +41.97) ✓ | 56.23658 (Δ +46.24) ✓ |
| lum_span_41 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| lag_41 | 0.8 · rel 0.03 | — | 0.8 (Δ -2.489e-11%) ✓ | 0.8 (Δ -2.489e-11%) ✓ |
| gap_41 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_42 | [12, 245] · inclusive interval | — | 139.0083 (Δ to band +0) ✓ | 128.4344 (Δ to band +0) ✓ |
| nonblack_frac_42 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_42 | 10 · inclusive interval | — | 51.98663 (Δ +41.99) ✓ | 56.23603 (Δ +46.24) ✓ |
| lum_span_42 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| lag_42 | 0.8 · rel 0.03 | — | 0.8 (Δ -1.101e-11%) ✓ | 0.8 (Δ -5.265e-11%) ✓ |
| gap_42 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_43 | [12, 245] · inclusive interval | — | 138.0121 (Δ to band +0) ✓ | 128.4411 (Δ to band +0) ✓ |
| nonblack_frac_43 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_43 | 10 · inclusive interval | — | 51.98895 (Δ +41.99) ✓ | 56.2446 (Δ +46.24) ✓ |
| lum_span_43 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| lag_43 | 0.8 · rel 0.03 | — | 0.8 (Δ -3.877e-11%) ✓ | 0.8 (Δ -3.877e-11%) ✓ |
| gap_43 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_44 | [12, 245] · inclusive interval | — | 138.8352 (Δ to band +0) ✓ | 128.3948 (Δ to band +0) ✓ |
| nonblack_frac_44 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_44 | 10 · inclusive interval | — | 52.01886 (Δ +42.02) ✓ | 56.27165 (Δ +46.27) ✓ |
| lum_span_44 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_45 | [12, 245] · inclusive interval | — | 139.9418 (Δ to band +0) ✓ | 128.3823 (Δ to band +0) ✓ |
| nonblack_frac_45 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_45 | 10 · inclusive interval | — | 52.01813 (Δ +42.02) ✓ | 56.28459 (Δ +46.28) ✓ |
| lum_span_45 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| mean_lum_46 | [12, 245] · inclusive interval | — | 139.9414 (Δ to band +0) ✓ | 128.4114 (Δ to band +0) ✓ |
| nonblack_frac_46 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_46 | 10 · inclusive interval | — | 52.01814 (Δ +42.02) ✓ | 56.28447 (Δ +46.28) ✓ |
| lum_span_46 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 173 (Δ to band +0) ✓ |
| mean_lum_47 | [12, 245] · inclusive interval | — | 139.9439 (Δ to band +0) ✓ | 128.435 (Δ to band +0) ✓ |
| nonblack_frac_47 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_47 | 10 · inclusive interval | — | 52.01749 (Δ +42.02) ✓ | 56.28565 (Δ +46.29) ✓ |
| lum_span_47 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| mean_lum_48 | [12, 245] · inclusive interval | — | 139.9462 (Δ to band +0) ✓ | 128.4377 (Δ to band +0) ✓ |
| nonblack_frac_48 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_48 | 10 · inclusive interval | — | 52.01688 (Δ +42.02) ✓ | 56.2875 (Δ +46.29) ✓ |
| lum_span_48 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_48 | True · required | — | True ✓ | True ✓ |
| lag_48 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -1.834e-10%) ✓ | 0.8023361 (Δ -0.3291%) ✓ |
| gap_48 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_49 | [12, 245] · inclusive interval | — | 139.9423 (Δ to band +0) ✓ | 128.4289 (Δ to band +0) ✓ |
| nonblack_frac_49 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_49 | 10 · inclusive interval | — | 52.0179 (Δ +42.02) ✓ | 56.28229 (Δ +46.28) ✓ |
| lum_span_49 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_49 | True · required | — | True ✓ | True ✓ |
| lag_49 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8031471 (Δ -0.2283%) ✓ |
| gap_49 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_50 | [12, 245] · inclusive interval | — | 139.9419 (Δ to band +0) ✓ | 128.4164 (Δ to band +0) ✓ |
| nonblack_frac_50 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_50 | 10 · inclusive interval | — | 52.018 (Δ +42.02) ✓ | 56.28321 (Δ +46.28) ✓ |
| lum_span_50 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_50 | True · required | — | True ✓ | True ✓ |
| lag_50 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -1.834e-10%) ✓ | 0.8021758 (Δ -0.349%) ✓ |
| gap_50 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_51 | [12, 245] · inclusive interval | — | 139.942 (Δ to band +0) ✓ | 128.4036 (Δ to band +0) ✓ |
| nonblack_frac_51 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_51 | 10 · inclusive interval | — | 52.01803 (Δ +42.02) ✓ | 56.28592 (Δ +46.29) ✓ |
| lum_span_51 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_51 | True · required | — | True ✓ | True ✓ |
| lag_51 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8133017 (Δ +1.033%) ✓ |
| gap_51 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_52 | [12, 245] · inclusive interval | — | 139.9423 (Δ to band +0) ✓ | 128.3862 (Δ to band +0) ✓ |
| nonblack_frac_52 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_52 | 10 · inclusive interval | — | 52.01797 (Δ +42.02) ✓ | 56.29224 (Δ +46.29) ✓ |
| lum_span_52 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_52 | True · required | — | True ✓ | True ✓ |
| lag_52 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -4.68e-09%) ✓ | 0.8013981 (Δ -0.4456%) ✓ |
| gap_52 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_53 | [12, 245] · inclusive interval | — | 139.9425 (Δ to band +0) ✓ | 128.3712 (Δ to band +0) ✓ |
| nonblack_frac_53 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_53 | 10 · inclusive interval | — | 52.0178 (Δ +42.02) ✓ | 56.2986 (Δ +46.3) ✓ |
| lum_span_53 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_53 | True · required | — | True ✓ | True ✓ |
| lag_53 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.804082 (Δ -0.1122%) ✓ |
| gap_53 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_54 | [12, 245] · inclusive interval | — | 139.9452 (Δ to band +0) ✓ | 128.3428 (Δ to band +0) ✓ |
| nonblack_frac_54 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_54 | 10 · inclusive interval | — | 52.01708 (Δ +42.02) ✓ | 56.30389 (Δ +46.3) ✓ |
| lum_span_54 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_54 | True · required | — | True ✓ | True ✓ |
| lag_54 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -4.869e-10%) ✓ | 0.8024099 (Δ -0.3199%) ✓ |
| gap_54 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_55 | [12, 245] · inclusive interval | — | 139.9451 (Δ to band +0) ✓ | 128.3137 (Δ to band +0) ✓ |
| nonblack_frac_55 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_55 | 10 · inclusive interval | — | 52.01721 (Δ +42.02) ✓ | 56.30264 (Δ +46.3) ✓ |
| lum_span_55 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_55 | True · required | — | True ✓ | True ✓ |
| lag_55 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8040242 (Δ -0.1194%) ✓ |
| gap_55 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_56 | [12, 245] · inclusive interval | — | 139.9407 (Δ to band +0) ✓ | 128.287 (Δ to band +0) ✓ |
| nonblack_frac_56 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_56 | 10 · inclusive interval | — | 52.01832 (Δ +42.02) ✓ | 56.30706 (Δ +46.31) ✓ |
| lum_span_56 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_56 | True · required | — | True ✓ | True ✓ |
| lag_56 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8024249 (Δ -0.318%) ✓ |
| gap_56 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_57 | [12, 245] · inclusive interval | — | 139.941 (Δ to band +0) ✓ | 128.2642 (Δ to band +0) ✓ |
| nonblack_frac_57 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_57 | 10 · inclusive interval | — | 52.01829 (Δ +42.02) ✓ | 56.30713 (Δ +46.31) ✓ |
| lum_span_57 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_57 | True · required | — | True ✓ | True ✓ |
| lag_57 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8021543 (Δ -0.3516%) ✓ |
| gap_57 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_58 | [12, 245] · inclusive interval | — | 139.944 (Δ to band +0) ✓ | 128.2377 (Δ to band +0) ✓ |
| nonblack_frac_58 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_58 | 10 · inclusive interval | — | 52.01745 (Δ +42.02) ✓ | 56.30902 (Δ +46.31) ✓ |
| lum_span_58 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_58 | True · required | — | True ✓ | True ✓ |
| lag_58 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8023977 (Δ -0.3214%) ✓ |
| gap_58 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_59 | [12, 245] · inclusive interval | — | 139.9444 (Δ to band +0) ✓ | 128.1985 (Δ to band +0) ✓ |
| nonblack_frac_59 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_59 | 10 · inclusive interval | — | 52.01737 (Δ +42.02) ✓ | 56.3093 (Δ +46.31) ✓ |
| lum_span_59 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_59 | True · required | — | True ✓ | True ✓ |
| lag_59 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -1.866e-09%) ✓ | 0.8041711 (Δ -0.1011%) ✓ |
| gap_59 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_60 | [12, 245] · inclusive interval | — | 139.944 (Δ to band +0) ✓ | 128.1452 (Δ to band +0) ✓ |
| nonblack_frac_60 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_60 | 10 · inclusive interval | — | 52.01747 (Δ +42.02) ✓ | 56.30799 (Δ +46.31) ✓ |
| lum_span_60 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_60 | True · required | — | True ✓ | True ✓ |
| lag_60 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.11e-10%) ✓ | 0.8022705 (Δ -0.3372%) ✓ |
| gap_60 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_61 | [12, 245] · inclusive interval | — | 139.9431 (Δ to band +0) ✓ | 128.0831 (Δ to band +0) ✓ |
| nonblack_frac_61 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_61 | 10 · inclusive interval | — | 52.01769 (Δ +42.02) ✓ | 56.30899 (Δ +46.31) ✓ |
| lum_span_61 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_61 | True · required | — | True ✓ | True ✓ |
| lag_61 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -5.145e-10%) ✓ | 0.8097494 (Δ +0.5919%) ✓ |
| gap_61 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_62 | [12, 245] · inclusive interval | — | 139.9421 (Δ to band +0) ✓ | 128.0391 (Δ to band +0) ✓ |
| nonblack_frac_62 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_62 | 10 · inclusive interval | — | 52.01798 (Δ +42.02) ✓ | 56.3104 (Δ +46.31) ✓ |
| lum_span_62 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_62 | True · required | — | True ✓ | True ✓ |
| lag_62 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8092133 (Δ +0.5253%) ✓ |
| gap_62 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_63 | [12, 245] · inclusive interval | — | 139.9406 (Δ to band +0) ✓ | 128.018 (Δ to band +0) ✓ |
| nonblack_frac_63 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_63 | 10 · inclusive interval | — | 52.01834 (Δ +42.02) ✓ | 56.31131 (Δ +46.31) ✓ |
| lum_span_63 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| contact_63 | True · required | — | True ✓ | True ✓ |
| lag_63 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8022752 (Δ -0.3366%) ✓ |
| gap_63 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| **Law pass** | | **FAIL** | **PASS** | **PASS** |

The Isaac source is a 6.0.1 render trace. Compare command, plate, cube and image luminance at the recorded ticks.

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) | Solver diagnostics |
|---|---|---|---|---|
| frames[10000,step 60].i | 0 | 0 (0.0%) | 0 (0.0%) |  |
| frames[10000,step 60].t_s | 1 | 1 (+0.0%) | 1 (+0.0%) |  |
| frames[10000,step 60].cmd_x_m | 0 | 0 (0.0%) | 0 (0.0%) |  |
| frames[10000,step 60].actual_x_m | 0 | 0 (0.0%) | 0 (0.0%) |  |
| frames[10000,step 60].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 60].cube_speed_mps | 7.41737e-06 | 0.000998365 (+13359.8%) | 9.05797e-19 (-100.0%) |  |
| frames[10000,step 60].frame_mean_luminance | 156.123 | 150.427 (-3.6%) | 128.597 (-17.6%) |  |
| frames[10000,step 60].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 60].sample_id | 60 | 60 (+0.0%) | 60 (+0.0%) |  |
| frames[10000,step 60].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 60].backoff_mm | 0 | 0 (0.0%) | 0 (0.0%) |  |
| frames[10000,step 74].i | 1 | 1 (+0.0%) | 1 (+0.0%) |  |
| frames[10000,step 74].t_s | 1.23333 | 1.23333 (+0.0%) | 1.23333 (+0.0%) |  |
| frames[10000,step 74].cmd_x_m | 0.0933333 | 0.0933333 (+0.0%) | 0.0933333 (+0.0%) |  |
| frames[10000,step 74].actual_x_m | 0.0883554 | 0.0853334 (-3.4%) | 0.0853336 (-3.4%) |  |
| frames[10000,step 74].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 74].cube_speed_mps | 7.68303e-06 | 0.000917603 (+11843.2%) | -6.81495e-19 (-100.0%) |  |
| frames[10000,step 74].frame_mean_luminance | 156.126 | 149.886 (-4.0%) | 128.566 (-17.7%) |  |
| frames[10000,step 74].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 74].sample_id | 74 | 74 (+0.0%) | 74 (+0.0%) |  |
| frames[10000,step 74].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 74].backoff_mm | 4.97798 | 7.99995 (+60.7%) | 7.99974 (+60.7%) |  |
| frames[10000,step 87].i | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 87].t_s | 1.45 | 1.45 (+0.0%) | 1.45 (+0.0%) |  |
| frames[10000,step 87].cmd_x_m | 0.18 | 0.18 (+0.0%) | 0.18 (+0.0%) |  |
| frames[10000,step 87].actual_x_m | 0.175022 | 0.172 (-1.7%) | 0.172 (-1.7%) |  |
| frames[10000,step 87].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 87].cube_speed_mps | 1.86993e-06 | 0.000805216 (+42961.3%) | 1.78036e-14 (-100.0%) |  |
| frames[10000,step 87].frame_mean_luminance | 156.128 | 149.889 (-4.0%) | 128.55 (-17.7%) |  |
| frames[10000,step 87].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 87].sample_id | 87 | 87 (+0.0%) | 87 (+0.0%) |  |
| frames[10000,step 87].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 87].backoff_mm | 4.97795 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 101].i | 3 | 3 (+0.0%) | 3 (+0.0%) |  |
| frames[10000,step 101].t_s | 1.68333 | 1.68333 (+0.0%) | 1.68333 (+0.0%) |  |
| frames[10000,step 101].cmd_x_m | 0.273333 | 0.273333 (+0.0%) | 0.273333 (+0.0%) |  |
| frames[10000,step 101].actual_x_m | 0.268355 | 0.265333 (-1.1%) | 0.265333 (-1.1%) |  |
| frames[10000,step 101].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 101].cube_speed_mps | 7.67259e-06 | 0.000699528 (+9017.2%) | -3.60718e-15 (-100.0%) |  |
| frames[10000,step 101].frame_mean_luminance | 156.129 | 149.887 (-4.0%) | 128.533 (-17.7%) |  |
| frames[10000,step 101].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 101].sample_id | 101 | 101 (+0.0%) | 101 (+0.0%) |  |
| frames[10000,step 101].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 101].backoff_mm | 4.97793 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 114].i | 4 | 4 (+0.0%) | 4 (+0.0%) |  |
| frames[10000,step 114].t_s | 1.9 | 1.9 (+0.0%) | 1.9 (+0.0%) |  |
| frames[10000,step 114].cmd_x_m | 0.36 | 0.36 (+0.0%) | 0.36 (+0.0%) |  |
| frames[10000,step 114].actual_x_m | 0.355022 | 0.352 (-0.9%) | 0.352 (-0.9%) |  |
| frames[10000,step 114].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 114].cube_speed_mps | 1.44941e-05 | 0.00061385 (+4135.2%) | 1.32592e-14 (-100.0%) |  |
| frames[10000,step 114].frame_mean_luminance | 156.132 | 146.934 (-5.9%) | 128.517 (-17.7%) |  |
| frames[10000,step 114].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 114].sample_id | 114 | 114 (+0.0%) | 114 (+0.0%) |  |
| frames[10000,step 114].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 114].backoff_mm | 4.97793 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 128].i | 5 | 5 (+0.0%) | 5 (+0.0%) |  |
| frames[10000,step 128].t_s | 2.13333 | 2.13333 (+0.0%) | 2.13333 (+0.0%) |  |
| frames[10000,step 128].cmd_x_m | 0.453333 | 0.453333 (+0.0%) | 0.453333 (+0.0%) |  |
| frames[10000,step 128].actual_x_m | 0.448355 | 0.445333 (-0.7%) | 0.445333 (-0.7%) |  |
| frames[10000,step 128].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 128].cube_speed_mps | 2.84303e-06 | 0.00053328 (+18657.5%) | 5.05455e-13 (-100.0%) |  |
| frames[10000,step 128].frame_mean_luminance | 156.134 | 143.999 (-7.8%) | 128.499 (-17.7%) |  |
| frames[10000,step 128].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 128].sample_id | 128 | 128 (+0.0%) | 128 (+0.0%) |  |
| frames[10000,step 128].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 128].backoff_mm | 4.97793 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 141].i | 6 | 6 (+0.0%) | 6 (+0.0%) |  |
| frames[10000,step 141].t_s | 2.35 | 2.35 (+0.0%) | 2.35 (+0.0%) |  |
| frames[10000,step 141].cmd_x_m | 0.54 | 0.54 (+0.0%) | 0.54 (+0.0%) |  |
| frames[10000,step 141].actual_x_m | 0.535022 | 0.532 (-0.6%) | 0.532 (-0.6%) |  |
| frames[10000,step 141].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 141].cube_speed_mps | 7.31957e-06 | 0.000467964 (+6293.3%) | 3.77715e-13 (-100.0%) |  |
| frames[10000,step 141].frame_mean_luminance | 156.136 | 141.506 (-9.4%) | 128.481 (-17.7%) |  |
| frames[10000,step 141].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 141].sample_id | 141 | 141 (+0.0%) | 141 (+0.0%) |  |
| frames[10000,step 141].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 141].backoff_mm | 4.97816 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 155].i | 7 | 7 (+0.0%) | 7 (+0.0%) |  |
| frames[10000,step 155].t_s | 2.58333 | 2.58333 (+0.0%) | 2.58333 (-0.0%) |  |
| frames[10000,step 155].cmd_x_m | 0.633333 | 0.633333 (+0.0%) | 0.633333 (+0.0%) |  |
| frames[10000,step 155].actual_x_m | 0.628355 | 0.625333 (-0.5%) | 0.625333 (-0.5%) |  |
| frames[10000,step 155].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 155].cube_speed_mps | 2.74069e-06 | 0.000406542 (+14733.6%) | -6.81557e-12 (-100.0%) |  |
| frames[10000,step 155].frame_mean_luminance | 156.134 | 138.837 (-11.1%) | 128.443 (-17.7%) |  |
| frames[10000,step 155].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 155].sample_id | 155 | 155 (+0.0%) | 155 (+0.0%) |  |
| frames[10000,step 155].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 155].backoff_mm | 4.97825 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 168].i | 8 | 8 (+0.0%) | 8 (+0.0%) |  |
| frames[10000,step 168].t_s | 2.8 | 2.8 (+0.0%) | 2.8 (+0.0%) |  |
| frames[10000,step 168].cmd_x_m | 0.72 | 0.72 (+0.0%) | 0.72 (+0.0%) |  |
| frames[10000,step 168].actual_x_m | 0.715022 | 0.712 (-0.4%) | 0.712 (-0.4%) |  |
| frames[10000,step 168].cube_x_m | 1 | 1 (-0.0%) | 1 (-0.0%) |  |
| frames[10000,step 168].cube_speed_mps | 7.69864e-06 | 0.000356749 (+4533.9%) | 8.71155e-13 (-100.0%) |  |
| frames[10000,step 168].frame_mean_luminance | 156.121 | 137.647 (-11.8%) | 128.441 (-17.7%) |  |
| frames[10000,step 168].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 168].sample_id | 168 | 168 (+0.0%) | 168 (+0.0%) |  |
| frames[10000,step 168].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 168].backoff_mm | 4.97821 | 8 (+60.7%) | 8 (+60.7%) |  |
| frames[10000,step 182].i | 9 | 9 (+0.0%) | 9 (+0.0%) |  |
| frames[10000,step 182].t_s | 3.03333 | 3.03333 (+0.0%) | 3.03333 (+0.0%) |  |
| frames[10000,step 182].cmd_x_m | 0.813333 | 0.813333 (+0.0%) | 0.813333 (+0.0%) |  |
| frames[10000,step 182].actual_x_m | 0.80651 | 0.805333 (-0.1%) | 0.805333 (-0.1%) |  |
| frames[10000,step 182].cube_x_m | 1.00652 | 1 (-0.6%) | 1 (-0.6%) |  |
| frames[10000,step 182].cube_speed_mps | 0.339075 | 0.000309924 (-99.9%) | 3.02418e-12 (-100.0%) |  |
| frames[10000,step 182].frame_mean_luminance | 156.102 | 139.766 (-10.5%) | 128.371 (-17.8%) |  |
| frames[10000,step 182].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 182].sample_id | 182 | 182 (+0.0%) | 182 (+0.0%) |  |
| frames[10000,step 182].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 182].backoff_mm | 6.82306 | 8 (+17.2%) | 8 (+17.2%) |  |
| frames[10000,step 195].i | 10 | 10 (+0.0%) | 10 (+0.0%) |  |
| frames[10000,step 195].t_s | 3.25 | 3.25 (+0.0%) | 3.25 (+0.0%) |  |
| frames[10000,step 195].cmd_x_m | 0.9 | 0.9 (+0.0%) | 0.9 (+0.0%) |  |
| frames[10000,step 195].actual_x_m | 0.894472 | 0.888688 (-0.6%) | 0.889415 (-0.6%) |  |
| frames[10000,step 195].cube_x_m | 1.09451 | 1.08357 (-1.0%) | 1.08863 (-0.5%) |  |
| frames[10000,step 195].cube_speed_mps | 0.400036 | 0.394254 (-1.4%) | 0.453243 (+13.3%) |  |
| frames[10000,step 195].frame_mean_luminance | 156.101 | 139.558 (-10.6%) | 128.406 (-17.7%) |  |
| frames[10000,step 195].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 195].sample_id | 195 | 195 (+0.0%) | 195 (+0.0%) |  |
| frames[10000,step 195].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 195].backoff_mm | 5.52847 | 11.3123 (+104.6%) | 10.5852 (+91.5%) |  |
| frames[10000,step 209].i | 11 | 11 (+0.0%) | 11 (+0.0%) |  |
| frames[10000,step 209].t_s | 3.48333 | 3.48333 (+0.0%) | 3.48333 (+0.0%) |  |
| frames[10000,step 209].cmd_x_m | 0.993333 | 0.993333 (+0.0%) | 0.993333 (+0.0%) |  |
| frames[10000,step 209].actual_x_m | 0.987805 | 0.981793 (-0.6%) | 0.985399 (-0.2%) |  |
| frames[10000,step 209].cube_x_m | 1.18784 | 1.17691 (-0.9%) | 1.19004 (+0.2%) |  |
| frames[10000,step 209].cube_speed_mps | 0.400057 | 0.400913 (+0.2%) | 0.348601 (-12.9%) |  |
| frames[10000,step 209].frame_mean_luminance | 156.102 | 139.551 (-10.6%) | 128.442 (-17.7%) |  |
| frames[10000,step 209].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 209].sample_id | 209 | 209 (+0.0%) | 209 (+0.0%) |  |
| frames[10000,step 209].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 209].backoff_mm | 5.52868 | 11.54 (+108.7%) | 7.93482 (+43.5%) |  |
| frames[10000,step 222].i | 12 | 12 (+0.0%) | 12 (+0.0%) |  |
| frames[10000,step 222].t_s | 3.7 | 3.7 (+0.0%) | 3.7 (+0.0%) |  |
| frames[10000,step 222].cmd_x_m | 1.08 | 1.08 (-0.0%) | 1.08 (+0.0%) |  |
| frames[10000,step 222].actual_x_m | 1.07447 | 1.06846 (-0.6%) | 1.07199 (-0.2%) |  |
| frames[10000,step 222].cube_x_m | 1.2745 | 1.26379 (-0.8%) | 1.26903 (-0.4%) |  |
| frames[10000,step 222].cube_speed_mps | 0.399922 | 0.401 (+0.3%) | 0.185467 (-53.6%) |  |
| frames[10000,step 222].frame_mean_luminance | 156.102 | 139.541 (-10.6%) | 128.432 (-17.7%) |  |
| frames[10000,step 222].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 222].sample_id | 222 | 222 (+0.0%) | 222 (+0.0%) |  |
| frames[10000,step 222].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 222].backoff_mm | 5.52912 | 11.5449 (+108.8%) | 8.01207 (+44.9%) |  |
| frames[10000,step 236].i | 13 | 13 (+0.0%) | 13 (+0.0%) |  |
| frames[10000,step 236].t_s | 3.93333 | 3.93333 (+0.0%) | 3.93333 (+0.0%) |  |
| frames[10000,step 236].cmd_x_m | 1.17333 | 1.17333 (+0.0%) | 1.17333 (+0.0%) |  |
| frames[10000,step 236].actual_x_m | 1.1678 | 1.16179 (-0.5%) | 1.16541 (-0.2%) |  |
| frames[10000,step 236].cube_x_m | 1.36784 | 1.35735 (-0.8%) | 1.36802 (+0.0%) |  |
| frames[10000,step 236].cube_speed_mps | 0.399957 | 0.400999 (+0.3%) | 0.460012 (+15.0%) |  |
| frames[10000,step 236].frame_mean_luminance | 156.103 | 139.527 (-10.6%) | 128.415 (-17.7%) |  |
| frames[10000,step 236].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 236].sample_id | 236 | 236 (+0.0%) | 236 (+0.0%) |  |
| frames[10000,step 236].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 236].backoff_mm | 5.52897 | 11.545 (+108.8%) | 7.92431 (+43.3%) |  |
| frames[10000,step 249].i | 14 | 14 (+0.0%) | 14 (+0.0%) |  |
| frames[10000,step 249].t_s | 4.15 | 4.15 (+0.0%) | 4.15 (+0.0%) |  |
| frames[10000,step 249].cmd_x_m | 1.26 | 1.26 (+0.0%) | 1.26 (+0.0%) |  |
| frames[10000,step 249].actual_x_m | 1.25447 | 1.24845 (-0.5%) | 1.25201 (-0.2%) |  |
| frames[10000,step 249].cube_x_m | 1.4545 | 1.44424 (-0.7%) | 1.46391 (+0.6%) |  |
| frames[10000,step 249].cube_speed_mps | 0.400036 | 0.400999 (+0.2%) | 0.234147 (-41.5%) |  |
| frames[10000,step 249].frame_mean_luminance | 156.101 | 139.52 (-10.6%) | 128.404 (-17.7%) |  |
| frames[10000,step 249].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 249].sample_id | 249 | 249 (+0.0%) | 249 (+0.0%) |  |
| frames[10000,step 249].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 249].backoff_mm | 5.52858 | 11.545 (+108.8%) | 7.99347 (+44.6%) |  |
| frames[10000,step 263].i | 15 | 15 (+0.0%) | 15 (+0.0%) |  |
| frames[10000,step 263].t_s | 4.38333 | 4.38333 (+0.0%) | 4.38333 (+0.0%) |  |
| frames[10000,step 263].cmd_x_m | 1.35333 | 1.35333 (+0.0%) | 1.35333 (+0.0%) |  |
| frames[10000,step 263].actual_x_m | 1.34781 | 1.34179 (-0.4%) | 1.34532 (-0.2%) |  |
| frames[10000,step 263].cube_x_m | 1.54784 | 1.5378 (-0.6%) | 1.55876 (+0.7%) |  |
| frames[10000,step 263].cube_speed_mps | 0.400065 | 0.400999 (+0.2%) | 0.249449 (-37.6%) |  |
| frames[10000,step 263].frame_mean_luminance | 156.1 | 139.515 (-10.6%) | 128.38 (-17.8%) |  |
| frames[10000,step 263].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 263].sample_id | 263 | 263 (+0.0%) | 263 (+0.0%) |  |
| frames[10000,step 263].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 263].backoff_mm | 5.52831 | 11.545 (+108.8%) | 8.01709 (+45.0%) |  |
| frames[10000,step 276].i | 16 | 16 (+0.0%) | 16 (+0.0%) |  |
| frames[10000,step 276].t_s | 4.6 | 4.6 (+0.0%) | 4.6 (+0.0%) |  |
| frames[10000,step 276].cmd_x_m | 1.44 | 1.44 (+0.0%) | 1.44 (+0.0%) |  |
| frames[10000,step 276].actual_x_m | 1.43447 | 1.42845 (-0.4%) | 1.43199 (-0.2%) |  |
| frames[10000,step 276].cube_x_m | 1.6345 | 1.62469 (-0.6%) | 1.62775 (-0.4%) |  |
| frames[10000,step 276].cube_speed_mps | 0.399943 | 0.400999 (+0.3%) | 0.0620382 (-84.5%) |  |
| frames[10000,step 276].frame_mean_luminance | 156.101 | 139.507 (-10.6%) | 128.335 (-17.8%) |  |
| frames[10000,step 276].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 276].sample_id | 276 | 276 (+0.0%) | 276 (+0.0%) |  |
| frames[10000,step 276].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 276].backoff_mm | 5.52935 | 11.545 (+108.8%) | 8.01066 (+44.9%) |  |
| frames[10000,step 290].i | 17 | 17 (+0.0%) | 17 (+0.0%) |  |
| frames[10000,step 290].t_s | 4.83333 | 4.83333 (+0.0%) | 4.83333 (+0.0%) |  |
| frames[10000,step 290].cmd_x_m | 1.53333 | 1.53333 (-0.0%) | 1.53333 (+0.0%) |  |
| frames[10000,step 290].actual_x_m | 1.5278 | 1.52179 (-0.4%) | 1.52321 (-0.3%) |  |
| frames[10000,step 290].cube_x_m | 1.72784 | 1.71825 (-0.6%) | 1.72016 (-0.4%) |  |
| frames[10000,step 290].cube_speed_mps | 0.399936 | 0.400999 (+0.3%) | 0.365397 (-8.6%) |  |
| frames[10000,step 290].frame_mean_luminance | 156.1 | 139.484 (-10.6%) | 128.297 (-17.8%) |  |
| frames[10000,step 290].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 290].sample_id | 290 | 290 (+0.0%) | 290 (+0.0%) |  |
| frames[10000,step 290].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 290].backoff_mm | 5.52908 | 11.545 (+108.8%) | 10.1218 (+83.1%) |  |
| frames[10000,step 303].i | 18 | 18 (+0.0%) | 18 (+0.0%) |  |
| frames[10000,step 303].t_s | 5.05 | 5.05 (+0.0%) | 5.05 (+0.0%) |  |
| frames[10000,step 303].cmd_x_m | 1.62 | 1.62 (+0.0%) | 1.62 (+0.0%) |  |
| frames[10000,step 303].actual_x_m | 1.61447 | 1.60845 (-0.4%) | 1.61208 (-0.1%) |  |
| frames[10000,step 303].cube_x_m | 1.8145 | 1.80514 (-0.5%) | 1.81775 (+0.2%) |  |
| frames[10000,step 303].cube_speed_mps | 0.40005 | 0.400999 (+0.2%) | 0.41339 (+3.3%) |  |
| frames[10000,step 303].frame_mean_luminance | 156.099 | 139.477 (-10.6%) | 128.26 (-17.8%) |  |
| frames[10000,step 303].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 303].sample_id | 303 | 303 (+0.0%) | 303 (+0.0%) |  |
| frames[10000,step 303].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 303].backoff_mm | 5.52868 | 11.545 (+108.8%) | 7.91515 (+43.2%) |  |
| frames[10000,step 317].i | 19 | 19 (+0.0%) | 19 (+0.0%) |  |
| frames[10000,step 317].t_s | 5.28333 | 5.28333 (+0.0%) | 5.28333 (+0.0%) |  |
| frames[10000,step 317].cmd_x_m | 1.71333 | 1.71333 (+0.0%) | 1.71333 (+0.0%) |  |
| frames[10000,step 317].actual_x_m | 1.70781 | 1.70179 (-0.4%) | 1.70532 (-0.1%) |  |
| frames[10000,step 317].cube_x_m | 1.90784 | 1.8987 (-0.5%) | 1.90034 (-0.4%) |  |
| frames[10000,step 317].cube_speed_mps | 0.400065 | 0.400999 (+0.2%) | 0.0715802 (-82.1%) |  |
| frames[10000,step 317].frame_mean_luminance | 156.099 | 139.474 (-10.7%) | 128.218 (-17.9%) |  |
| frames[10000,step 317].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 317].sample_id | 317 | 317 (+0.0%) | 317 (+0.0%) |  |
| frames[10000,step 317].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 317].backoff_mm | 5.5283 | 11.545 (+108.8%) | 8.01258 (+44.9%) |  |
| frames[10000,step 330].i | 20 | 20 (+0.0%) | 20 (+0.0%) |  |
| frames[10000,step 330].t_s | 5.5 | 5.5 (+0.0%) | 5.5 (+0.0%) |  |
| frames[10000,step 330].cmd_x_m | 1.8 | 1.8 (+0.0%) | 1.8 (+0.0%) |  |
| frames[10000,step 330].actual_x_m | 1.79447 | 1.78845 (-0.3%) | 1.79046 (-0.2%) |  |
| frames[10000,step 330].cube_x_m | 1.9945 | 1.98559 (-0.4%) | 1.99279 (-0.1%) |  |
| frames[10000,step 330].cube_speed_mps | 0.399964 | 0.400999 (+0.3%) | 0.692982 (+73.3%) |  |
| frames[10000,step 330].frame_mean_luminance | 156.099 | 139.466 (-10.7%) | 128.151 (-17.9%) |  |
| frames[10000,step 330].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 330].sample_id | 330 | 330 (+0.0%) | 330 (+0.0%) |  |
| frames[10000,step 330].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 330].backoff_mm | 5.52886 | 11.545 (+108.8%) | 9.54287 (+72.6%) |  |
| frames[10000,step 344].i | 21 | 21 (+0.0%) | 21 (+0.0%) |  |
| frames[10000,step 344].t_s | 5.73333 | 5.73333 (+0.0%) | 5.73333 (+0.0%) |  |
| frames[10000,step 344].cmd_x_m | 1.89333 | 1.89333 (+0.0%) | 1.89333 (+0.0%) |  |
| frames[10000,step 344].actual_x_m | 1.8878 | 1.88179 (-0.3%) | 1.88535 (-0.1%) |  |
| frames[10000,step 344].cube_x_m | 2.08784 | 2.07915 (-0.4%) | 2.0871 (-0.0%) |  |
| frames[10000,step 344].cube_speed_mps | 0.399943 | 0.400999 (+0.3%) | 0.368835 (-7.8%) |  |
| frames[10000,step 344].frame_mean_luminance | 156.098 | 139.453 (-10.7%) | 128.065 (-18.0%) |  |
| frames[10000,step 344].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 344].sample_id | 344 | 344 (+0.0%) | 344 (+0.0%) |  |
| frames[10000,step 344].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 344].backoff_mm | 5.5293 | 11.545 (+108.8%) | 7.98154 (+44.3%) |  |
| frames[10000,step 357].i | 22 | 22 (+0.0%) | 22 (+0.0%) |  |
| frames[10000,step 357].t_s | 5.95 | 5.95 (+0.0%) | 5.95 (+0.0%) |  |
| frames[10000,step 357].cmd_x_m | 1.98 | 1.98 (+0.0%) | 1.98 (+0.0%) |  |
| frames[10000,step 357].actual_x_m | 1.97447 | 1.96845 (-0.3%) | 1.97008 (-0.2%) |  |
| frames[10000,step 357].cube_x_m | 2.1745 | 2.16604 (-0.4%) | 2.17189 (-0.1%) |  |
| frames[10000,step 357].cube_speed_mps | 0.400057 | 0.400999 (+0.2%) | 0.631045 (+57.7%) |  |
| frames[10000,step 357].frame_mean_luminance | 156.097 | 139.445 (-10.7%) | 128.022 (-18.0%) |  |
| frames[10000,step 357].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 357].sample_id | 357 | 357 (+0.0%) | 357 (+0.0%) |  |
| frames[10000,step 357].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 357].backoff_mm | 5.52843 | 11.545 (+108.8%) | 9.92409 (+79.5%) |  |
| frames[10000,step 371].i | 23 | 23 (+0.0%) | 23 (+0.0%) |  |
| frames[10000,step 371].t_s | 6.18333 | 6.18333 (+0.0%) | 6.18333 (+0.0%) |  |
| frames[10000,step 371].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 371].actual_x_m | 2 | 1.9995 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 371].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.2083 (+0.1%) |  |
| frames[10000,step 371].cube_speed_mps | 1.4433e-05 | 4.64798e-05 (+222.0%) | -0.000419859 (-3009.0%) |  |
| frames[10000,step 371].frame_mean_luminance | 156.099 | 139.983 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 371].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 371].sample_id | 371 | 371 (+0.0%) | 371 (+0.0%) |  |
| frames[10000,step 371].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 371].backoff_mm | 0.000357628 | 0.502436 (+140391.3%) | -0.00156076 (-536.4%) |  |
| frames[10000,step 384].i | 24 | 24 (+0.0%) | 24 (+0.0%) |  |
| frames[10000,step 384].t_s | 6.4 | 6.4 (+0.0%) | 6.4 (+0.0%) |  |
| frames[10000,step 384].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 384].actual_x_m | 2 | 1.99949 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 384].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 384].cube_speed_mps | 1.4453e-05 | 4.11986e-05 (+185.1%) | -1.2264e-05 (-184.9%) |  |
| frames[10000,step 384].frame_mean_luminance | 156.099 | 139.983 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 384].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 384].sample_id | 384 | 384 (+0.0%) | 384 (+0.0%) |  |
| frames[10000,step 384].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 384].backoff_mm | 0.000357628 | 0.506235 (+141453.5%) | -1.86212e-07 (-100.1%) |  |
| frames[10000,step 398].i | 25 | 25 (+0.0%) | 25 (+0.0%) |  |
| frames[10000,step 398].t_s | 6.63333 | 6.63333 (+0.0%) | 6.63333 (+0.0%) |  |
| frames[10000,step 398].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 398].actual_x_m | 2 | 1.99949 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 398].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 398].cube_speed_mps | 1.44437e-05 | 3.57908e-05 (+147.8%) | -2.8792e-07 (-102.0%) |  |
| frames[10000,step 398].frame_mean_luminance | 156.098 | 139.983 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 398].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 398].sample_id | 398 | 398 (+0.0%) | 398 (+0.0%) |  |
| frames[10000,step 398].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 398].backoff_mm | 0.000357628 | 0.509599 (+142394.1%) | -6.21725e-12 (-100.0%) |  |
| frames[10000,step 411].i | 26 | 26 (+0.0%) | 26 (+0.0%) |  |
| frames[10000,step 411].t_s | 6.85 | 6.85 (+0.0%) | 6.85 (+0.0%) |  |
| frames[10000,step 411].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 411].actual_x_m | 2 | 1.99949 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 411].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 411].cube_speed_mps | 1.44706e-05 | 3.10928e-05 (+114.9%) | -8.84678e-09 (-100.1%) |  |
| frames[10000,step 411].frame_mean_luminance | 156.098 | 139.983 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 411].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 411].sample_id | 411 | 411 (+0.0%) | 411 (+0.0%) |  |
| frames[10000,step 411].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 411].backoff_mm | 0.000357628 | 0.51304 (+143356.3%) | 0 (-100.0%) |  |
| frames[10000,step 425].i | 27 | 27 (+0.0%) | 27 (+0.0%) |  |
| frames[10000,step 425].t_s | 7.08333 | 7.08333 (+0.0%) | 7.08333 (+0.0%) |  |
| frames[10000,step 425].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 425].actual_x_m | 2 | 1.99948 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 425].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 425].cube_speed_mps | 1.44459e-05 | 2.72843e-05 (+88.9%) | -2.07954e-10 (-100.0%) |  |
| frames[10000,step 425].frame_mean_luminance | 156.099 | 139.983 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 425].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 425].sample_id | 425 | 425 (+0.0%) | 425 (+0.0%) |  |
| frames[10000,step 425].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 425].backoff_mm | 0.000357628 | 0.516222 (+144246.2%) | 0 (-100.0%) |  |
| frames[10000,step 438].i | 28 | 28 (+0.0%) | 28 (+0.0%) |  |
| frames[10000,step 438].t_s | 7.3 | 7.3 (+0.0%) | 7.3 (+0.0%) |  |
| frames[10000,step 438].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 438].actual_x_m | 2 | 1.99948 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 438].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 438].cube_speed_mps | 1.43713e-05 | 2.41842e-05 (+68.3%) | -6.38984e-12 (-100.0%) |  |
| frames[10000,step 438].frame_mean_luminance | 156.098 | 139.983 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 438].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 438].sample_id | 438 | 438 (+0.0%) | 438 (+0.0%) |  |
| frames[10000,step 438].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 438].backoff_mm | 0.000357628 | 0.518441 (+144866.6%) | 0 (-100.0%) |  |
| frames[10000,step 452].i | 29 | 29 (+0.0%) | 29 (+0.0%) |  |
| frames[10000,step 452].t_s | 7.53333 | 7.53333 (+0.0%) | 7.53333 (+0.0%) |  |
| frames[10000,step 452].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 452].actual_x_m | 2 | 1.99948 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 452].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 452].cube_speed_mps | 1.49201e-05 | 2.07996e-05 (+39.4%) | 4.34589e-10 (-100.0%) |  |
| frames[10000,step 452].frame_mean_luminance | 156.098 | 139.982 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 452].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 452].sample_id | 452 | 452 (+0.0%) | 452 (+0.0%) |  |
| frames[10000,step 452].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 452].backoff_mm | 0.000357628 | 0.520558 (+145458.5%) | 0 (-100.0%) |  |
| frames[10000,step 465].i | 30 | 30 (+0.0%) | 30 (+0.0%) |  |
| frames[10000,step 465].t_s | 7.75 | 7.75 (+0.0%) | 7.75 (+0.0%) |  |
| frames[10000,step 465].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 465].actual_x_m | 2 | 1.99948 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 465].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 465].cube_speed_mps | 1.44664e-05 | 1.86225e-05 (+28.7%) | 1.96719e-10 (-100.0%) |  |
| frames[10000,step 465].frame_mean_luminance | 156.098 | 139.982 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 465].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 465].sample_id | 465 | 465 (+0.0%) | 465 (+0.0%) |  |
| frames[10000,step 465].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 465].backoff_mm | 0.000357628 | 0.522676 (+146050.8%) | 0 (-100.0%) |  |
| frames[10000,step 479].i | 31 | 31 (+0.0%) | 31 (+0.0%) |  |
| frames[10000,step 479].t_s | 7.98333 | 7.98333 (+0.0%) | 7.98333 (+0.0%) |  |
| frames[10000,step 479].cmd_x_m | 2 | 2 (+0.0%) | 2 (+0.0%) |  |
| frames[10000,step 479].actual_x_m | 2 | 1.99948 (-0.0%) | 2 (+0.0%) |  |
| frames[10000,step 479].cube_x_m | 2.20583 | 2.19946 (-0.3%) | 2.20828 (+0.1%) |  |
| frames[10000,step 479].cube_speed_mps | 1.43366e-05 | 1.58561e-05 (+10.6%) | 1.66581e-10 (-100.0%) |  |
| frames[10000,step 479].frame_mean_luminance | 156.097 | 139.982 (-10.3%) | 128.013 (-18.0%) |  |
| frames[10000,step 479].k | 10000 | 10000 (+0.0%) | 10000 (+0.0%) |  |
| frames[10000,step 479].sample_id | 479 | 479 (+0.0%) | 479 (+0.0%) |  |
| frames[10000,step 479].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | 0.0166667 (+0.0%) |  |
| frames[10000,step 479].backoff_mm | 0.000357628 | 0.52368 (+146331.4%) | 0 (-100.0%) |  |
| frames[1e+06,step 60].i | 0 | 0 (0.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 60].step | 60 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 60].t_s | 1 | 1 (+0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 60].cmd_x_m | 0 | 0 (0.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 60].actual_x_m | 0 | 0 (0.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 60].back_off_mm | 0 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 60].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 60].cube_speed_mps | 7.41737e-06 | 0.000998365 (+13359.8%) | N/A | MuJoCo: unstable (raw 9.05797e-19) |
| frames[1e+06,step 60].frame_mean_pixel | 156.085 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 60].frame_mean_luminance | 156.123 | 150.427 (-3.6%) | N/A | MuJoCo: unstable (raw 128.597) |
| frames[1e+06,step 60].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 60].sample_id | 60 | 60 (+0.0%) | N/A | MuJoCo: unstable (raw 60) |
| frames[1e+06,step 60].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 60].backoff_mm | 0 | 0 (0.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 74].i | 1 | 1 (+0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 74].step | 74 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 74].t_s | 1.23333 | 1.23333 (+0.0%) | N/A | MuJoCo: unstable (raw 1.23333) |
| frames[1e+06,step 74].cmd_x_m | 0.0933333 | 0.0933333 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0933333) |
| frames[1e+06,step 74].actual_x_m | 0.0933327 | 0.0925333 (-0.9%) | N/A | MuJoCo: unstable (raw -164.003) |
| frames[1e+06,step 74].back_off_mm | 0.000677605 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 74].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 74].cube_speed_mps | 7.68303e-06 | 0.000917603 (+11843.2%) | N/A | MuJoCo: unstable (raw -5.30417e-15) |
| frames[1e+06,step 74].frame_mean_pixel | 156.088 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 74].frame_mean_luminance | 156.127 | 150.393 (-3.7%) | N/A | MuJoCo: unstable (raw 128.824) |
| frames[1e+06,step 74].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 74].sample_id | 74 | 74 (+0.0%) | N/A | MuJoCo: unstable (raw 74) |
| frames[1e+06,step 74].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 74].backoff_mm | 0.000677605 | 0.8 (+117962.8%) | N/A | MuJoCo: unstable (raw 164096) |
| frames[1e+06,step 87].i | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 87].step | 87 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 87].t_s | 1.45 | 1.45 (+0.0%) | N/A | MuJoCo: unstable (raw 1.45) |
| frames[1e+06,step 87].cmd_x_m | 0.18 | 0.18 (+0.0%) | N/A | MuJoCo: unstable (raw 0.18) |
| frames[1e+06,step 87].actual_x_m | 0.179999 | 0.1792 (-0.4%) | N/A | MuJoCo: unstable (raw -8.11959) |
| frames[1e+06,step 87].back_off_mm | 0.000648499 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 87].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 87].cube_speed_mps | 1.86993e-06 | 0.000805216 (+42961.3%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 87].frame_mean_pixel | 156.09 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 87].frame_mean_luminance | 156.129 | 150.391 (-3.7%) | N/A | MuJoCo: unstable (raw 128.825) |
| frames[1e+06,step 87].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 87].sample_id | 87 | 87 (+0.0%) | N/A | MuJoCo: unstable (raw 87) |
| frames[1e+06,step 87].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 87].backoff_mm | 0.000648499 | 0.8 (+123261.9%) | N/A | MuJoCo: unstable (raw 8299.59) |
| frames[1e+06,step 101].i | 3 | 3 (+0.0%) | N/A | MuJoCo: unstable (raw 3) |
| frames[1e+06,step 101].step | 101 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 101].t_s | 1.68333 | 1.68333 (+0.0%) | N/A | MuJoCo: unstable (raw 1.68333) |
| frames[1e+06,step 101].cmd_x_m | 0.273333 | 0.273333 (+0.0%) | N/A | MuJoCo: unstable (raw 0.273333) |
| frames[1e+06,step 101].actual_x_m | 0.273333 | 0.272533 (-0.3%) | N/A | MuJoCo: unstable (raw -12.6968) |
| frames[1e+06,step 101].back_off_mm | 0.000677903 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 101].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 101].cube_speed_mps | 7.67259e-06 | 0.000699528 (+9017.2%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 101].frame_mean_pixel | 156.09 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 101].frame_mean_luminance | 156.128 | 150.387 (-3.7%) | N/A | MuJoCo: unstable (raw 128.825) |
| frames[1e+06,step 101].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 101].sample_id | 101 | 101 (+0.0%) | N/A | MuJoCo: unstable (raw 101) |
| frames[1e+06,step 101].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 101].backoff_mm | 0.000677903 | 0.8 (+117910.9%) | N/A | MuJoCo: unstable (raw 12970.1) |
| frames[1e+06,step 114].i | 4 | 4 (+0.0%) | N/A | MuJoCo: unstable (raw 4) |
| frames[1e+06,step 114].step | 114 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 114].t_s | 1.9 | 1.9 (+0.0%) | N/A | MuJoCo: unstable (raw 1.9) |
| frames[1e+06,step 114].cmd_x_m | 0.36 | 0.36 (+0.0%) | N/A | MuJoCo: unstable (raw 0.36) |
| frames[1e+06,step 114].actual_x_m | 0.359999 | 0.3592 (-0.2%) | N/A | MuJoCo: unstable (raw 2.85868) |
| frames[1e+06,step 114].back_off_mm | 0.000671148 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 114].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 114].cube_speed_mps | 1.44941e-05 | 0.00061385 (+4135.2%) | N/A | MuJoCo: unstable (raw -3.58886e-15) |
| frames[1e+06,step 114].frame_mean_pixel | 156.092 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 114].frame_mean_luminance | 156.131 | 147.436 (-5.6%) | N/A | MuJoCo: unstable (raw 128.217) |
| frames[1e+06,step 114].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 114].sample_id | 114 | 114 (+0.0%) | N/A | MuJoCo: unstable (raw 114) |
| frames[1e+06,step 114].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 114].backoff_mm | 0.000671148 | 0.8 (+119098.7%) | N/A | MuJoCo: unstable (raw -2498.68) |
| frames[1e+06,step 128].i | 5 | 5 (+0.0%) | N/A | MuJoCo: unstable (raw 5) |
| frames[1e+06,step 128].step | 128 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 128].t_s | 2.13333 | 2.13333 (+0.0%) | N/A | MuJoCo: unstable (raw 2.13333) |
| frames[1e+06,step 128].cmd_x_m | 0.453333 | 0.453333 (+0.0%) | N/A | MuJoCo: unstable (raw 0.453333) |
| frames[1e+06,step 128].actual_x_m | 0.453333 | 0.452533 (-0.2%) | N/A | MuJoCo: unstable (raw 3.61381) |
| frames[1e+06,step 128].back_off_mm | 0.000670751 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 128].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 128].cube_speed_mps | 2.84303e-06 | 0.00053328 (+18657.5%) | N/A | MuJoCo: unstable (raw -3.58886e-15) |
| frames[1e+06,step 128].frame_mean_pixel | 156.097 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 128].frame_mean_luminance | 156.135 | 144.504 (-7.4%) | N/A | MuJoCo: unstable (raw 128.277) |
| frames[1e+06,step 128].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 128].sample_id | 128 | 128 (+0.0%) | N/A | MuJoCo: unstable (raw 128) |
| frames[1e+06,step 128].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 128].backoff_mm | 0.000670751 | 0.8 (+119169.4%) | N/A | MuJoCo: unstable (raw -3160.47) |
| frames[1e+06,step 141].i | 6 | 6 (+0.0%) | N/A | MuJoCo: unstable (raw 6) |
| frames[1e+06,step 141].step | 141 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 141].t_s | 2.35 | 2.35 (+0.0%) | N/A | MuJoCo: unstable (raw 2.35) |
| frames[1e+06,step 141].cmd_x_m | 0.54 | 0.54 (+0.0%) | N/A | MuJoCo: unstable (raw 0.54) |
| frames[1e+06,step 141].actual_x_m | 0.539999 | 0.5392 (-0.1%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 141].back_off_mm | 0.000693798 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 141].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 141].cube_speed_mps | 7.31957e-06 | 0.000467964 (+6293.3%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 141].frame_mean_pixel | 156.097 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 141].frame_mean_luminance | 156.136 | 142.012 (-9.0%) | N/A | MuJoCo: unstable (raw 128.593) |
| frames[1e+06,step 141].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 141].sample_id | 141 | 141 (+0.0%) | N/A | MuJoCo: unstable (raw 141) |
| frames[1e+06,step 141].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 141].backoff_mm | 0.000693798 | 0.8 (+115207.4%) | N/A | MuJoCo: unstable (raw 540) |
| frames[1e+06,step 155].i | 7 | 7 (+0.0%) | N/A | MuJoCo: unstable (raw 7) |
| frames[1e+06,step 155].step | 155 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 155].t_s | 2.58333 | 2.58333 (+0.0%) | N/A | MuJoCo: unstable (raw 2.58333) |
| frames[1e+06,step 155].cmd_x_m | 0.633333 | 0.633333 (+0.0%) | N/A | MuJoCo: unstable (raw 0.633333) |
| frames[1e+06,step 155].actual_x_m | 0.633333 | 0.632533 (-0.1%) | N/A | MuJoCo: unstable (raw -30.3516) |
| frames[1e+06,step 155].back_off_mm | 0.000663598 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 155].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 155].cube_speed_mps | 2.74069e-06 | 0.000406542 (+14733.6%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 155].frame_mean_pixel | 156.096 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 155].frame_mean_luminance | 156.134 | 139.338 (-10.8%) | N/A | MuJoCo: unstable (raw 128.812) |
| frames[1e+06,step 155].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 155].sample_id | 155 | 155 (+0.0%) | N/A | MuJoCo: unstable (raw 155) |
| frames[1e+06,step 155].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 155].backoff_mm | 0.000663598 | 0.8 (+120454.9%) | N/A | MuJoCo: unstable (raw 30984.9) |
| frames[1e+06,step 168].i | 8 | 8 (+0.0%) | N/A | MuJoCo: unstable (raw 8) |
| frames[1e+06,step 168].step | 168 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 168].t_s | 2.8 | 2.8 (+0.0%) | N/A | MuJoCo: unstable (raw 2.8) |
| frames[1e+06,step 168].cmd_x_m | 0.72 | 0.72 (+0.0%) | N/A | MuJoCo: unstable (raw 0.72) |
| frames[1e+06,step 168].actual_x_m | 0.719999 | 0.7192 (-0.1%) | N/A | MuJoCo: unstable (raw 247.638) |
| frames[1e+06,step 168].back_off_mm | 0.000686646 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 168].cube_x_m | 1 | 1 (-0.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 168].cube_speed_mps | 7.69864e-06 | 0.000356749 (+4533.9%) | N/A | MuJoCo: unstable (raw -8.02246e-15) |
| frames[1e+06,step 168].frame_mean_pixel | 156.087 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 168].frame_mean_luminance | 156.12 | 138.148 (-11.5%) | N/A | MuJoCo: unstable (raw 128.812) |
| frames[1e+06,step 168].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 168].sample_id | 168 | 168 (+0.0%) | N/A | MuJoCo: unstable (raw 168) |
| frames[1e+06,step 168].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 168].backoff_mm | 0.000686646 | 0.8 (+116408.5%) | N/A | MuJoCo: unstable (raw -246918) |
| frames[1e+06,step 182].i | 9 | 9 (+0.0%) | N/A | MuJoCo: unstable (raw 9) |
| frames[1e+06,step 182].step | 182 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 182].t_s | 3.03333 | 3.03333 (+0.0%) | N/A | MuJoCo: unstable (raw 3.03333) |
| frames[1e+06,step 182].cmd_x_m | 0.813333 | 0.813333 (+0.0%) | N/A | MuJoCo: unstable (raw 0.813333) |
| frames[1e+06,step 182].actual_x_m | 0.813308 | 0.80851 (-0.6%) | N/A | MuJoCo: unstable (raw 13706.1) |
| frames[1e+06,step 182].back_off_mm | 0.0250944 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 182].cube_x_m | 1.01323 | 1.00266 (-1.0%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 182].cube_speed_mps | 0.368158 | 0.159624 (-56.6%) | N/A | MuJoCo: unstable (raw -2.3404e-15) |
| frames[1e+06,step 182].frame_mean_pixel | 156.08 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 182].frame_mean_luminance | 156.105 | 139.963 (-10.3%) | N/A | MuJoCo: unstable (raw 128.812) |
| frames[1e+06,step 182].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 182].sample_id | 182 | 182 (+0.0%) | N/A | MuJoCo: unstable (raw 182) |
| frames[1e+06,step 182].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 182].backoff_mm | 0.0250944 | 4.82288 (+19119.0%) | N/A | MuJoCo: unstable (raw -1.37053e+07) |
| frames[1e+06,step 195].i | 10 | 10 (+0.0%) | N/A | MuJoCo: unstable (raw 10) |
| frames[1e+06,step 195].step | 195 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 195].t_s | 3.25 | 3.25 (+0.0%) | N/A | MuJoCo: unstable (raw 3.25) |
| frames[1e+06,step 195].cmd_x_m | 0.9 | 0.9 (+0.0%) | N/A | MuJoCo: unstable (raw 0.9) |
| frames[1e+06,step 195].actual_x_m | 0.900011 | 0.897674 (-0.3%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 195].back_off_mm | 0.0111818 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 195].cube_x_m | 1.10064 | 1.09204 (-0.8%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 195].cube_speed_mps | 0.44369 | 0.403577 (-9.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 195].frame_mean_pixel | 156.079 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 195].frame_mean_luminance | 156.103 | 140.084 (-10.3%) | N/A | MuJoCo: unstable (raw 128.586) |
| frames[1e+06,step 195].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 195].sample_id | 195 | 195 (+0.0%) | N/A | MuJoCo: unstable (raw 195) |
| frames[1e+06,step 195].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 195].backoff_mm | 0.0111818 | 2.32633 (+20704.6%) | N/A | MuJoCo: unstable (raw 900) |
| frames[1e+06,step 209].i | 11 | 11 (+0.0%) | N/A | MuJoCo: unstable (raw 11) |
| frames[1e+06,step 209].step | 209 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 209].t_s | 3.48333 | 3.48333 (+0.0%) | N/A | MuJoCo: unstable (raw 3.48333) |
| frames[1e+06,step 209].cmd_x_m | 0.993333 | 0.993333 (+0.0%) | N/A | MuJoCo: unstable (raw 0.993333) |
| frames[1e+06,step 209].actual_x_m | 0.993347 | 0.990977 (-0.2%) | N/A | MuJoCo: unstable (raw -48.0064) |
| frames[1e+06,step 209].back_off_mm | 0.0140731 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 209].cube_x_m | 1.1942 | 1.18558 (-0.7%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 209].cube_speed_mps | 0.459551 | 0.400995 (-12.7%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 209].frame_mean_pixel | 156.079 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 209].frame_mean_luminance | 156.103 | 140.084 (-10.3%) | N/A | MuJoCo: unstable (raw 128.812) |
| frames[1e+06,step 209].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 209].sample_id | 209 | 209 (+0.0%) | N/A | MuJoCo: unstable (raw 209) |
| frames[1e+06,step 209].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 209].backoff_mm | 0.0140731 | 2.35635 (+16643.7%) | N/A | MuJoCo: unstable (raw 48999.7) |
| frames[1e+06,step 222].i | 12 | 12 (+0.0%) | N/A | MuJoCo: unstable (raw 12) |
| frames[1e+06,step 222].step | 222 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 222].t_s | 3.7 | 3.7 (+0.0%) | N/A | MuJoCo: unstable (raw 3.7) |
| frames[1e+06,step 222].cmd_x_m | 1.08 | 1.08 (-0.0%) | N/A | MuJoCo: unstable (raw 1.08) |
| frames[1e+06,step 222].actual_x_m | 1.07997 | 1.07764 (-0.2%) | N/A | MuJoCo: unstable (raw 375.135) |
| frames[1e+06,step 222].back_off_mm | 0.0309515 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 222].cube_x_m | 1.27989 | 1.27246 (-0.6%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 222].cube_speed_mps | 0.344119 | 0.400999 (+16.5%) | N/A | MuJoCo: unstable (raw -8.02246e-15) |
| frames[1e+06,step 222].frame_mean_pixel | 156.079 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 222].frame_mean_luminance | 156.102 | 140.074 (-10.3%) | N/A | MuJoCo: unstable (raw 128.812) |
| frames[1e+06,step 222].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 222].sample_id | 222 | 222 (+0.0%) | N/A | MuJoCo: unstable (raw 222) |
| frames[1e+06,step 222].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 222].backoff_mm | 0.0309515 | 2.35592 (+7511.7%) | N/A | MuJoCo: unstable (raw -374055) |
| frames[1e+06,step 236].i | 13 | 13 (+0.0%) | N/A | MuJoCo: unstable (raw 13) |
| frames[1e+06,step 236].step | 236 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 236].t_s | 3.93333 | 3.93333 (+0.0%) | N/A | MuJoCo: unstable (raw 3.93333) |
| frames[1e+06,step 236].cmd_x_m | 1.17333 | 1.17333 (+0.0%) | N/A | MuJoCo: unstable (raw 1.17333) |
| frames[1e+06,step 236].actual_x_m | 1.1733 | 1.17098 (-0.2%) | N/A | MuJoCo: unstable (raw 20038.7) |
| frames[1e+06,step 236].back_off_mm | 0.0300868 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 236].cube_x_m | 1.37322 | 1.36603 (-0.5%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 236].cube_speed_mps | 0.343568 | 0.400999 (+16.7%) | N/A | MuJoCo: unstable (raw -2.3404e-15) |
| frames[1e+06,step 236].frame_mean_pixel | 156.079 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 236].frame_mean_luminance | 156.101 | 140.062 (-10.3%) | N/A | MuJoCo: unstable (raw 128.812) |
| frames[1e+06,step 236].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 236].sample_id | 236 | 236 (+0.0%) | N/A | MuJoCo: unstable (raw 236) |
| frames[1e+06,step 236].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 236].backoff_mm | 0.0300868 | 2.35593 (+7730.4%) | N/A | MuJoCo: unstable (raw -2.00375e+07) |
| frames[1e+06,step 249].i | 14 | 14 (+0.0%) | N/A | MuJoCo: unstable (raw 14) |
| frames[1e+06,step 249].step | 249 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 249].t_s | 4.15 | 4.15 (+0.0%) | N/A | MuJoCo: unstable (raw 4.15) |
| frames[1e+06,step 249].cmd_x_m | 1.26 | 1.26 (+0.0%) | N/A | MuJoCo: unstable (raw 1.26) |
| frames[1e+06,step 249].actual_x_m | 1.26001 | 1.25764 (-0.2%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 249].back_off_mm | 0.013938 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 249].cube_x_m | 1.46087 | 1.45291 (-0.5%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 249].cube_speed_mps | 0.459863 | 0.400999 (-12.8%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 249].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 249].frame_mean_luminance | 156.103 | 140.054 (-10.3%) | N/A | MuJoCo: unstable (raw 128.586) |
| frames[1e+06,step 249].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 249].sample_id | 249 | 249 (+0.0%) | N/A | MuJoCo: unstable (raw 249) |
| frames[1e+06,step 249].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 249].backoff_mm | 0.013938 | 2.35593 (+16803.0%) | N/A | MuJoCo: unstable (raw 1260) |
| frames[1e+06,step 263].i | 15 | 15 (+0.0%) | N/A | MuJoCo: unstable (raw 15) |
| frames[1e+06,step 263].step | 263 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 263].t_s | 4.38333 | 4.38333 (+0.0%) | N/A | MuJoCo: unstable (raw 4.38333) |
| frames[1e+06,step 263].cmd_x_m | 1.35333 | 1.35333 (+0.0%) | N/A | MuJoCo: unstable (raw 1.35333) |
| frames[1e+06,step 263].actual_x_m | 1.35334 | 1.35098 (-0.2%) | N/A | MuJoCo: unstable (raw -65.6612) |
| frames[1e+06,step 263].back_off_mm | 0.011584 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 263].cube_x_m | 1.55394 | 1.54648 (-0.5%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 263].cube_speed_mps | 0.441675 | 0.400999 (-9.2%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 263].frame_mean_pixel | 156.08 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 263].frame_mean_luminance | 156.102 | 140.045 (-10.3%) | N/A | MuJoCo: unstable (raw 128.822) |
| frames[1e+06,step 263].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 263].sample_id | 263 | 263 (+0.0%) | N/A | MuJoCo: unstable (raw 263) |
| frames[1e+06,step 263].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 263].backoff_mm | 0.011584 | 2.35593 (+20237.9%) | N/A | MuJoCo: unstable (raw 67014.6) |
| frames[1e+06,step 276].i | 16 | 16 (+0.0%) | N/A | MuJoCo: unstable (raw 16) |
| frames[1e+06,step 276].step | 276 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 276].t_s | 4.6 | 4.6 (+0.0%) | N/A | MuJoCo: unstable (raw 4.6) |
| frames[1e+06,step 276].cmd_x_m | 1.44 | 1.44 (+0.0%) | N/A | MuJoCo: unstable (raw 1.44) |
| frames[1e+06,step 276].actual_x_m | 1.43997 | 1.43764 (-0.2%) | N/A | MuJoCo: unstable (raw 502.632) |
| frames[1e+06,step 276].back_off_mm | 0.0297451 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 276].cube_x_m | 1.63989 | 1.63336 (-0.4%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 276].cube_speed_mps | 0.346749 | 0.400999 (+15.6%) | N/A | MuJoCo: unstable (raw -8.02246e-15) |
| frames[1e+06,step 276].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 276].frame_mean_luminance | 156.102 | 140.038 (-10.3%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 276].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 276].sample_id | 276 | 276 (+0.0%) | N/A | MuJoCo: unstable (raw 276) |
| frames[1e+06,step 276].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 276].backoff_mm | 0.0297451 | 2.35593 (+7820.4%) | N/A | MuJoCo: unstable (raw -501192) |
| frames[1e+06,step 290].i | 17 | 17 (+0.0%) | N/A | MuJoCo: unstable (raw 17) |
| frames[1e+06,step 290].step | 290 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 290].t_s | 4.83333 | 4.83333 (+0.0%) | N/A | MuJoCo: unstable (raw 4.83333) |
| frames[1e+06,step 290].cmd_x_m | 1.53333 | 1.53333 (-0.0%) | N/A | MuJoCo: unstable (raw 1.53333) |
| frames[1e+06,step 290].actual_x_m | 1.5333 | 1.53098 (-0.2%) | N/A | MuJoCo: unstable (raw 26371.3) |
| frames[1e+06,step 290].back_off_mm | 0.0304302 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 290].cube_x_m | 1.73322 | 1.72693 (-0.4%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 290].cube_speed_mps | 0.345295 | 0.400999 (+16.1%) | N/A | MuJoCo: unstable (raw -2.3404e-15) |
| frames[1e+06,step 290].frame_mean_pixel | 156.079 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 290].frame_mean_luminance | 156.101 | 140.02 (-10.3%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 290].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 290].sample_id | 290 | 290 (+0.0%) | N/A | MuJoCo: unstable (raw 290) |
| frames[1e+06,step 290].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 290].backoff_mm | 0.0304302 | 2.35593 (+7642.1%) | N/A | MuJoCo: unstable (raw -2.63698e+07) |
| frames[1e+06,step 303].i | 18 | 18 (+0.0%) | N/A | MuJoCo: unstable (raw 18) |
| frames[1e+06,step 303].step | 303 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 303].t_s | 5.05 | 5.05 (+0.0%) | N/A | MuJoCo: unstable (raw 5.05) |
| frames[1e+06,step 303].cmd_x_m | 1.62 | 1.62 (+0.0%) | N/A | MuJoCo: unstable (raw 1.62) |
| frames[1e+06,step 303].actual_x_m | 1.62001 | 1.61764 (-0.1%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 303].back_off_mm | 0.0125217 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 303].cube_x_m | 1.82062 | 1.81381 (-0.4%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 303].cube_speed_mps | 0.442867 | 0.400999 (-9.5%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 303].frame_mean_pixel | 156.082 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 303].frame_mean_luminance | 156.103 | 140.014 (-10.3%) | N/A | MuJoCo: unstable (raw 128.597) |
| frames[1e+06,step 303].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 303].sample_id | 303 | 303 (+0.0%) | N/A | MuJoCo: unstable (raw 303) |
| frames[1e+06,step 303].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 303].backoff_mm | 0.0125217 | 2.35593 (+18714.7%) | N/A | MuJoCo: unstable (raw 1620) |
| frames[1e+06,step 317].i | 19 | 19 (+0.0%) | N/A | MuJoCo: unstable (raw 19) |
| frames[1e+06,step 317].step | 317 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 317].t_s | 5.28333 | 5.28333 (+0.0%) | N/A | MuJoCo: unstable (raw 5.28333) |
| frames[1e+06,step 317].cmd_x_m | 1.71333 | 1.71333 (+0.0%) | N/A | MuJoCo: unstable (raw 1.71333) |
| frames[1e+06,step 317].actual_x_m | 1.71335 | 1.71098 (-0.1%) | N/A | MuJoCo: unstable (raw -83.3161) |
| frames[1e+06,step 317].back_off_mm | 0.0138632 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 317].cube_x_m | 1.91425 | 1.90738 (-0.4%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 317].cube_speed_mps | 0.462318 | 0.400999 (-13.3%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 317].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 317].frame_mean_luminance | 156.103 | 140.006 (-10.3%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 317].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 317].sample_id | 317 | 317 (+0.0%) | N/A | MuJoCo: unstable (raw 317) |
| frames[1e+06,step 317].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 317].backoff_mm | 0.0138632 | 2.35593 (+16894.1%) | N/A | MuJoCo: unstable (raw 85029.4) |
| frames[1e+06,step 330].i | 20 | 20 (+0.0%) | N/A | MuJoCo: unstable (raw 20) |
| frames[1e+06,step 330].step | 330 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 330].t_s | 5.5 | 5.5 (+0.0%) | N/A | MuJoCo: unstable (raw 5.5) |
| frames[1e+06,step 330].cmd_x_m | 1.8 | 1.8 (+0.0%) | N/A | MuJoCo: unstable (raw 1.8) |
| frames[1e+06,step 330].actual_x_m | 1.79997 | 1.79764 (-0.1%) | N/A | MuJoCo: unstable (raw 630.129) |
| frames[1e+06,step 330].back_off_mm | 0.0300884 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 330].cube_x_m | 1.99988 | 1.99426 (-0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 330].cube_speed_mps | 0.354076 | 0.400999 (+13.3%) | N/A | MuJoCo: unstable (raw -8.02246e-15) |
| frames[1e+06,step 330].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 330].frame_mean_luminance | 156.101 | 139.996 (-10.3%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 330].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 330].sample_id | 330 | 330 (+0.0%) | N/A | MuJoCo: unstable (raw 330) |
| frames[1e+06,step 330].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 330].backoff_mm | 0.0300884 | 2.35594 (+7730.0%) | N/A | MuJoCo: unstable (raw -628329) |
| frames[1e+06,step 344].i | 21 | 21 (+0.0%) | N/A | MuJoCo: unstable (raw 21) |
| frames[1e+06,step 344].step | 344 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 344].t_s | 5.73333 | 5.73333 (+0.0%) | N/A | MuJoCo: unstable (raw 5.73333) |
| frames[1e+06,step 344].cmd_x_m | 1.89333 | 1.89333 (+0.0%) | N/A | MuJoCo: unstable (raw 1.89333) |
| frames[1e+06,step 344].actual_x_m | 1.8933 | 1.89098 (-0.1%) | N/A | MuJoCo: unstable (raw 32703.9) |
| frames[1e+06,step 344].back_off_mm | 0.0329192 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 344].cube_x_m | 2.09322 | 2.08782 (-0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 344].cube_speed_mps | 0.354932 | 0.400999 (+13.0%) | N/A | MuJoCo: unstable (raw -2.3404e-15) |
| frames[1e+06,step 344].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 344].frame_mean_luminance | 156.102 | 139.987 (-10.3%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 344].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 344].sample_id | 344 | 344 (+0.0%) | N/A | MuJoCo: unstable (raw 344) |
| frames[1e+06,step 344].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 344].backoff_mm | 0.0329192 | 2.35594 (+7056.7%) | N/A | MuJoCo: unstable (raw -3.2702e+07) |
| frames[1e+06,step 357].i | 22 | 22 (+0.0%) | N/A | MuJoCo: unstable (raw 22) |
| frames[1e+06,step 357].step | 357 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 357].t_s | 5.95 | 5.95 (+0.0%) | N/A | MuJoCo: unstable (raw 5.95) |
| frames[1e+06,step 357].cmd_x_m | 1.98 | 1.98 (+0.0%) | N/A | MuJoCo: unstable (raw 1.98) |
| frames[1e+06,step 357].actual_x_m | 1.98001 | 1.97764 (-0.1%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 357].back_off_mm | 0.0146818 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 357].cube_x_m | 2.18079 | 2.17471 (-0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 357].cube_speed_mps | 0.453609 | 0.400999 (-11.6%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 357].frame_mean_pixel | 156.082 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 357].frame_mean_luminance | 156.102 | 139.979 (-10.3%) | N/A | MuJoCo: unstable (raw 128.597) |
| frames[1e+06,step 357].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 357].sample_id | 357 | 357 (+0.0%) | N/A | MuJoCo: unstable (raw 357) |
| frames[1e+06,step 357].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 357].backoff_mm | 0.0146818 | 2.35594 (+15946.6%) | N/A | MuJoCo: unstable (raw 1980) |
| frames[1e+06,step 371].i | 23 | 23 (+0.0%) | N/A | MuJoCo: unstable (raw 23) |
| frames[1e+06,step 371].step | 371 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 371].t_s | 6.18333 | 6.18333 (+0.0%) | N/A | MuJoCo: unstable (raw 6.18333) |
| frames[1e+06,step 371].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 371].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw -98.0823) |
| frames[1e+06,step 371].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 371].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 371].cube_speed_mps | 1.59702e-05 | 4.70117e-05 (+194.4%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 371].frame_mean_pixel | 156.082 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 371].frame_mean_luminance | 156.102 | 139.679 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 371].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 371].sample_id | 371 | 371 (+0.0%) | N/A | MuJoCo: unstable (raw 371) |
| frames[1e+06,step 371].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 371].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw 100082) |
| frames[1e+06,step 384].i | 24 | 24 (+0.0%) | N/A | MuJoCo: unstable (raw 24) |
| frames[1e+06,step 384].step | 384 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 384].t_s | 6.4 | 6.4 (+0.0%) | N/A | MuJoCo: unstable (raw 6.4) |
| frames[1e+06,step 384].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 384].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw 708.317) |
| frames[1e+06,step 384].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 384].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 384].cube_speed_mps | 1.45698e-05 | 4.08413e-05 (+180.3%) | N/A | MuJoCo: unstable (raw -8.02246e-15) |
| frames[1e+06,step 384].frame_mean_pixel | 156.08 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 384].frame_mean_luminance | 156.101 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 384].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 384].sample_id | 384 | 384 (+0.0%) | N/A | MuJoCo: unstable (raw 384) |
| frames[1e+06,step 384].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 384].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw -706317) |
| frames[1e+06,step 398].i | 25 | 25 (+0.0%) | N/A | MuJoCo: unstable (raw 25) |
| frames[1e+06,step 398].step | 398 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 398].t_s | 6.63333 | 6.63333 (+0.0%) | N/A | MuJoCo: unstable (raw 6.63333) |
| frames[1e+06,step 398].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 398].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw 35181.1) |
| frames[1e+06,step 398].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 398].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 398].cube_speed_mps | 2.87087e-05 | 3.54807e-05 (+23.6%) | N/A | MuJoCo: unstable (raw -2.3404e-15) |
| frames[1e+06,step 398].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 398].frame_mean_luminance | 156.101 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 398].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 398].sample_id | 398 | 398 (+0.0%) | N/A | MuJoCo: unstable (raw 398) |
| frames[1e+06,step 398].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 398].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw -3.51791e+07) |
| frames[1e+06,step 411].i | 26 | 26 (+0.0%) | N/A | MuJoCo: unstable (raw 26) |
| frames[1e+06,step 411].step | 411 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 411].t_s | 6.85 | 6.85 (+0.0%) | N/A | MuJoCo: unstable (raw 6.85) |
| frames[1e+06,step 411].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 411].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 411].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 411].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 411].cube_speed_mps | 1.44164e-05 | 3.14495e-05 (+118.2%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 411].frame_mean_pixel | 156.081 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 411].frame_mean_luminance | 156.102 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.597) |
| frames[1e+06,step 411].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 411].sample_id | 411 | 411 (+0.0%) | N/A | MuJoCo: unstable (raw 411) |
| frames[1e+06,step 411].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 411].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw 2000) |
| frames[1e+06,step 425].i | 27 | 27 (+0.0%) | N/A | MuJoCo: unstable (raw 27) |
| frames[1e+06,step 425].step | 425 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 425].t_s | 7.08333 | 7.08333 (+0.0%) | N/A | MuJoCo: unstable (raw 7.08333) |
| frames[1e+06,step 425].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 425].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw -98.0823) |
| frames[1e+06,step 425].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 425].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 425].cube_speed_mps | 2.86669e-05 | 2.75976e-05 (-3.7%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 425].frame_mean_pixel | 156.082 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 425].frame_mean_luminance | 156.102 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 425].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 425].sample_id | 425 | 425 (+0.0%) | N/A | MuJoCo: unstable (raw 425) |
| frames[1e+06,step 425].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 425].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw 100082) |
| frames[1e+06,step 438].i | 28 | 28 (+0.0%) | N/A | MuJoCo: unstable (raw 28) |
| frames[1e+06,step 438].step | 438 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 438].t_s | 7.3 | 7.3 (+0.0%) | N/A | MuJoCo: unstable (raw 7.3) |
| frames[1e+06,step 438].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 438].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw 708.317) |
| frames[1e+06,step 438].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 438].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 438].cube_speed_mps | 2.86974e-05 | 2.37356e-05 (-17.3%) | N/A | MuJoCo: unstable (raw -8.02246e-15) |
| frames[1e+06,step 438].frame_mean_pixel | 156.083 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 438].frame_mean_luminance | 156.103 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 438].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 438].sample_id | 438 | 438 (+0.0%) | N/A | MuJoCo: unstable (raw 438) |
| frames[1e+06,step 438].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 438].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw -706317) |
| frames[1e+06,step 452].i | 29 | 29 (+0.0%) | N/A | MuJoCo: unstable (raw 29) |
| frames[1e+06,step 452].step | 452 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 452].t_s | 7.53333 | 7.53333 (+0.0%) | N/A | MuJoCo: unstable (raw 7.53333) |
| frames[1e+06,step 452].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 452].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw 35181.1) |
| frames[1e+06,step 452].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 452].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 452].cube_speed_mps | 2.868e-05 | 2.10388e-05 (-26.6%) | N/A | MuJoCo: unstable (raw -2.3404e-15) |
| frames[1e+06,step 452].frame_mean_pixel | 156.083 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 452].frame_mean_luminance | 156.102 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 452].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 452].sample_id | 452 | 452 (+0.0%) | N/A | MuJoCo: unstable (raw 452) |
| frames[1e+06,step 452].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 452].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw -3.51791e+07) |
| frames[1e+06,step 465].i | 30 | 30 (+0.0%) | N/A | MuJoCo: unstable (raw 30) |
| frames[1e+06,step 465].step | 465 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 465].t_s | 7.75 | 7.75 (+0.0%) | N/A | MuJoCo: unstable (raw 7.75) |
| frames[1e+06,step 465].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 465].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 465].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 465].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 465].cube_speed_mps | 2.86669e-05 | 1.82774e-05 (-36.2%) | N/A | MuJoCo: unstable (raw 0) |
| frames[1e+06,step 465].frame_mean_pixel | 156.082 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 465].frame_mean_luminance | 156.102 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.597) |
| frames[1e+06,step 465].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 465].sample_id | 465 | 465 (+0.0%) | N/A | MuJoCo: unstable (raw 465) |
| frames[1e+06,step 465].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 465].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw 2000) |
| frames[1e+06,step 479].i | 31 | 31 (+0.0%) | N/A | MuJoCo: unstable (raw 31) |
| frames[1e+06,step 479].step | 479 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 479].t_s | 7.98333 | 7.98333 (+0.0%) | N/A | MuJoCo: unstable (raw 7.98333) |
| frames[1e+06,step 479].cmd_x_m | 2 | 2 (+0.0%) | N/A | MuJoCo: unstable (raw 2) |
| frames[1e+06,step 479].actual_x_m | 2 | 2 (-0.0%) | N/A | MuJoCo: unstable (raw -98.0823) |
| frames[1e+06,step 479].back_off_mm | 0.000238419 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 479].cube_x_m | 2.20002 | 2.20769 (+0.3%) | N/A | MuJoCo: unstable (raw 1) |
| frames[1e+06,step 479].cube_speed_mps | 2.8767e-05 | 1.62008e-05 (-43.7%) | N/A | MuJoCo: unstable (raw -1.165e-14) |
| frames[1e+06,step 479].frame_mean_pixel | 156.08 | N/A | N/A | MuJoCo: unstable |
| frames[1e+06,step 479].frame_mean_luminance | 156.101 | 139.678 (-10.5%) | N/A | MuJoCo: unstable (raw 128.823) |
| frames[1e+06,step 479].k | 1e+06 | 1e+06 (+0.0%) | N/A | MuJoCo: unstable (raw 1e+06) |
| frames[1e+06,step 479].sample_id | 479 | 479 (+0.0%) | N/A | MuJoCo: unstable (raw 479) |
| frames[1e+06,step 479].sample_dt_s | 0.0166667 | 0.0166667 (+0.0%) | N/A | MuJoCo: unstable (raw 0.0166667) |
| frames[1e+06,step 479].backoff_mm | 0.000238419 | 9.99516e-05 (-58.1%) | N/A | MuJoCo: unstable (raw 100082) |
| — | — | — | — | MuJoCo: unstable evidence at frames[1e+06,step 101], frames[1e+06,step 114], frames[1e+06,step 128], frames[1e+06,step 141], frames[1e+06,step 155], frames[1e+06,step 168], frames[1e+06,step 182], frames[1e+06,step 195], frames[1e+06,step 209], frames[1e+06,step 222], frames[1e+06,step 236], frames[1e+06,step 249], frames[1e+06,step 263], frames[1e+06,step 276], frames[1e+06,step 290], frames[1e+06,step 303], frames[1e+06,step 317], frames[1e+06,step 330], frames[1e+06,step 344], frames[1e+06,step 357], frames[1e+06,step 371], frames[1e+06,step 384], frames[1e+06,step 398], frames[1e+06,step 411], frames[1e+06,step 425], frames[1e+06,step 438], frames[1e+06,step 452], frames[1e+06,step 465], frames[1e+06,step 479], frames[1e+06,step 60], frames[1e+06,step 74], frames[1e+06,step 87] |

Uses the historical camera and the 32 Isaac physics sample indices per gain.

## #209 · Visual and metric acceptance

Scene inventory, pose, dimensions, projection and frame statistics.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `baf293768111244d91d56f4fe505f01786dd9de5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:12:08.013511+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:43.956177+00:00.

[Gazebo result](../test/results/209.json)
[Isaac recording](../test/isaac_ref/209-visual-metric.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/209.json)
[MuJoCo frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/artifacts/209-frame.png)
[Gazebo frame](../test/results/artifacts/209-frame.png)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| inventory | True · required | True ✓ | True ✓ | True ✓ |
| pose_base | [0, 0.002] · inclusive interval | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| dims_base | [0, 0.01] · inclusive interval | 1.192093e-08 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ | 0 (Δ to band +0) ✓ |
| ndc_base | True · required | True ✓ | True ✓ | True ✓ |
| mean_lum | [12, 245] · inclusive interval | 147.2198 (Δ to band +0) ✓ | 161.9856 (Δ to band +0) ✓ | 88.74539 (Δ to band +0) ✓ |
| nonblack_frac | [0.5, 1] · inclusive interval | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ | 0.5986198 (Δ to band +0) ✓ |
| channel_std | 10 · inclusive interval | 32.83087 (Δ +22.83) ✓ | 26.73142 (Δ +16.73) ✓ | 84.10057 (Δ +74.1) ✓ |
| lum_span | [40, 255] · inclusive interval | 177.6798 (Δ to band +0) ✓ | 137 (Δ to band +0) ✓ | 221.8068 (Δ to band +0) ✓ |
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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| inventory.cubes | 148 | 148 (+0.0%) | 148 (+0.0%) |
| inventory.lights | 2 | 2 (+0.0%) | 2 (+0.0%) |
| inventory.cameras | 1 | 1 (+0.0%) | 1 (+0.0%) |
| inventory.materials | 5 | 5 (+0.0%) | 5 (+0.0%) |
| parts[base].pose_err_m | 0 | 0 (0.0%) | 0 (0.0%) |
| parts[base].dim_err_m | 1.19209e-08 | 0 (-100.0%) | 0 (-100.0%) |
| parts[base].ndc[0] | -0.0283619 | -0.0283797 (-0.1%) | -0.0283255 (+0.1%) |
| parts[base].ndc[1] | -0.0855914 | -0.0856451 (-0.1%) | -0.0854817 (+0.1%) |
| frame.mean_lum | 147.22 | 161.986 (+10.0%) | 88.7454 (-39.7%) |
| frame.nonblack_frac | 1 | 1 (+0.0%) | 0.59862 (-40.1%) |
| frame.channel_std | 32.8309 | 26.7314 (-18.6%) | 84.1006 (+156.2%) |
| frame.lum_span | 177.68 | 137 (-22.9%) | 221.807 (+24.8%) |

Same scene and lens. Pixel statistics vary with lighting and renderer implementation.

## #94 · Model A primitive stability

Rigid chassis tracking, bounded clutter, settling and pallet engagement.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `baf293768111244d91d56f4fe505f01786dd9de5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:12:34.513370+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:48.939990+00:00.

[Gazebo result](../test/results/94.json)
[Isaac recording](../test/isaac_ref/94-modela-stability.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/bea1736495c3f454a5ad199a2149b3cc6e3cb8e0/test/results/94.json)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| track_pos_max_m | 1e-06 · strict upper bound | 2.639164e-07 (Δ -9.974e-05) ✓ | 5.489476e-12 (Δ -1e-06) ✓ | 1.171777e-07 (Δ -8.828e-07) ✓ |
| track_ang_max_deg | 0.0001 · strict upper bound | 3.415095e-06 (Δ -0.009997) ✓ | 3.560581e-09 (Δ -0.0001) ✓ | 4.517917e-07 (Δ -9.955e-05) ✓ |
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

### Isaac-matched measurements

| Quantity | Isaac | Gazebo (Δ vs Isaac) | MuJoCo (Δ vs Isaac) |
|---|---|---|---|
| chassis.track_pos_max_m | 2.63916e-07 | 3.13041e-10 (-99.9%) | 3.25069e-05 (+12217.1%) |
| chassis.track_ang_max_deg | 3.41509e-06 | 8.75944e-08 (-97.4%) | 0.000124861 (+3556.2%) |
| chassis.z_drift_m | 0 | 0 (0.0%) | 6.353e-07 (undefined (zero reference)) |
| chassis.roll_max_deg | 0 | 0 (0.0%) | 1.74353e-05 (undefined (zero reference)) |
| chassis.pitch_max_deg | 0 | 0 (0.0%) | 1.65129e-05 (undefined (zero reference)) |
| bodies[pallet].displacement_m | 4.80545 | 4.69108 (-2.4%) | 4.78116 (-0.5%) |
| bodies[pallet].settle_speed_mps | 2.95859e-05 | 4.18086e-07 (-98.6%) | 8.41785e-11 (-100.0%) |
| bodies[light_a].displacement_m | 0.364974 | 4.18394 (+1046.4%) | 0.247191 (-32.3%) |
| bodies[light_a].settle_speed_mps | 0 | 1.91785e-06 (undefined (zero reference)) | 5.73931e-10 (undefined (zero reference)) |
| bodies[light_b].displacement_m | 0.299176 | 0.957892 (+220.2%) | 0.345684 (+15.5%) |
| bodies[light_b].settle_speed_mps | 0 | 2.76215e-07 (undefined (zero reference)) | 5.74412e-10 (undefined (zero reference)) |
| bodies[medium_a].displacement_m | 1.01863e-06 | 0.0027219 (+267111.2%) | 1.27851e-10 (-100.0%) |
| bodies[medium_a].settle_speed_mps | 0 | 2.25403e-07 (undefined (zero reference)) | 3.95902e-10 (undefined (zero reference)) |
| bodies[heavy_backstop].displacement_m | 0.348278 | 0.480508 (+38.0%) | 0.917771 (+163.5%) |
| bodies[heavy_backstop].settle_speed_mps | 0 | 0.0094995 (undefined (zero reference)) | 1.07553e-10 (undefined (zero reference)) |
| bodies[baffle_wall].displacement_m | 4.85171e-07 | 3.01318e-06 (+521.1%) | 0.247516 (+51016166.9%) |
| bodies[baffle_wall].settle_speed_mps | 0 | 2.22224e-07 (undefined (zero reference)) | 3.92507e-11 (undefined (zero reference)) |
| bodies[drop_a].displacement_m | 0.833741 | 0.847295 (+1.6%) | 3.63589e-11 (-100.0%) |
| bodies[drop_a].settle_speed_mps | 0 | 0.00025973 (undefined (zero reference)) | 4.21395e-10 (undefined (zero reference)) |
| bodies[drop_b].displacement_m | 1.08375 | 1.09728 (+1.2%) | 1.05069e-10 (-100.0%) |
| bodies[drop_b].settle_speed_mps | 0 | 6.67362e-08 (undefined (zero reference)) | 4.23032e-10 (undefined (zero reference)) |
| bodies[drop_c].displacement_m | 0.708741 | 0.722278 (+1.9%) | 9.07976e-11 (-100.0%) |
| bodies[drop_c].settle_speed_mps | 0 | 1.87411e-06 (undefined (zero reference)) | 5.05678e-10 (undefined (zero reference)) |
| pallet_displacement_m | 4.80545 | 4.69108 (-2.4%) | 4.78116 (-0.5%) |
| max_abs_coord_m | 6.9626 | 6.75163 (-3.0%) | 6.9183 (-0.6%) |

Same timing, path and clutter. The primitive forklift and 15 kg pallet are approximations of the unavailable USD.

## Roll-up

| Item | Isaac law | Gazebo law | MuJoCo law | Behavioral agreement with Isaac |
|---|---|---|---|---|
| P0 | N/A | PASS | PASS | N/A (no Isaac velocity-semantics record) |
| A-212 | FAIL | PASS | PASS | partial — Isaac high-gain undershoot and damping dependence. Hypothesis: PhysX-specific drive behavior. DART implicit spring at 1/60 s gives mg/k. |
| A-227 | PASS | PASS | PASS | agrees — common measured behavior |
| A-216 | PASS | PASS | PASS | partial — tracking improves with stiffness in all engines. Isaac uses overdamped per-degree gains and a coarser step. |
| A-219 | FAIL | PASS | PASS | partial — effort-cap stall and position stop agree. Isaac held sag and velocity clamp deviate. |
| A-189 | PASS | PASS | PASS | agrees — common measured behavior |
| B-215 | PASS | PASS | PASS | agrees — common measured behavior |
| B-218 | PASS | PASS | PASS | partial — carry and fall agree in sliding lanes. At μ=1 MuJoCo tips in some runs and Gazebo predominantly slides before falling. Isaac orientation is unavailable. |
| B-220 | PASS | PASS | PASS | Gazebo Bullet Featherstone static pose-only teleport matches Isaac displacement within 5% at 1 ms. The default DART pose-only lane moves the cube ~3 µm (engine/solver dependent). The 60 Hz trials do not agree. |
| C-221 | PASS | PASS | PASS | partial — jointed carriage agrees. Isaac tree and spring controls are unavailable. |
| C-229 | PASS | PASS | PASS | partial — carriage and acceleration scaling agree. Isaac absolute pendulum peaks remain unexplained. |
| D1 | FAIL | PASS | PASS | partial — all push the cube. Isaac low-gain following lag differs and its trace lacks steady contact-only back-off. |
| D2 | FAIL | PASS | PASS | differs — Isaac payload slips at high gain. Its finer step reduces slip at k=1e5, with substantial slip still measured at higher gain. |
| D1-viz | FAIL | PASS | PASS | partial — moving plate and command marker agree visually. Isaac pixel-gap evidence is unavailable. |
| #209 | PASS | PASS | PASS | agrees — common measured behavior |
| #94 | PASS | PASS | PASS | agrees — common measured behavior |

## Planar vehicle control

The comparison uses a 1/60 s clock. The straight lane commands 0.5 m/s along world x. The body-frame turn commands 0.5 m/s forward and 0.5 rad/s yaw. Isaac's subscriber examples accept live commands, and no reference trajectory is committed.

| Quantity | Isaac | Gazebo (DART) | MuJoCo | Law prediction | Verdict |
|---|---|---:|---:|---:|---|
| Straight final position error (m) | no record | 3.34e-10 | 0 | ≤0.01 | Gazebo and MuJoCo pass |
| Turn final position error (m) | no record | 3.34e-10 | 0.0070123 | ≤0.01 | Gazebo and MuJoCo pass |
| Turn final heading error (rad) | no record | 3.42e-10 | 0 | ≤1e-6 | Gazebo and MuJoCo pass |
| Maximum linear velocity error (m/s) | no record | 2.05e-8 | 0 | ≤1e-6 | Gazebo and MuJoCo pass |
| Maximum angular velocity error (rad/s) | no record | 2.05e-8 | 5.55e-17 | ≤1e-6 | Gazebo and MuJoCo pass |

The MuJoCo turn uses the Isaac L2 explicit Euler update and is graded against continuous SE(2) integration.
