# Physics comparison

Isaac recording revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
MuJoCo peer revision `329cdeb064644b740fad1447a906076306073b4f`.
Gazebo and MuJoCo recording versions, source revisions, images and UTC dates appear below.
Gazebo recording host AMD Ryzen 9 5950X, x86-64 Linux.

## P0 · Velocity semantics

Travel = plate travel − v²/(2μg), within 10%. Teleport travel < 5%.

Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `594d5044648d8756d0eaf6df528c18c74cdfaddd`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:03:41.998170+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:42.791529+00:00.

[Gazebo result](../test/results/P0.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/P0.json)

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
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:43.255130+00:00.

[Gazebo result](../test/results/A-212.json)
[Isaac recording](../test/isaac_ref/A-212-sag.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/A-212.json)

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

<details>
<summary>Isaac-matched numeric deviations for A-212</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| points[5000].settled_position_m | 0.2805677 | 0.28038 (-0.07%) | 0.28038 (-0.07%) | 0.28038 (-0.07%) | — |
| points[5000].droop_mm | 19.43232 | 19.62 (+0.97%) | 19.62 (+0.97%) | 19.62 (+0.97%) | — |
| points[5000].drift_mm | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | — |
| points[5000].stiffness_N_per_m | 5000 | 5000 (+0.00%) | 5000 (+0.00%) | 5000 (+0.00%) | — |
| points[10000].settled_position_m | 0.2903698 | 0.29019 (-0.06%) | 0.29019 (-0.06%) | 0.29019 (-0.06%) | — |
| points[10000].droop_mm | 9.630191 | 9.81 (+1.87%) | 9.81 (+1.87%) | 9.81 (+1.87%) | — |
| points[10000].drift_mm | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | — |
| points[10000].stiffness_N_per_m | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | 10000 (+0.00%) | — |
| points[100000].stiffness | 100000 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[100000].damping_critical | 2000 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[100000].stored_stiffness | 100000 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[100000].stored_target | 0.3 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[100000].dof_index | 0 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[100000].settled_position_m | 0.2991436 | 0.299019 (-0.04%) | — | 0.299019 (-0.04%) | Gazebo explicit PD unstable / diverged (raw 0.1454233) |
| points[100000].droop_mm | 0.8564472 | 0.981 (+14.54%) | — | 0.981 (+14.54%) | Gazebo explicit PD unstable / diverged (raw 154.5767) |
| points[100000].drift_mm | 0 | 0 (0.00%) | — | 5.551115e-14 (undefined (Δ +5.551115e-14)) | Gazebo explicit PD unstable / diverged (raw 166.6667) |
| points[100000].stiffness_N_per_m | 100000 | 100000 (+0.00%) | — | 100000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 100000) |
| points[500000].stiffness | 500000 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[500000].damping_critical | 4472.136 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[500000].stored_stiffness | 500000 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[500000].stored_target | 0.3 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[500000].dof_index | 0 | — | — | — | Gazebo explicit PD unstable / diverged |
| points[500000].settled_position_m | 0.2998825 | 0.2998038 (-0.03%) | — | 0.2998038 (-0.03%) | Gazebo explicit PD unstable / diverged (raw 0.3333337) |
| points[500000].droop_mm | 0.1175284 | 0.1962 (+66.94%) | — | 0.1962 (+66.94%) | Gazebo explicit PD unstable / diverged (raw -33.33374) |
| points[500000].drift_mm | 0 | 0 (0.00%) | — | 5.551115e-14 (undefined (Δ +5.551115e-14)) | Gazebo explicit PD unstable / diverged (raw 166.6667) |
| points[500000].stiffness_N_per_m | 500000 | 500000 (+0.00%) | — | 500000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 500000) |
| points[1000000].stiffness | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| points[1000000].damping_critical | 6324.555 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| points[1000000].stored_stiffness | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| points[1000000].stored_target | 0.3 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| points[1000000].dof_index | 0 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| points[1000000].settled_position_m | 0.2999621 | 0.2999019 (-0.02%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.3333342), MuJoCo unstable / diverged (raw 0.0003274943) |
| points[1000000].droop_mm | 0.03786683 | 0.0981 (+159.07%) | — | — | Gazebo explicit PD unstable / diverged (raw -33.33416), MuJoCo unstable / diverged (raw 299.6725) |
| points[1000000].drift_mm | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 166.6667), MuJoCo unstable / diverged (raw 1.130263e+08) |
| points[1000000].stiffness_N_per_m | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| damping_control.fixed_stiffness | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| damping_control.damping_factors[0] | 0.25 | — | — | — | Gazebo explicit PD unstable / diverged |
| damping_control.damping_factors[1] | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| damping_control.damping_factors[2] | 1 | — | — | — | Gazebo explicit PD unstable / diverged |
| damping_control.damping_factors[3] | 2 | — | — | — | Gazebo explicit PD unstable / diverged |
| damping_control.points[damping=0.25×, k=1e+06].stiffness | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| damping_control.points[damping=0.25×, k=1e+06].damping_factor | 0.25 | 0.25 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.25), MuJoCo unstable / diverged (raw 0.25) |
| damping_control.points[damping=0.25×, k=1e+06].damping | 1581.139 | 1581.139 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1581.139), MuJoCo unstable / diverged |
| damping_control.points[damping=0.25×, k=1e+06].settled_position_m | 0.3000104 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged (raw -1.041618) |
| damping_control.points[damping=0.25×, k=1e+06].droop_mm | -0.01041293 | 0.0981 (+1042.10%) | — | — | Gazebo explicit PD unstable / diverged (raw -33.33416), MuJoCo unstable / diverged (raw 1341.618) |
| damping_control.points[damping=0.25×, k=1e+06].drift_mm | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 166.6667), MuJoCo unstable / diverged (raw 4.872395e+08) |
| damping_control.points[damping=0.25×, k=1e+06].stiffness_N_per_m | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| damping_control.points[damping=0.5×, k=1e+06].stiffness | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| damping_control.points[damping=0.5×, k=1e+06].damping_factor | 0.5 | 0.5 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.5), MuJoCo unstable / diverged (raw 0.5) |
| damping_control.points[damping=0.5×, k=1e+06].damping | 3162.278 | 3162.278 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 3162.278), MuJoCo unstable / diverged |
| damping_control.points[damping=0.5×, k=1e+06].settled_position_m | 0.2999882 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged (raw -419.9297) |
| damping_control.points[damping=0.5×, k=1e+06].droop_mm | 0.0118196 | 0.0981 (+729.98%) | — | — | Gazebo explicit PD unstable / diverged (raw -33.33416), MuJoCo unstable / diverged (raw 420229.7) |
| damping_control.points[damping=0.5×, k=1e+06].drift_mm | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 166.6667), MuJoCo unstable / diverged (raw 1.907755e+08) |
| damping_control.points[damping=0.5×, k=1e+06].stiffness_N_per_m | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| damping_control.points[damping=1×, k=1e+06].stiffness | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| damping_control.points[damping=1×, k=1e+06].damping_factor | 1 | 1 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1), MuJoCo unstable / diverged (raw 1) |
| damping_control.points[damping=1×, k=1e+06].damping | 6324.555 | 6324.555 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 6324.555), MuJoCo unstable / diverged |
| damping_control.points[damping=1×, k=1e+06].settled_position_m | 0.2999621 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged (raw 0.0003274943) |
| damping_control.points[damping=1×, k=1e+06].droop_mm | 0.03786683 | 0.0981 (+159.07%) | — | — | Gazebo explicit PD unstable / diverged (raw -33.33416), MuJoCo unstable / diverged (raw 299.6725) |
| damping_control.points[damping=1×, k=1e+06].drift_mm | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 166.6667), MuJoCo unstable / diverged (raw 1.130263e+08) |
| damping_control.points[damping=1×, k=1e+06].stiffness_N_per_m | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| damping_control.points[damping=2×, k=1e+06].stiffness | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged |
| damping_control.points[damping=2×, k=1e+06].damping_factor | 2 | 2 (+0.00%) | — | 2 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 2) |
| damping_control.points[damping=2×, k=1e+06].damping | 12649.11 | 12649.11 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 12649.11) |
| damping_control.points[damping=2×, k=1e+06].settled_position_m | 0.2999388 | — | — | 0.2999019 (-0.01%) | Gazebo explicit PD unstable / diverged |
| damping_control.points[damping=2×, k=1e+06].droop_mm | 0.06120205 | 0.0981 (+60.29%) | — | 0.0981 (+60.29%) | Gazebo explicit PD unstable / diverged (raw -33.33416) |
| damping_control.points[damping=2×, k=1e+06].drift_mm | 0 | 0 (0.00%) | — | 5.551115e-14 (undefined (Δ +5.551115e-14)) | Gazebo explicit PD unstable / diverged (raw 166.6667) |
| damping_control.points[damping=2×, k=1e+06].stiffness_N_per_m | 1000000 | 1000000 (+0.00%) | — | 1000000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 1000000) |
| damping_control.droop_spread_mm | 0.07161498 | 5.551115e-14 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 3.074373e-06), MuJoCo unstable / diverged (raw 420229.6) |
| loglog_slope | -1.155924 | -1 (+13.49%) | — | — | — |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: points[100000], points[500000], points[1000000], damping_control |
| — | — | — | — | — | MuJoCo unstable / diverged: points[1000000], damping_control.points[damping=0.25×, k=1e+06], damping_control.points[damping=0.5×, k=1e+06], damping_control.points[damping=1×, k=1e+06], damping_control.fixed_stiffness, damping_control.droop_spread_mm |

</details>

## A-227 · Serial-joint sag

Sag = supported weight / k within 5%. Held joints move >1 mm and return within 0.05 mm.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cb639475a40f5c131d623431668ee55d028366b4`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:05:55.133496+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:43.337684+00:00.

[Gazebo result](../test/results/A-227.json)
[Isaac recording](../test/isaac_ref/A-227-multijoint.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/A-227.json)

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

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| chain.per_joint[joint_0].supported_mass_kg | 15 | 15 (+0.00%) | — | 15 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 15) |
| chain.per_joint[joint_0].settled_position_m | -0.03035053 | -0.02943 (+3.03%) | — | -0.02943 (+3.03%) | Gazebo explicit PD unstable / diverged (raw -23904.08) |
| chain.per_joint[joint_0].sag_mm | 30.35053 | 29.43 (-3.03%) | — | 29.43 (-3.03%) | Gazebo explicit PD unstable / diverged (raw 2.390408e+07) |
| chain.per_joint[joint_0].drift_mm | 0 | 0 (0.00%) | — | 0 (0.00%) | Gazebo explicit PD unstable / diverged (raw 1.332161e+08) |
| chain.per_joint[joint_1].supported_mass_kg | 10 | 10 (+0.00%) | — | 10 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 10) |
| chain.per_joint[joint_1].settled_position_m | -0.02004693 | -0.01962 (+2.13%) | — | -0.01962 (+2.13%) | Gazebo explicit PD unstable / diverged (raw -23442.03) |
| chain.per_joint[joint_1].sag_mm | 20.04693 | 19.62 (-2.13%) | — | 19.62 (-2.13%) | Gazebo explicit PD unstable / diverged (raw 2.344203e+07) |
| chain.per_joint[joint_1].drift_mm | 0 | 0 (0.00%) | — | 0 (0.00%) | Gazebo explicit PD unstable / diverged (raw 2.46947e+08) |
| chain.per_joint[joint_2].supported_mass_kg | 5 | 5 (+0.00%) | — | 5 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 5) |
| chain.per_joint[joint_2].settled_position_m | -0.009809218 | -0.00981 (-0.01%) | — | -0.00981 (-0.01%) | Gazebo explicit PD unstable / diverged (raw 48342.34) |
| chain.per_joint[joint_2].sag_mm | 9.809218 | 9.81 (+0.01%) | — | 9.81 (+0.01%) | Gazebo explicit PD unstable / diverged (raw -4.834234e+07) |
| chain.per_joint[joint_2].drift_mm | 0 | 0 (0.00%) | — | 0 (0.00%) | Gazebo explicit PD unstable / diverged (raw 1.626657e+08) |
| chain.cumulative_tip_error_mm | 60.20668 | 58.86 (-2.24%) | — | 58.86 (-2.24%) | Gazebo explicit PD unstable / diverged (raw -996223.9) |
| chain.sum_of_predicted_mm | 58.86 | 58.86 (+0.00%) | — | 58.86 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 58.86) |
| chain.accumulation_ratio | 1.022879 | 1 (-2.24%) | — | 1 (-2.24%) | Gazebo explicit PD unstable / diverged (raw -16925.31) |
| coupling.moved_from_m | -0.03035053 | — | — | — | Gazebo explicit PD unstable / diverged |
| coupling.moved_target_m | 0.5 | 0.5 (+0.00%) | — | 0.5 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 0.5) |
| coupling.moved_settled_m | 0.4696288 | 0.47057 (+0.20%) | — | 0.47057 (+0.20%) | Gazebo explicit PD unstable / diverged (raw 56431.65) |
| coupling.moved_reached_mm_short | 30.37122 | 29.43 (-3.10%) | — | 29.43 (-3.10%) | Gazebo explicit PD unstable / diverged (raw -5.643115e+07) |
| coupling.held_joints[joint_1].held_target_m | 0 | — | — | — | Gazebo explicit PD unstable / diverged |
| coupling.held_joints[joint_1].resting_position_m | -0.02004693 | -0.01962 (+2.13%) | — | -0.01962 (+2.13%) | Gazebo explicit PD unstable / diverged (raw -23442.03) |
| coupling.held_joints[joint_1].peak_transient_deviation_mm | 45.23207 | 36.01029 (-20.39%) | — | 43.92115 (-2.90%) | Gazebo explicit PD unstable / diverged (raw 1.582732e+08) |
| coupling.held_joints[joint_1].peak_at_step | 3 | — | — | — | Gazebo explicit PD unstable / diverged |
| coupling.held_joints[joint_1].residual_deviation_mm | 0.002250075 | 6.938894e-15 (-100.00%) | — | 3.469447e-15 (-100.00%) | Gazebo explicit PD unstable / diverged (raw 7.716625e+07) |
| coupling.held_joints[joint_1].peak_at_time_s | 0.05 | 0.06666667 (+33.33%) | — | 0.06666667 (+33.33%) | Gazebo explicit PD unstable / diverged (raw 7.383333) |
| coupling.held_joints[joint_2].held_target_m | 0 | — | — | — | Gazebo explicit PD unstable / diverged |
| coupling.held_joints[joint_2].resting_position_m | -0.009809218 | -0.00981 (-0.01%) | — | -0.00981 (-0.01%) | Gazebo explicit PD unstable / diverged (raw 48342.34) |
| coupling.held_joints[joint_2].peak_transient_deviation_mm | 29.09824 | 22.38583 (-23.07%) | — | 28.29461 (-2.76%) | Gazebo explicit PD unstable / diverged (raw 1.569928e+08) |
| coupling.held_joints[joint_2].peak_at_step | 3 | — | — | — | Gazebo explicit PD unstable / diverged |
| coupling.held_joints[joint_2].residual_deviation_mm | 0.001909211 | 1.734723e-15 (-100.00%) | — | 3.469447e-15 (-100.00%) | Gazebo explicit PD unstable / diverged (raw 3.934708e+07) |
| coupling.held_joints[joint_2].peak_at_time_s | 0.05 | 0.06666667 (+33.33%) | — | 0.06666667 (+33.33%) | Gazebo explicit PD unstable / diverged (raw 5.35) |
| coupling.max_peak_transient_deviation_mm | 45.23207 | — | — | — | Gazebo explicit PD unstable / diverged |
| coupling.max_residual_deviation_mm | 0.002250075 | — | — | — | Gazebo explicit PD unstable / diverged |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: chain.per_joint[joint_0], chain.per_joint[joint_1], chain.per_joint[joint_2], chain.cumulative_tip_error_mm, chain.sum_of_predicted_mm, chain.accumulation_ratio, coupling |

</details>

## A-216 · Trajectory tracking

Sine RMS matches the linear ODE within 10%, with decade slope −0.5 ±0.1.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:15.881085+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:45.554710+00:00.

[Gazebo result](../test/results/A-216.json)
[Isaac recording](../test/isaac_ref/A-216-tracking.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/A-216.json)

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

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| stiffness_sweep[28647.89].K_Nm_per_rad | 28647.89 | 28647.89 (+0.00%) | — | 28647.89 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 28647.89) |
| stiffness_sweep[28647.89].stiffness_stored | 500 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].zeta | 7.569398 | 7.569398 (+0.00%) | — | 7.569398 (-0.00%) | Gazebo explicit PD unstable / diverged (raw 7.569398) |
| stiffness_sweep[28647.89].step.step_rad | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].step.settled_rad | 0.4999995 | 0.5 (+0.00%) | — | 0.5 (+0.00%) | Gazebo explicit PD unstable / diverged (raw -850883.6) |
| stiffness_sweep[28647.89].step.steady_state_error_rad | 5.364418e-07 | 0 (-100.00%) | — | 0 (-100.00%) | Gazebo explicit PD unstable / diverged (raw 850884.1) |
| stiffness_sweep[28647.89].step.steady_state_error_mrad | 0.0005364418 | 0 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 8.508841e+08) |
| stiffness_sweep[28647.89].step.residual_drift_mrad | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2.777778e+09) |
| stiffness_sweep[28647.89].step.overshoot_rad | -5.364418e-07 | 0 (+100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 538004.9) |
| stiffness_sweep[28647.89].step.overshoot_frac | -1.072884e-06 | 0 (+100.00%) | — | 0 (+100.00%) | Gazebo explicit PD unstable / diverged (raw 1076010) |
| stiffness_sweep[28647.89].step.settle_step | 6 | 8 (+33.33%) | — | 4 (-33.33%) | Gazebo explicit PD unstable / diverged (raw 180) |
| stiffness_sweep[28647.89].sine.amp_rad | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].sine.freq_hz | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].sine.sine_steps | 240 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].sine.max_tracking_error_rad | 0.03284069 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].sine.max_tracking_error_mrad | 32.84069 | 44.14767 (+34.43%) | — | 18.21759 (-44.53%) | Gazebo explicit PD unstable / diverged (raw 2.239773e+09) |
| stiffness_sweep[28647.89].sine.rms_tracking_error_rad | 0.02292845 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].sine.rms_tracking_error_mrad | 22.92845 | 30.73623 (+34.05%) | — | 12.76618 (-44.32%) | Gazebo explicit PD unstable / diverged (raw 1.628808e+09) |
| stiffness_sweep[28647.89].sine.amplitude_ratio | 0.9960541 | 0.9938194 (-0.22%) | — | 0.9982903 (+0.22%) | Gazebo explicit PD unstable / diverged (raw 2.648158e-10) |
| stiffness_sweep[28647.89].sine.phase_lag_rad | 0.05235988 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[28647.89].sine.phase_lag_deg | 3 | 5.064084 (+68.80%) | — | 2.087469 (-30.42%) | Gazebo explicit PD unstable / diverged (raw -90.45167) |
| stiffness_sweep[286478.9].K_Nm_per_rad | 286478.9 | 286478.9 (+0.00%) | — | 286478.9 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 286478.9) |
| stiffness_sweep[286478.9].stiffness_stored | 5000 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].zeta | 7.569398 | 7.569398 (-0.00%) | — | 7.569398 (-0.00%) | Gazebo explicit PD unstable / diverged (raw 7.569398) |
| stiffness_sweep[286478.9].step.step_rad | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].step.settled_rad | 0.4999998 | 0.5 (+0.00%) | — | 0.5 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 1467722) |
| stiffness_sweep[286478.9].step.steady_state_error_rad | 2.086163e-07 | 0 (-100.00%) | — | -3.98015e-13 (-100.00%) | Gazebo explicit PD unstable / diverged (raw -1467722) |
| stiffness_sweep[286478.9].step.steady_state_error_mrad | 0.0002086163 | 0 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw -1.467722e+09) |
| stiffness_sweep[286478.9].step.residual_drift_mrad | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2.777778e+09) |
| stiffness_sweep[286478.9].step.overshoot_rad | -2.086163e-07 | 0 (+100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2770899) |
| stiffness_sweep[286478.9].step.overshoot_frac | -4.172325e-07 | 0 (+100.00%) | — | 0.8590369 (+205889343.07%) | Gazebo explicit PD unstable / diverged (raw 5541798) |
| stiffness_sweep[286478.9].step.settle_step | 2 | 3 (+50.00%) | — | 24 (+1100.00%) | Gazebo explicit PD unstable / diverged (raw 180) |
| stiffness_sweep[286478.9].sine.amp_rad | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].sine.freq_hz | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].sine.sine_steps | 240 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].sine.max_tracking_error_rad | 0.005079154 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].sine.max_tracking_error_mrad | 5.079154 | 14.03225 (+176.27%) | — | 25.69761 (+405.94%) | Gazebo explicit PD unstable / diverged (raw 2.764019e+09) |
| stiffness_sweep[286478.9].sine.rms_tracking_error_rad | 0.003571548 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].sine.rms_tracking_error_mrad | 3.571548 | 9.842407 (+175.58%) | — | 8.753856 (+145.10%) | Gazebo explicit PD unstable / diverged (raw 1.95448e+09) |
| stiffness_sweep[286478.9].sine.amplitude_ratio | 0.9996306 | 0.9988752 (-0.08%) | — | 1.00005 (+0.04%) | Gazebo explicit PD unstable / diverged (raw 3.701344e-10) |
| stiffness_sweep[286478.9].sine.phase_lag_rad | 0 | — | — | — | Gazebo explicit PD unstable / diverged |
| stiffness_sweep[286478.9].sine.phase_lag_deg | 0 | 1.607645 (undefined (Δ +1.607645)) | — | -1.390001 (undefined (Δ -1.390001)) | Gazebo explicit PD unstable / diverged (raw 66.96313) |
| stiffness_sweep[2864789].K_Nm_per_rad | 2864789 | 2864789 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2864789), MuJoCo unstable / diverged (raw 2864789) |
| stiffness_sweep[2864789].stiffness_stored | 50000 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].zeta | 7.569398 | 7.569398 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 7.569398), MuJoCo unstable / diverged (raw 7.569398) |
| stiffness_sweep[2864789].step.step_rad | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].step.settled_rad | 0.5000001 | 0.5 (-0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1380442), MuJoCo unstable / diverged (raw 193.4151) |
| stiffness_sweep[2864789].step.steady_state_error_rad | -1.192093e-07 | 0 (+100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw -1380442), MuJoCo unstable / diverged (raw -192.9151) |
| stiffness_sweep[2864789].step.steady_state_error_mrad | -0.0001192093 | 0 (+100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw -1.380442e+09), MuJoCo unstable / diverged |
| stiffness_sweep[2864789].step.residual_drift_mrad | 0 | 0 (0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2.777778e+09), MuJoCo unstable / diverged |
| stiffness_sweep[2864789].step.overshoot_rad | 1.788139e-06 | 0 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2727259), MuJoCo unstable / diverged |
| stiffness_sweep[2864789].step.overshoot_frac | 3.576279e-06 | 0 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 5454518), MuJoCo unstable / diverged (raw 2788.858) |
| stiffness_sweep[2864789].step.settle_step | 0 | 2 (undefined (Δ +2)) | — | — | Gazebo explicit PD unstable / diverged (raw 180), MuJoCo unstable / diverged (raw 180) |
| stiffness_sweep[2864789].sine.amp_rad | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].sine.freq_hz | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].sine.sine_steps | 240 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].sine.max_tracking_error_rad | 0.0001065401 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].sine.max_tracking_error_mrad | 0.1065401 | 4.440506 (+4067.92%) | — | — | Gazebo explicit PD unstable / diverged (raw 2.676739e+09), MuJoCo unstable / diverged (raw 1394639) |
| stiffness_sweep[2864789].sine.rms_tracking_error_rad | 7.503053e-05 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].sine.rms_tracking_error_mrad | 0.07503053 | 3.12313 (+4062.48%) | — | — | Gazebo explicit PD unstable / diverged (raw 1.894088e+09), MuJoCo unstable / diverged (raw 429705.9) |
| stiffness_sweep[2864789].sine.amplitude_ratio | 0.9999942 | 0.9997284 (-0.03%) | — | — | Gazebo explicit PD unstable / diverged (raw 3.703065e-10), MuJoCo unstable / diverged (raw 2787.701) |
| stiffness_sweep[2864789].sine.phase_lag_rad | 0 | — | — | — | Gazebo explicit PD unstable / diverged, MuJoCo unstable / diverged |
| stiffness_sweep[2864789].sine.phase_lag_deg | 0 | 0.5087538 (undefined (Δ +0.5087538)) | — | — | Gazebo explicit PD unstable / diverged (raw 67.42855), MuJoCo unstable / diverged (raw 13.01964) |
| repeatability.runs | 3 | 3 (+0.00%) | 3 (+0.00%) | 3 (+0.00%) | — |
| repeatability.rms_spread_mrad | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | — |
| repeatability.ss_spread_mrad | 0 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | — |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: stiffness_sweep[28647.89], stiffness_sweep[286478.9], stiffness_sweep[2864789] |
| — | — | — | — | — | MuJoCo unstable / diverged: stiffness_sweep[2864789] |

</details>

## A-219 · Drive limits

Drive force = min(mg, Fmax) within 1%. Position settles and peaks within 2 mm of the upper limit.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:20.973920+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:46.105401+00:00.

[Gazebo result](../test/results/A-219.json)
[Isaac recording](../test/isaac_ref/A-219-limits.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/A-219.json)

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

<details>
<summary>Isaac-matched numeric deviations for A-219</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.
The held spring values compare equilibrium droop. The passive drive does not test effort caps.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| effort_clamp.points[1000000].max_force_N | 1000000 | 1000000 (+0.00%) | — | 1000000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 1000000) |
| effort_clamp.points[1000000].max_force_vs_load | 10193.68 | 10193.68 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 10193.68) |
| effort_clamp.points[1000000].stored_max_force | 1000000 | — | — | — | Gazebo explicit PD unstable / diverged |
| effort_clamp.points[1000000].load_force_N | 98.1 | — | — | — | Gazebo explicit PD unstable / diverged |
| effort_clamp.points[1000000].target_m | 0.5 | — | — | — | Gazebo explicit PD unstable / diverged |
| effort_clamp.points[1000000].settled_position_m | 0.4991435 | 0.499019 (-0.02%) | — | 0.499019 (-0.02%) | Gazebo explicit PD unstable / diverged (raw 14.07819) |
| effort_clamp.points[1000000].droop_mm | 0.8564889 | 0.981 (+14.54%) | — | 0.981 (+14.54%) | Gazebo explicit PD unstable / diverged (raw -13578.19) |
| effort_clamp.points[1000000].measured_effort_N | 98.09999 | — | — | — | Gazebo explicit PD unstable / diverged |
| effort_clamp.points[117.72].max_force_N | 117.72 | 117.72 (+0.00%) | 117.72 (+0.00%) | 117.72 (+0.00%) | — |
| effort_clamp.points[117.72].max_force_vs_load | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) | — | — |
| effort_clamp.points[117.72].settled_position_m | 0.4991435 | 0.499019 (-0.02%) | 0.4979817 (-0.23%) | 0.499019 (-0.02%) | — |
| effort_clamp.points[117.72].droop_mm | 0.8564889 | 0.981 (+14.54%) | 2.018257 (+135.64%) | 0.981 (+14.54%) | — |
| effort_clamp.points[49.05].max_force_N | 49.05 | — | 49.05 (-0.00%) | 49.05 (+0.00%) | — |
| effort_clamp.points[49.05].max_force_vs_load | 0.5 | — | 0.5 (-0.00%) | — | — |
| effort_clamp.points[49.05].settled_position_m | -1.999998 | — | -2 (-0.00%) | -2.000458 (-0.02%) | — |
| effort_clamp.points[49.05].droop_mm | 2499.998 | — | 2500 (+0.00%) | 2500.458 (+0.02%) | — |
| velocity_clamp.high_limit_peak_velocity_mps | 69.06216 | 37.5 (-45.70%) | 129.1281 (+86.97%) | — | — |
| velocity_clamp.low_limit_peak_velocity_mps | 0.3267208 | 0.3 (-8.18%) | 0.3000002 (-8.18%) | — | — |
| velocity_clamp.low_limit_setting_mps | 0.3 | 0.3 (+0.00%) | 0.3 (+0.00%) | — | — |
| position_limit.upper_limit_m | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — | — |
| position_limit.commanded_target_m | 2 | 2 (+0.00%) | 2 (+0.00%) | — | — |
| position_limit.settled_position_m | 0.5013219 | 0.5 (-0.26%) | 0.5 (-0.26%) | 1.035364 (+106.53%) | — |
| position_limit.peak_position_m | 0.5013286 | 0.5 (-0.27%) | 0.5 (-0.27%) | 2.187096 (+336.26%) | — |
| position_limit.overshoot_past_limit_mm | 1.328588 | 6.558667e-07 (-100.00%) | 5.05283e-06 (-100.00%) | 1687.096 (+126884.16%) | — |
| position_limit.settled_error_from_limit_mm | 1.321912 | 5.855543e-07 (-100.00%) | 4.163941e-06 (-100.00%) | 535.3639 (+40399.22%) | — |
| solver_iterations.droop_spread_mm | 0.09807944 | — | — | 0 (-100.00%) | — |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: effort_clamp.points[1000000] |

</details>

## A-189 · Gain units

SI read-back equals config within 10⁻⁶ relative. Load / deflection equals stiffness within 1%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:25.389479+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:43.448058+00:00.

[Gazebo result](../test/results/A-189.json)
[Isaac recording](../test/isaac_ref/A-189-gain.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/A-189.json)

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

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| cases[import_path, hinge, 800].config_K | 800 | 800 (+0.00%) | 800 (+0.00%) | — |
| cases[import_path, hinge, 800].config_D | 40 | 40 (+0.00%) | — | — |
| cases[import_path, hinge, 800].stored_K | 800 | 800 (-0.00%) | 800 (-0.00%) | — |
| cases[import_path, hinge, 800].stored_D | 40 | 40 (+0.00%) | 40 (+0.00%) | — |
| cases[runtime_apply_path, hinge, 800].config_K | 800 | 800 (+0.00%) | 800 (+0.00%) | — |
| cases[runtime_apply_path, hinge, 800].config_D | 40 | 40 (+0.00%) | — | — |
| cases[runtime_apply_path, hinge, 800].stored_K | 800 | 800 (-0.00%) | 800 (-0.00%) | — |
| cases[runtime_apply_path, hinge, 800].stored_D | 40 | 40 (+0.00%) | 40 (+0.00%) | — |
| cases[import_path, hinge, 180].config_K | 180 | 180 (+0.00%) | 180 (+0.00%) | — |
| cases[import_path, hinge, 180].config_D | 90 | 90 (+0.00%) | — | — |
| cases[import_path, hinge, 180].stored_K | 180 | 180 (-0.00%) | 180 (-0.00%) | — |
| cases[import_path, hinge, 180].stored_D | 90 | 90 (-0.00%) | 90 (-0.00%) | — |
| cases[runtime_apply_path, hinge, 180].config_K | 180 | 180 (+0.00%) | 180 (+0.00%) | — |
| cases[runtime_apply_path, hinge, 180].config_D | 90 | 90 (+0.00%) | — | — |
| cases[runtime_apply_path, hinge, 180].stored_K | 180 | 180 (-0.00%) | 180 (-0.00%) | — |
| cases[runtime_apply_path, hinge, 180].stored_D | 90 | 90 (-0.00%) | 90 (-0.00%) | — |
| cases[runtime_apply_path, prismatic, 800].config_K | 800 | 800 (+0.00%) | 800 (+0.00%) | — |
| cases[runtime_apply_path, prismatic, 800].stored_K | 800 | 800 (+0.00%) | 800 (+0.00%) | — |

</details>

## B-215 · L2 pose tracking

Position <10⁻⁶ m, angle <10⁻⁴°, with contact on all shapes.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:35.831428+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:47.973507+00:00.

[Gazebo result](../test/results/B-215.json)
[Isaac recording](../test/isaac_ref/B-215-hold.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/B-215.json)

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

<details>
<summary>Isaac-matched numeric deviations for B-215</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| lanes[teleport].shapes[leaf].max_position_error_m | 6.101031e-08 | 1.570092e-16 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[leaf].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[leaf].contact_frames | 16 | 11 (-31.25%) | 17 (+6.25%) | — |
| lanes[teleport].shapes[leaf].pusher_final_z_m | 0.05999991 | 0.04651585 (-22.47%) | 0.05972417 (-0.46%) | — |
| lanes[teleport].shapes[internal].max_position_error_m | 1.276894e-07 | 9.155134e-16 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[internal].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[internal].contact_frames | 18 | 16 (-11.11%) | 19 (+5.56%) | — |
| lanes[teleport].shapes[internal].pusher_final_z_m | 0.05999985 | 0.02570069 (-57.17%) | 0.05972417 (-0.46%) | — |
| lanes[teleport].shapes[base].max_position_error_m | 2.403942e-07 | 1.986027e-15 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[base].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[base].contact_frames | 40 | 33 (-17.50%) | 40 (+0.00%) | — |
| lanes[teleport].shapes[base].pusher_final_z_m | 0.0600001 | -0.004584351 (-107.64%) | 0.05972417 (-0.46%) | — |
| lanes[teleport].shapes[odd].max_position_error_m | 4.610062e-07 | 3.636722e-15 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[odd].max_angle_error_deg | 4.517745e-06 | 4.587061e-14 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].shapes[odd].contact_frames | 25 | 17 (-32.00%) | 27 (+8.00%) | — |
| lanes[teleport].shapes[odd].pusher_final_z_m | 0.05999991 | 0.05972754 (-0.45%) | 0.05972417 (-0.46%) | — |

</details>

## B-218 · L2 carry speed

Critical speed = √(2μgL), L = 1.1 m. Carried lag = v²/(2μg), both within 10%.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `52dbe5c32697b58313f6fe753094adf3e97b12b2`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:04:51.436610+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:53.589215+00:00.

[Gazebo result](../test/results/B-218.json)
[Isaac recording](../test/isaac_ref/B-218-carry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/B-218.json)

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
| regime_mu_1.0_v_4.5 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | tip ✓ | tip ✓ |
| regime_mu_1.0_v_6 | slide or tip · pitch threshold 10° | N/A (pinned Isaac trace has no orientation) | slide ✓ | tip ✓ |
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
| regime_mu_1.0_v_4.413361 | slide or tip · pitch threshold 10° | — | tip ✓ | tip ✓ |
| regime_mu_1.0_v_4.529502 | slide or tip · pitch threshold 10° | — | tip ✓ | tip ✓ |
| regime_mu_1.0_v_4.6456431 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.7617842 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.8779253 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_4.9940664 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
| regime_mu_1.0_v_5.1102074 | slide or tip · pitch threshold 10° | — | slide ✓ | tip ✓ |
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

| Event | Sim time (s) | Plate travel (m) | Payload travel (m) | Payload z (m) | Payload vx (m/s) | Pitch (°) | Plate contact |
|---|---:|---:|---:|---:|---:|---:|---|
| Nominal footprint reaches trailing edge | 2.501 | 0.9006 | +0.000000 | 0.80000 | 4.142467e-19 | 7.321085e-18 | True |
| First vx below −0.01 m/s | 2.690 | 1.0140 | -0.000085 | 0.79998 | -0.01000167 | -0.04865339 | True |
| Payload drops below support height | 2.800 | 1.0800 | -0.011759 | 0.78973 | -0.225139 | -6.994899 | False |
| Payload approaches the ground | 3.178 | 1.3068 | -0.146230 | 0.10431 | -1.30419 | -87.91081 | False |
| Last constant-speed sample | 6.000 | 3.0000 | -0.248846 | 0.10000 | 1.106973e-06 | -90.00006 | False |

Backward motion develops as the payload tips over the moving edge, then continues through the fall and landing. The formal check uses maximum horizontal excursion during top support divided by plate travel. The complete-sweep excursion is informational.

At μ = 1 the payload reaches the tipping threshold. The pinned Isaac recording has no orientation or teleport control.

<details>
<summary>Isaac-matched numeric deviations for B-218</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| half_length_m | 1.1 | 1.1 (+0.00%) | — | — |
| pairs[μ=0.2, v=0.18, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=0.18, velocity].commanded_velocity_mps | 0.18 | 0.18 (+0.00%) | 0.18 (+0.00%) | — |
| pairs[μ=0.2, v=0.18, velocity].lag_m | 0.006857007 | 0.006834067 (-0.33%) | 0.008667083 (+26.40%) | — |
| pairs[μ=0.2, v=0.18, velocity].plate_travel_m | 0.9 | 0.9 (+0.00%) | 0.9 (+0.00%) | — |
| pairs[μ=0.2, v=0.18, velocity].payload_travel_m | 0.893143 | 0.8931659 (+0.00%) | 0.8913329 (-0.20%) | — |
| pairs[μ=0.2, v=0.18, velocity].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7999712 (-0.00%) | — |
| pairs[μ=0.2, v=0.6, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=0.6, velocity].commanded_velocity_mps | 0.6 | 0.6 (+0.00%) | 0.6 (+0.00%) | — |
| pairs[μ=0.2, v=0.6, velocity].lag_m | 0.08731968 | 0.08724597 (-0.08%) | 0.08882512 (+1.72%) | — |
| pairs[μ=0.2, v=0.6, velocity].plate_travel_m | 3 | 3 (-0.00%) | 3 (-0.00%) | — |
| pairs[μ=0.2, v=0.6, velocity].payload_travel_m | 2.91268 | 2.912754 (+0.00%) | 2.911175 (-0.05%) | — |
| pairs[μ=0.2, v=0.6, velocity].payload_final_z_m | 0.8 | 0.7999115 (-0.01%) | 0.7999058 (-0.01%) | — |
| pairs[μ=0.2, v=1.2, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=1.2, velocity].commanded_velocity_mps | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) | — |
| pairs[μ=0.2, v=1.2, velocity].lag_m | 0.3609512 | 0.3606824 (-0.07%) | 0.3624868 (+0.43%) | — |
| pairs[μ=0.2, v=1.2, velocity].plate_travel_m | 6 | 6 (-0.00%) | 6 (-0.00%) | — |
| pairs[μ=0.2, v=1.2, velocity].payload_travel_m | 5.639049 | 5.639318 (+0.00%) | 5.637513 (-0.03%) | — |
| pairs[μ=0.2, v=1.2, velocity].payload_final_z_m | 0.8 | 0.7999112 (-0.01%) | 0.7997089 (-0.04%) | — |
| pairs[μ=0.2, v=1.8, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=1.8, velocity].commanded_velocity_mps | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) | — |
| pairs[μ=0.2, v=1.8, velocity].lag_m | 0.8239892 | 0.823354 (-0.08%) | 0.8276079 (+0.44%) | — |
| pairs[μ=0.2, v=1.8, velocity].plate_travel_m | 9 | 9 (-0.00%) | 9 (-0.00%) | — |
| pairs[μ=0.2, v=1.8, velocity].payload_travel_m | 8.176011 | 8.176646 (+0.01%) | 8.172392 (-0.04%) | — |
| pairs[μ=0.2, v=1.8, velocity].payload_final_z_m | 0.8000001 | 0.7999098 (-0.01%) | 0.7993668 (-0.08%) | — |
| pairs[μ=0.2, v=2.4, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=2.4, velocity].commanded_velocity_mps | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) | — |
| pairs[μ=0.2, v=2.4, velocity].lag_m | 11.25737 | 11.20397 (-0.47%) | 11.05813 (-1.77%) | — |
| pairs[μ=0.2, v=2.4, velocity].plate_travel_m | 12 | 12 (-0.00%) | 12 (-0.00%) | — |
| pairs[μ=0.2, v=2.4, velocity].payload_travel_m | 0.7426318 | 0.7960326 (+7.19%) | 0.9418666 (+26.83%) | — |
| pairs[μ=0.2, v=2.4, velocity].payload_final_z_m | 0.1 | 0.07885359 (-21.15%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.2, v=3, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=3, velocity].commanded_velocity_mps | 3 | 3 (+0.00%) | 3 (+0.00%) | — |
| pairs[μ=0.2, v=3, velocity].lag_m | 14.40826 | 14.33056 (-0.54%) | 14.58729 (+1.24%) | — |
| pairs[μ=0.2, v=3, velocity].plate_travel_m | 15 | 15 (-0.00%) | 15 (+0.00%) | — |
| pairs[μ=0.2, v=3, velocity].payload_travel_m | 0.591745 | 0.6694358 (+13.13%) | 0.4127127 (-30.25%) | — |
| pairs[μ=0.2, v=3, velocity].payload_final_z_m | 0.1 | 0.07566167 (-24.34%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.2, v=3.6, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=3.6, velocity].commanded_velocity_mps | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) | — |
| pairs[μ=0.2, v=3.6, velocity].lag_m | 17.51933 | 17.41259 (-0.61%) | 17.73837 (+1.25%) | — |
| pairs[μ=0.2, v=3.6, velocity].plate_travel_m | 18 | 18 (-0.00%) | 18 (+0.00%) | — |
| pairs[μ=0.2, v=3.6, velocity].payload_travel_m | 0.4806653 | 0.5874074 (+22.21%) | 0.2616312 (-45.57%) | — |
| pairs[μ=0.2, v=3.6, velocity].payload_final_z_m | 0.09999998 | 0.07923484 (-20.77%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.2, v=4.5, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=4.5, velocity].commanded_velocity_mps | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) | — |
| pairs[μ=0.2, v=4.5, velocity].lag_m | 22.07619 | 21.98648 (-0.41%) | 22.10001 (+0.11%) | — |
| pairs[μ=0.2, v=4.5, velocity].plate_travel_m | 22.5 | 22.5 (-0.00%) | 22.5 (+0.00%) | — |
| pairs[μ=0.2, v=4.5, velocity].payload_travel_m | 0.4238143 | 0.5135248 (+21.17%) | 0.3999902 (-5.62%) | — |
| pairs[μ=0.2, v=4.5, velocity].payload_final_z_m | 0.09999998 | 0.06536761 (-34.63%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.2, v=6, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=6, velocity].commanded_velocity_mps | 6 | 6 (+0.00%) | 6 (+0.00%) | — |
| pairs[μ=0.2, v=6, velocity].lag_m | 29.67109 | 29.62978 (-0.14%) | 29.8565 (+0.62%) | — |
| pairs[μ=0.2, v=6, velocity].plate_travel_m | 30 | 30 (-0.00%) | 30 (+0.00%) | — |
| pairs[μ=0.2, v=6, velocity].payload_travel_m | 0.3289071 | 0.3702239 (+12.56%) | 0.1435009 (-56.37%) | — |
| pairs[μ=0.2, v=6, velocity].payload_final_z_m | 0.1000001 | 0.06995283 (-30.05%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.2, v=12, velocity].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| pairs[μ=0.2, v=12, velocity].commanded_velocity_mps | 12 | 12 (+0.00%) | 12 (+0.00%) | — |
| pairs[μ=0.2, v=12, velocity].lag_m | 59.92197 | 59.91426 (-0.01%) | 59.63834 (-0.47%) | — |
| pairs[μ=0.2, v=12, velocity].plate_travel_m | 60 | 60 (-0.00%) | 60 (+0.00%) | — |
| pairs[μ=0.2, v=12, velocity].payload_travel_m | 0.07802925 | 0.08573613 (+9.88%) | 0.3616633 (+363.50%) | — |
| pairs[μ=0.2, v=12, velocity].payload_final_z_m | 0.09999998 | 0.05661971 (-43.38%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.5, v=0.18, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=0.18, velocity].commanded_velocity_mps | 0.18 | 0.18 (+0.00%) | 0.18 (+0.00%) | — |
| pairs[μ=0.5, v=0.18, velocity].lag_m | 0.002017817 | 0.00191364 (-5.16%) | 0.00250282 (+24.04%) | — |
| pairs[μ=0.5, v=0.18, velocity].plate_travel_m | 0.9 | 0.9 (+0.00%) | 0.9 (+0.00%) | — |
| pairs[μ=0.5, v=0.18, velocity].payload_travel_m | 0.8979822 | 0.8980864 (+0.01%) | 0.8974972 (-0.05%) | — |
| pairs[μ=0.5, v=0.18, velocity].payload_final_z_m | 0.8 | 0.7999115 (-0.01%) | 0.7999527 (-0.01%) | — |
| pairs[μ=0.5, v=0.6, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=0.6, velocity].commanded_velocity_mps | 0.6 | 0.6 (+0.00%) | 0.6 (+0.00%) | — |
| pairs[μ=0.5, v=0.6, velocity].lag_m | 0.03203394 | 0.03191357 (-0.38%) | 0.03206341 (+0.09%) | — |
| pairs[μ=0.5, v=0.6, velocity].plate_travel_m | 3 | 3 (-0.00%) | 3 (-0.00%) | — |
| pairs[μ=0.5, v=0.6, velocity].payload_travel_m | 2.967966 | 2.968086 (+0.00%) | 2.967937 (-0.00%) | — |
| pairs[μ=0.5, v=0.6, velocity].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7999527 (-0.01%) | — |
| pairs[μ=0.5, v=1.2, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=1.2, velocity].commanded_velocity_mps | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) | — |
| pairs[μ=0.5, v=1.2, velocity].lag_m | 0.1376059 | 0.1374556 (-0.11%) | 0.1390853 (+1.08%) | — |
| pairs[μ=0.5, v=1.2, velocity].plate_travel_m | 6 | 6 (-0.00%) | 6 (-0.00%) | — |
| pairs[μ=0.5, v=1.2, velocity].payload_travel_m | 5.862394 | 5.862544 (+0.00%) | 5.860915 (-0.03%) | — |
| pairs[μ=0.5, v=1.2, velocity].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7999527 (-0.01%) | — |
| pairs[μ=0.5, v=1.8, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=1.8, velocity].commanded_velocity_mps | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) | — |
| pairs[μ=0.5, v=1.8, velocity].lag_m | 0.3176215 | 0.3173 (-0.10%) | 0.3177988 (+0.06%) | — |
| pairs[μ=0.5, v=1.8, velocity].plate_travel_m | 9 | 9 (-0.00%) | 9 (-0.00%) | — |
| pairs[μ=0.5, v=1.8, velocity].payload_travel_m | 8.682379 | 8.6827 (+0.00%) | 8.682201 (-0.00%) | — |
| pairs[μ=0.5, v=1.8, velocity].payload_final_z_m | 0.8 | 0.7999113 (-0.01%) | 0.7999527 (-0.01%) | — |
| pairs[μ=0.5, v=2.4, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=2.4, velocity].commanded_velocity_mps | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) | — |
| pairs[μ=0.5, v=2.4, velocity].lag_m | 0.5723536 | 0.5719163 (-0.08%) | 0.5733545 (+0.17%) | — |
| pairs[μ=0.5, v=2.4, velocity].plate_travel_m | 12 | 12 (-0.00%) | 12 (-0.00%) | — |
| pairs[μ=0.5, v=2.4, velocity].payload_travel_m | 11.42765 | 11.42808 (+0.00%) | 11.42665 (-0.01%) | — |
| pairs[μ=0.5, v=2.4, velocity].payload_final_z_m | 0.8 | 0.7999107 (-0.01%) | 0.7999527 (-0.01%) | — |
| pairs[μ=0.5, v=3, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=3, velocity].commanded_velocity_mps | 3 | 3 (+0.00%) | 3 (+0.00%) | — |
| pairs[μ=0.5, v=3, velocity].lag_m | 0.9024356 | 0.9017059 (-0.08%) | 0.9031051 (+0.07%) | — |
| pairs[μ=0.5, v=3, velocity].plate_travel_m | 15 | 15 (-0.00%) | 15 (-0.00%) | — |
| pairs[μ=0.5, v=3, velocity].payload_travel_m | 14.09756 | 14.09829 (+0.01%) | 14.09689 (-0.00%) | — |
| pairs[μ=0.5, v=3, velocity].payload_final_z_m | 0.8000002 | 0.7999095 (-0.01%) | 0.7999526 (-0.01%) | — |
| pairs[μ=0.5, v=3.6, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=3.6, velocity].commanded_velocity_mps | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) | — |
| pairs[μ=0.5, v=3.6, velocity].lag_m | 16.72514 | 16.72065 (-0.03%) | 16.67827 (-0.28%) | — |
| pairs[μ=0.5, v=3.6, velocity].plate_travel_m | 18 | 18 (-0.00%) | 18 (+0.00%) | — |
| pairs[μ=0.5, v=3.6, velocity].payload_travel_m | 1.27486 | 1.27935 (+0.35%) | 1.321728 (+3.68%) | — |
| pairs[μ=0.5, v=3.6, velocity].payload_final_z_m | 0.1 | 0.08875441 (-11.25%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.5, v=4.5, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=4.5, velocity].commanded_velocity_mps | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) | — |
| pairs[μ=0.5, v=4.5, velocity].lag_m | 21.59737 | 21.57815 (-0.09%) | 21.8821 (+1.32%) | — |
| pairs[μ=0.5, v=4.5, velocity].plate_travel_m | 22.5 | 22.5 (-0.00%) | 22.5 (+0.00%) | — |
| pairs[μ=0.5, v=4.5, velocity].payload_travel_m | 0.9026263 | 0.9218512 (+2.13%) | 0.6178984 (-31.54%) | — |
| pairs[μ=0.5, v=4.5, velocity].payload_final_z_m | 0.1 | 0.08483708 (-15.16%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.5, v=6, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=6, velocity].commanded_velocity_mps | 6 | 6 (+0.00%) | 6 (+0.00%) | — |
| pairs[μ=0.5, v=6, velocity].lag_m | 29.41901 | 29.3843 (-0.12%) | 29.08001 (-1.15%) | — |
| pairs[μ=0.5, v=6, velocity].plate_travel_m | 30 | 30 (-0.00%) | 30 (+0.00%) | — |
| pairs[μ=0.5, v=6, velocity].payload_travel_m | 0.5809945 | 0.6156956 (+5.97%) | 0.9199881 (+58.35%) | — |
| pairs[μ=0.5, v=6, velocity].payload_final_z_m | 0.1 | 0.08964822 (-10.35%) | 0.09995269 (-0.05%) | — |
| pairs[μ=0.5, v=12, velocity].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| pairs[μ=0.5, v=12, velocity].commanded_velocity_mps | 12 | 12 (+0.00%) | 12 (+0.00%) | — |
| pairs[μ=0.5, v=12, velocity].lag_m | 59.66271 | 59.59237 (-0.12%) | 57.15879 (-4.20%) | — |
| pairs[μ=0.5, v=12, velocity].plate_travel_m | 60 | 60 (-0.00%) | 60 (+0.00%) | — |
| pairs[μ=0.5, v=12, velocity].payload_travel_m | 0.3372927 | 0.4076304 (+20.85%) | 2.841209 (+742.36%) | — |
| pairs[μ=0.5, v=12, velocity].payload_final_z_m | 0.09999999 | 0.08548673 (-14.51%) | 0.09995269 (-0.05%) | — |
| pairs[μ=1, v=0.18, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=0.18, velocity].commanded_velocity_mps | 0.18 | 0.18 (+0.00%) | 0.18 (+0.00%) | — |
| pairs[μ=1, v=0.18, velocity].lag_m | 0.0002836165 | 0.0002750105 (-3.03%) | 0.000420458 (+48.25%) | — |
| pairs[μ=1, v=0.18, velocity].plate_travel_m | 0.9 | 0.9 (+0.00%) | 0.9 (+0.00%) | — |
| pairs[μ=1, v=0.18, velocity].payload_travel_m | 0.8997164 | 0.899725 (+0.00%) | 0.8995795 (-0.02%) | — |
| pairs[μ=1, v=0.18, velocity].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7997241 (-0.03%) | — |
| pairs[μ=1, v=0.6, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=0.6, velocity].commanded_velocity_mps | 0.6 | 0.6 (+0.00%) | 0.6 (+0.00%) | — |
| pairs[μ=1, v=0.6, velocity].lag_m | 0.01279904 | 0.01365911 (+6.72%) | 0.01412291 (+10.34%) | — |
| pairs[μ=1, v=0.6, velocity].plate_travel_m | 3 | 3 (-0.00%) | 3 (-0.00%) | — |
| pairs[μ=1, v=0.6, velocity].payload_travel_m | 2.987201 | 2.986341 (-0.03%) | 2.985877 (-0.04%) | — |
| pairs[μ=1, v=0.6, velocity].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7997243 (-0.03%) | — |
| pairs[μ=1, v=1.2, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=1.2, velocity].commanded_velocity_mps | 1.2 | 1.2 (+0.00%) | 1.2 (+0.00%) | — |
| pairs[μ=1, v=1.2, velocity].lag_m | 0.06220122 | 0.06382715 (+2.61%) | 0.06053998 (-2.67%) | — |
| pairs[μ=1, v=1.2, velocity].plate_travel_m | 6 | 6 (-0.00%) | 6 (-0.00%) | — |
| pairs[μ=1, v=1.2, velocity].payload_travel_m | 5.937799 | 5.936173 (-0.03%) | 5.93946 (+0.03%) | — |
| pairs[μ=1, v=1.2, velocity].payload_final_z_m | 0.8 | 0.7999115 (-0.01%) | 0.7997241 (-0.03%) | — |
| pairs[μ=1, v=1.8, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=1.8, velocity].commanded_velocity_mps | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) | — |
| pairs[μ=1, v=1.8, velocity].lag_m | 0.1469152 | 0.150651 (+2.54%) | 0.1367269 (-6.93%) | — |
| pairs[μ=1, v=1.8, velocity].plate_travel_m | 9 | 9 (-0.00%) | 9 (-0.00%) | — |
| pairs[μ=1, v=1.8, velocity].payload_travel_m | 8.853085 | 8.849349 (-0.04%) | 8.863273 (+0.12%) | — |
| pairs[μ=1, v=1.8, velocity].payload_final_z_m | 0.8000001 | 0.7999115 (-0.01%) | 0.7997231 (-0.03%) | — |
| pairs[μ=1, v=2.4, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=2.4, velocity].commanded_velocity_mps | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) | — |
| pairs[μ=1, v=2.4, velocity].lag_m | 0.2651536 | 0.2749114 (+3.68%) | 0.2636176 (-0.58%) | — |
| pairs[μ=1, v=2.4, velocity].plate_travel_m | 12 | 12 (-0.00%) | 12 (-0.00%) | — |
| pairs[μ=1, v=2.4, velocity].payload_travel_m | 11.73485 | 11.72509 (-0.08%) | 11.73638 (+0.01%) | — |
| pairs[μ=1, v=2.4, velocity].payload_final_z_m | 0.8 | 0.7999113 (-0.01%) | 0.799724 (-0.03%) | — |
| pairs[μ=1, v=3, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=3, velocity].commanded_velocity_mps | 3 | 3 (+0.00%) | 3 (+0.00%) | — |
| pairs[μ=1, v=3, velocity].lag_m | 0.4119184 | 0.4362304 (+5.90%) | 0.4070217 (-1.19%) | — |
| pairs[μ=1, v=3, velocity].plate_travel_m | 15 | 15 (-0.00%) | 15 (-0.00%) | — |
| pairs[μ=1, v=3, velocity].payload_travel_m | 14.58808 | 14.56377 (-0.17%) | 14.59298 (+0.03%) | — |
| pairs[μ=1, v=3, velocity].payload_final_z_m | 0.7999998 | 0.7999111 (-0.01%) | 0.7997241 (-0.03%) | — |
| pairs[μ=1, v=3.6, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=3.6, velocity].commanded_velocity_mps | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) | — |
| pairs[μ=1, v=3.6, velocity].lag_m | 0.5793559 | 0.6346011 (+9.54%) | 0.6136498 (+5.92%) | — |
| pairs[μ=1, v=3.6, velocity].plate_travel_m | 18 | 18 (-0.00%) | 18 (-0.00%) | — |
| pairs[μ=1, v=3.6, velocity].payload_travel_m | 17.42064 | 17.3654 (-0.32%) | 17.38635 (-0.20%) | — |
| pairs[μ=1, v=3.6, velocity].payload_final_z_m | 0.8 | 0.7999105 (-0.01%) | 0.799724 (-0.03%) | — |
| pairs[μ=1, v=4.5, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=4.5, velocity].commanded_velocity_mps | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) | — |
| pairs[μ=1, v=4.5, velocity].lag_m | 19.92897 | 19.54383 (-1.93%) | 20.3315 (+2.02%) | — |
| pairs[μ=1, v=4.5, velocity].plate_travel_m | 22.5 | 22.5 (-0.00%) | 22.5 (+0.00%) | — |
| pairs[μ=1, v=4.5, velocity].payload_travel_m | 2.571031 | 2.956169 (+14.98%) | 2.168496 (-15.66%) | — |
| pairs[μ=1, v=4.5, velocity].payload_final_z_m | 0.09999996 | 0.06541316 (-34.59%) | 0.09972417 (-0.28%) | — |
| pairs[μ=1, v=6, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=6, velocity].commanded_velocity_mps | 6 | 6 (+0.00%) | 6 (+0.00%) | — |
| pairs[μ=1, v=6, velocity].lag_m | 28.74064 | 28.64974 (-0.32%) | 27.40331 (-4.65%) | — |
| pairs[μ=1, v=6, velocity].plate_travel_m | 30 | 30 (-0.00%) | 30 (+0.00%) | — |
| pairs[μ=1, v=6, velocity].payload_travel_m | 1.259359 | 1.35026 (+7.22%) | 2.596694 (+106.19%) | — |
| pairs[μ=1, v=6, velocity].payload_final_z_m | 0.09999998 | 0.09513457 (-4.87%) | 0.09972417 (-0.28%) | — |
| pairs[μ=1, v=12, velocity].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| pairs[μ=1, v=12, velocity].commanded_velocity_mps | 12 | 12 (+0.00%) | 12 (+0.00%) | — |
| pairs[μ=1, v=12, velocity].lag_m | 59.50233 | 59.34182 (-0.27%) | 51.50697 (-13.44%) | — |
| pairs[μ=1, v=12, velocity].plate_travel_m | 60 | 60 (-0.00%) | 60 (+0.00%) | — |
| pairs[μ=1, v=12, velocity].payload_travel_m | 0.4976715 | 0.658177 (+32.25%) | 8.493028 (+1606.55%) | — |
| pairs[μ=1, v=12, velocity].payload_final_z_m | 0.1 | 0.0908922 (-9.11%) | 0.09972417 (-0.28%) | — |
| thresholds[0.2].mu | 0.2 | 0.2 (+0.00%) | 0.2 (+0.00%) | — |
| thresholds[0.2].carried_max_v | 1.8 | 1.8 (+0.00%) | 1.8 (+0.00%) | — |
| thresholds[0.2].failed_min_v | 2.4 | 2.4 (+0.00%) | 2.4 (+0.00%) | — |
| thresholds[0.5].mu | 0.5 | 0.5 (+0.00%) | 0.5 (+0.00%) | — |
| thresholds[0.5].carried_max_v | 3 | 3 (+0.00%) | 3 (+0.00%) | — |
| thresholds[0.5].failed_min_v | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) | — |
| thresholds[1].mu | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| thresholds[1].carried_max_v | 3.6 | 3.6 (+0.00%) | 3.6 (+0.00%) | — |
| thresholds[1].failed_min_v | 4.5 | 4.5 (+0.00%) | 4.5 (+0.00%) | — |

</details>

## B-220 · L2 push

Geometric push 1.2 ±0.02 m, peak speed 0.36–0.48 m/s, final height 0.15 ±0.005 m.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `cf16203b95eb43143bbb2e470ad7182ff08d9f9c`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:42.204631+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:09:48.479584+00:00.

[Gazebo result](../test/results/B-220.json)
[Isaac recording](../test/isaac_ref/B-220-push.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/B-220.json)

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

<details>
<summary>Isaac-matched numeric deviations for B-220</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| lanes[teleport].plate_max_pos_error_m | 6.000596e-08 | 0 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].plate_max_pos_error_during_contact_m | 6.000596e-08 | 0 (-100.00%) | 0 (-100.00%) | — |
| lanes[teleport].contact_frames | 182 | 61 (-66.48%) | 182 (+0.00%) | — |
| lanes[teleport].cube.displacement_m | 1.193331 | 1.651874e-05 (-100.00%) | 1.125157 (-5.71%) | — |
| lanes[teleport].cube.peak_speed_mps | 0.4000802 | 0.1635 (-59.13%) | 0.4883471 (+22.06%) | — |
| lanes[teleport].cube.final_z_m | 0.1500006 | 0.1499109 (-0.06%) | 0.1481271 (-1.25%) | — |

</details>

## C-221 · L2 weld

Rigid tree and loop attachment, with spring give mg/k as a control.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `a433af4742eda5b0be17ee53ae029a3dd9f1c2e8`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:48.756217+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:00.312411+00:00.

[Gazebo result](../test/results/C-221.json)
[Isaac recording](../test/isaac_ref/C-221-seam.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/C-221.json)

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

<details>
<summary>Isaac-matched numeric deviations for C-221</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| lanes[loop, impulse, 1 kg].mass_kg | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| lanes[loop, impulse, 1 kg].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006747496 (+2830004.88%) | — |
| lanes[loop, impulse, 1 kg].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.0006773057 (+2840725.99%) | — |
| lanes[loop, impulse, 1 kg].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681228 (+189963.26%) | — |
| lanes[loop, impulse, 1 kg].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) | — |
| lanes[loop, impulse, 1 kg].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.279635e-05 (+25847.74%) | — |
| lanes[loop, impulse, 10 kg].mass_kg | 10 | 10 (+0.00%) | 10 (+0.00%) | — |
| lanes[loop, impulse, 10 kg].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006751063 (+2831501.27%) | — |
| lanes[loop, impulse, 10 kg].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.0006752383 (+2832054.74%) | — |
| lanes[loop, impulse, 10 kg].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681395 (+190009.85%) | — |
| lanes[loop, impulse, 10 kg].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) | — |
| lanes[loop, impulse, 10 kg].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.259288e-05 (+25790.85%) | — |
| lanes[loop, impulse, 100 kg].mass_kg | 100 | 100 (+0.00%) | 100 (+0.00%) | — |
| lanes[loop, impulse, 100 kg].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006750699 (+2831348.40%) | — |
| lanes[loop, impulse, 100 kg].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.000675092 (+2831441.28%) | — |
| lanes[loop, impulse, 100 kg].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681393 (+190009.30%) | — |
| lanes[loop, impulse, 100 kg].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) | — |
| lanes[loop, impulse, 100 kg].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.261366e-05 (+25796.66%) | — |
| lanes[loop, impulse, 1000 kg].mass_kg | 1000 | 1000 (+0.00%) | 1000 (+0.00%) | — |
| lanes[loop, impulse, 1000 kg].static_give_mean_m | 2.384186e-08 | 0 (-100.00%) | 0.0006754036 (+2832748.20%) | — |
| lanes[loop, impulse, 1000 kg].static_give_max_m | 2.384186e-08 | 0 (-100.00%) | 0.000675406 (+2832757.89%) | — |
| lanes[loop, impulse, 1000 kg].motion_give_max_m | 3.584217e-07 | 0 (-100.00%) | 0.000681698 (+190094.40%) | — |
| lanes[loop, impulse, 1000 kg].follow_ratio | 0.9999999 | 1 (+0.00%) | 1 (+0.00%) | — |
| lanes[loop, impulse, 1000 kg].lag_m | 3.576279e-07 | 0 (-100.00%) | 9.242351e-05 (+25743.49%) | — |

</details>

## C-229 · L2 base and arm

Jointed arm follows and matches the driven-pendulum ODE. The unjointed arm stays.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `a433af4742eda5b0be17ee53ae029a3dd9f1c2e8`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:07:51.780423+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:00.464593+00:00.

[Gazebo result](../test/results/C-229.json)
[Isaac recording](../test/isaac_ref/C-229-basecarry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/C-229.json)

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

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| revolute[K=57295.78, a=2].K | 57295.78 | 57295.78 (+0.00%) | — | 57295.78 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].D | 2049.876 | 2049.876 (+0.00%) | — | 2049.876 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].accel | 2 | 2 (+0.00%) | — | 2 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].base_travel_m | 1 | 1 (-0.00%) | — | 1 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].arm_travel_m | 1 | 1 (-0.00%) | — | 1 (-0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].follow_ratio | 1 | 1 (-0.00%) | — | 1 (-0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].ride_error_max_m | 7.292039e-07 | 6.469887e-07 (-11.27%) | — | 0 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].peak_dev_accel_rad | 0.008785904 | 0.01285872 (+46.36%) | — | 2.792144e-05 (-99.68%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].peak_dev_decel_rad | 0.008786424 | 0.01285759 (+46.33%) | — | 2.792144e-05 (-99.68%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=2].residual_rad | 2.060003e-06 | 1.903677e-06 (-7.59%) | — | 8.163565e-22 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].K | 57295.78 | 57295.78 (+0.00%) | — | 57295.78 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].D | 2049.876 | 2049.876 (+0.00%) | — | 2049.876 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].accel | 5 | 5 (+0.00%) | — | 5 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].base_travel_m | 2.5 | 2.5 (-0.00%) | — | 2.5 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].arm_travel_m | 2.500001 | 2.5 (-0.00%) | — | 2.5 (-0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].follow_ratio | 1 | 1 (-0.00%) | — | 1 (-0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].ride_error_max_m | 1.432436e-06 | 7.90206e-07 (-44.83%) | — | 0 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].peak_dev_accel_rad | 0.02196233 | 0.03210301 (+46.17%) | — | 6.980361e-05 (-99.68%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].peak_dev_decel_rad | 0.02196355 | 0.03210018 (+46.15%) | — | 6.980361e-05 (-99.68%) | Gazebo explicit PD unstable / diverged |
| revolute[K=57295.78, a=5].residual_rad | 4.769853e-06 | 4.749386e-06 (-0.43%) | — | 2.040556e-21 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].K | 572957.8 | 572957.8 (+0.00%) | — | 572957.8 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].D | 6482.277 | 6482.277 (+0.00%) | — | 6482.277 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].accel | 2 | 2 (+0.00%) | — | 2 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].base_travel_m | 1 | 1 (-0.00%) | — | 1 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].arm_travel_m | 1 | 0.9999998 (-0.00%) | — | 1 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].follow_ratio | 1 | 0.9999998 (-0.00%) | — | 1 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].ride_error_max_m | 7.884736e-07 | 6.91673e-07 (-12.28%) | — | 0 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].peak_dev_accel_rad | 0.00351599 | 0.007610535 (+116.45%) | — | 4.101127e-06 (-99.88%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].peak_dev_decel_rad | 0.00351431 | 0.007611079 (+116.57%) | — | 4.101127e-06 (-99.88%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=2].residual_rad | 6.162441e-07 | 6.272586e-07 (+1.79%) | — | 1.428547e-26 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].K | 572957.8 | 572957.8 (+0.00%) | — | 572957.8 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].D | 6482.277 | 6482.277 (+0.00%) | — | 6482.277 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].inertia | 0.32 | 0.3333333 (+4.17%) | — | 0.3333333 (+4.17%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].accel | 5 | 5 (+0.00%) | — | 5 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].base_travel_m | 2.5 | 2.5 (-0.00%) | — | 2.5 (+0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].arm_travel_m | 2.500001 | 2.5 (-0.00%) | — | 2.5 (-0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].follow_ratio | 1 | 0.9999999 (-0.00%) | — | 1 (-0.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].ride_error_max_m | 1.819067e-06 | 7.855257e-07 (-56.82%) | — | 0 (-100.00%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].peak_dev_accel_rad | 0.008789844 | 0.0190169 (+116.35%) | — | 1.025282e-05 (-99.88%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].peak_dev_decel_rad | 0.008785798 | 0.01901824 (+116.47%) | — | 1.025282e-05 (-99.88%) | Gazebo explicit PD unstable / diverged |
| revolute[K=572957.8, a=5].residual_rad | 2.198674e-06 | 1.567567e-06 (-28.70%) | — | 3.571288e-26 (-100.00%) | Gazebo explicit PD unstable / diverged |
| accel_monotonic[0].peak_ratio | 2.499714 | 2.496595 (-0.12%) | — | — | Gazebo explicit PD unstable / diverged |
| accel_monotonic[1].peak_ratio | 2.499962 | 2.498758 (-0.05%) | — | — | Gazebo explicit PD unstable / diverged |
| hierarchy.lanes[physics].follow_ratio | -7.754818e-25 | 0 (+100.00%) | — | 0 (+100.00%) | Gazebo explicit PD unstable / diverged |
| hierarchy.lanes[physics].base_travel_m | 2.5 | 2.5 (-0.00%) | — | 2.5 (+0.00%) | Gazebo explicit PD unstable / diverged |
| hierarchy.lanes[physics].arm_travel_m | -1.938705e-24 | 0 (+100.00%) | — | 0 (+100.00%) | Gazebo explicit PD unstable / diverged |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: whole run |

</details>

## D1 · L2.5 push

Following lag 2v√(m/k), contact back-off F/k, cube travel 1.2 m.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `76b2dc6ce2fdd703a7eecc40899f9fe1eb8133ab`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:09:58.868043+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:16.922811+00:00.

[Gazebo result](../test/results/D1.json)
[Isaac recording](../test/isaac_ref/D1-l25-push.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/D1.json)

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

<details>
<summary>Isaac-matched numeric deviations for D1</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| points[k=10000, noFF].stiffness | 10000 | 10000 (+0.00%) | — | 10000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 10000) |
| points[k=10000, noFF].damping | 200 | 200 (+0.00%) | — | 200 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 200) |
| points[k=10000, noFF].control.max_lag_mm | 3.887446 | 8 (+105.79%) | — | 2.393162 (-38.44%) | Gazebo explicit PD unstable / diverged (raw 2.028894e+08) |
| points[k=10000, noFF].cube.max_lag_mm | 3.887446 | 14.94301 (+284.39%) | — | 4.360409 (+12.17%) | Gazebo explicit PD unstable / diverged (raw 2.028894e+08) |
| points[k=10000, noFF].cube.max_contact_lag_mm | 3.021801 | 14.94301 (+394.51%) | — | 4.360409 (+44.30%) | Gazebo explicit PD unstable / diverged (raw 0) |
| points[k=10000, noFF].cube.contact_frames | 303 | 297 (-1.98%) | — | 302 (-0.33%) | Gazebo explicit PD unstable / diverged (raw 0) |
| points[k=10000, noFF].cube.displacement_m | 1.207127 | 1.199465 (-0.63%) | — | 1.208277 (+0.10%) | Gazebo explicit PD unstable / diverged (raw 0) |
| points[k=10000, noFF].cube.peak_speed_mps | 0.4352263 | 0.4548435 (+4.51%) | — | 0.8897861 (+104.44%) | Gazebo explicit PD unstable / diverged (raw 0.1635) |
| points[k=10000, noFF].cube.final_z_m | 0.15 | 0.1499708 (-0.02%) | — | 0.1499527 (-0.03%) | Gazebo explicit PD unstable / diverged (raw 0.1499714) |
| points[k=100000, noFF].stiffness | 100000 | 100000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 100000), MuJoCo unstable / diverged (raw 100000) |
| points[k=100000, noFF].damping | 632.4555 | 632.4555 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 632.4555), MuJoCo unstable / diverged (raw 632.4555) |
| points[k=100000, noFF].control.max_lag_mm | 2.397858 | 2.529822 (+5.50%) | — | — | Gazebo explicit PD unstable / diverged (raw 7.594254e+08), MuJoCo unstable / diverged (raw 7.06903e+07) |
| points[k=100000, noFF].cube.max_lag_mm | 2.52611 | 7.879946 (+211.94%) | — | — | Gazebo explicit PD unstable / diverged (raw 7.594254e+08), MuJoCo unstable / diverged (raw 7.06903e+07) |
| points[k=100000, noFF].cube.max_contact_lag_mm | 2.52611 | 7.879946 (+211.94%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw 6.419605e+07) |
| points[k=100000, noFF].cube.contact_frames | 303 | 180 (-40.59%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw 195) |
| points[k=100000, noFF].cube.displacement_m | 1.200133 | 1.207199 (+0.59%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw -6.815659e-13) |
| points[k=100000, noFF].cube.peak_speed_mps | 0.4316491 | 0.4777635 (+10.68%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.1635), MuJoCo unstable / diverged (raw 0.1601182) |
| points[k=100000, noFF].cube.final_z_m | 0.15 | 0.1499711 (-0.02%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.1499714), MuJoCo unstable / diverged (raw 0.1485651) |
| points[k=1e+06, noFF].stiffness | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| points[k=1e+06, noFF].damping | 2000 | 2000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2000), MuJoCo unstable / diverged (raw 2000) |
| points[k=1e+06, noFF].control.max_lag_mm | 0.7999196 | 0.8 (+0.01%) | — | — | Gazebo explicit PD unstable / diverged (raw 1e+09), MuJoCo unstable / diverged (raw 6.11376e+07) |
| points[k=1e+06, noFF].cube.max_lag_mm | 0.8150434 | 5.736271 (+603.80%) | — | — | Gazebo explicit PD unstable / diverged (raw 1e+09), MuJoCo unstable / diverged (raw 6.11376e+07) |
| points[k=1e+06, noFF].cube.max_contact_lag_mm | 0.8150434 | 5.736271 (+603.80%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw 5.767988e+07) |
| points[k=1e+06, noFF].cube.contact_frames | 303 | 180 (-40.59%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw 203) |
| points[k=1e+06, noFF].cube.displacement_m | 1.199998 | 1.207688 (+0.64%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw -6.816769e-13) |
| points[k=1e+06, noFF].cube.peak_speed_mps | 0.4635439 | 0.4947062 (+6.72%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.1635), MuJoCo unstable / diverged (raw 0.1601182) |
| points[k=1e+06, noFF].cube.final_z_m | 0.1499999 | 0.1499711 (-0.02%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.1499714), MuJoCo unstable / diverged (raw 0.1489141) |
| points[k=1e+07, noFF].stiffness | 1e+07 | 1e+07 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1e+07), MuJoCo unstable / diverged (raw 1e+07) |
| points[k=1e+07, noFF].damping | 6324.555 | 6324.555 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 6324.555), MuJoCo unstable / diverged (raw 6324.555) |
| points[k=1e+07, noFF].control.max_lag_mm | 0.2531401 | 0.2529822 (-0.06%) | — | — | Gazebo explicit PD unstable / diverged (raw 1.000002e+09), MuJoCo unstable / diverged (raw 2.392139e+07) |
| points[k=1e+07, noFF].cube.max_lag_mm | 0.2531306 | 5.03645 (+1889.66%) | — | — | Gazebo explicit PD unstable / diverged (raw 1.000002e+09), MuJoCo unstable / diverged (raw 2.392139e+07) |
| points[k=1e+07, noFF].cube.max_contact_lag_mm | 0.2531306 | 5.03645 (+1889.66%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw 2.392139e+07) |
| points[k=1e+07, noFF].cube.contact_frames | 303 | 180 (-40.59%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw 177) |
| points[k=1e+07, noFF].cube.displacement_m | 1.2004 | 1.207807 (+0.62%) | — | — | Gazebo explicit PD unstable / diverged (raw 0), MuJoCo unstable / diverged (raw -6.812328e-13) |
| points[k=1e+07, noFF].cube.peak_speed_mps | 0.4747555 | 0.498918 (+5.09%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.1635), MuJoCo unstable / diverged (raw 237383.1) |
| points[k=1e+07, noFF].cube.final_z_m | 0.1499996 | 0.1499711 (-0.02%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.1499714), MuJoCo unstable / diverged (raw 0.1472841) |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: points[k=10000, noFF], points[k=10000, FF], points[k=100000, noFF], points[k=100000, FF], points[k=1e+06, noFF], points[k=1e+06, FF], points[k=1e+07, noFF], points[k=1e+07, FF] |
| — | — | — | — | — | MuJoCo unstable / diverged: points[k=100000, noFF], points[k=1e+06, noFF], points[k=1e+07, noFF] |

</details>

## D2 · L2.5 delivery

Payload lag <1 mm. Carrier follows the loaded ODE.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `baf293768111244d91d56f4fe505f01786dd9de5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:12:01.981619+00:00.
MuJoCo mujoco 3.12.0, revision `3ff24633f9c16a3a7ca7499314bd8b78ab6f4074`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:11:14.346868+00:00.

[Gazebo result](../test/results/D2.json)
[Isaac recording](../test/isaac_ref/D2-l25-carry.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/D2.json)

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

<details>
<summary>Isaac-matched numeric deviations for D2</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

Gazebo native spring uses the DART passive spring/damper with a target-only force offset. Gazebo explicit PD evaluates the full force from the prior state.

| Quantity | Isaac | Gazebo native spring (deviation) | Gazebo explicit PD (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|---|
| points[k=10000, noFF].stiffness | 10000 | 10000 (+0.00%) | — | 10000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 10000) |
| points[k=10000, noFF].damping | 200 | 200 (+0.00%) | — | 200 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 200) |
| points[k=10000, noFF].carrier.travel_m | 4.6875 | 4.6875 (-0.00%) | — | 4.6875 (-0.00%) | Gazebo explicit PD unstable / diverged (raw 186447.4) |
| points[k=10000, noFF].carrier.err_max_mm | 14.08005 | 37.76569 (+168.22%) | — | 6.370833 (-54.75%) | Gazebo explicit PD unstable / diverged (raw 1.964134e+08) |
| points[k=10000, noFF].carrier.err_plateau_mean_mm | 7.634625 | 20.68333 (+170.91%) | — | 3.537482 (-53.67%) | Gazebo explicit PD unstable / diverged (raw 1.248769e+08) |
| points[k=10000, noFF].carrier.err_settle_mm | 0.002761682 | 0.01542057 (+458.38%) | — | 0.01016048 (+267.91%) | Gazebo explicit PD unstable / diverged (raw 1.186096e+08) |
| points[k=10000, noFF].payload.travel_m | 4.687473 | 4.6875 (+0.00%) | — | 4.687505 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 0.08931089) |
| points[k=10000, noFF].payload.lag_mm | 0.02711036 | -4.00277e-05 (-100.15%) | — | -0.004845103 (-117.87%) | Gazebo explicit PD unstable / diverged (raw 1.864473e+08) |
| points[k=10000, noFF].payload.final_z_m | 0.8000018 | 0.7999709 (-0.00%) | — | 0.7999913 (-0.00%) | Gazebo explicit PD unstable / diverged (raw 0.05308655) |
| points[k=100000, noFF].stiffness | 100000 | 100000 (+0.00%) | — | 100000 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 100000) |
| points[k=100000, noFF].damping | 632.4555 | 632.4555 (+0.00%) | — | 632.4555 (+0.00%) | Gazebo explicit PD unstable / diverged (raw 632.4555) |
| points[k=100000, noFF].carrier.travel_m | 4.687503 | 4.6875 (-0.00%) | — | 4.687441 (-0.00%) | Gazebo explicit PD unstable / diverged (raw -551254.5) |
| points[k=100000, noFF].carrier.err_max_mm | 10.19835 | 12.0914 (+18.56%) | — | 19.41939 (+90.42%) | Gazebo explicit PD unstable / diverged (raw 8.687034e+08) |
| points[k=100000, noFF].carrier.err_plateau_mean_mm | 5.589076 | 6.715531 (+20.15%) | — | 10.6005 (+89.66%) | Gazebo explicit PD unstable / diverged (raw 2.847425e+08) |
| points[k=100000, noFF].carrier.err_settle_mm | 0.001629194 | 0.007340892 (+350.58%) | — | 0.04493525 (+2658.13%) | Gazebo explicit PD unstable / diverged (raw 2.589069e+08) |
| points[k=100000, noFF].payload.travel_m | 4.533625 | 4.6875 (+3.39%) | — | 4.678455 (+3.19%) | Gazebo explicit PD unstable / diverged (raw -8.966099e-12) |
| points[k=100000, noFF].payload.lag_mm | 153.8777 | -3.971161e-05 (-100.00%) | — | 8.985473 (-94.16%) | Gazebo explicit PD unstable / diverged (raw -5.512545e+08) |
| points[k=100000, noFF].payload.final_z_m | 0.8000068 | 0.7999709 (-0.00%) | — | 0.7986145 (-0.17%) | Gazebo explicit PD unstable / diverged (raw 0.05314469) |
| points[k=1e+06, noFF].stiffness | 1000000 | 1000000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1000000), MuJoCo unstable / diverged (raw 1000000) |
| points[k=1e+06, noFF].damping | 2000 | 2000 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 2000), MuJoCo unstable / diverged (raw 2000) |
| points[k=1e+06, noFF].carrier.travel_m | 4.687499 | 4.6875 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw -11972.36), MuJoCo unstable / diverged (raw -9455.257) |
| points[k=1e+06, noFF].carrier.err_max_mm | 3.748655 | 3.969333 (+5.89%) | — | — | Gazebo explicit PD unstable / diverged (raw 4.314405e+08), MuJoCo unstable / diverged (raw 6.139415e+07) |
| points[k=1e+06, noFF].carrier.err_plateau_mean_mm | 2.054955 | 2.269333 (+10.43%) | — | — | Gazebo explicit PD unstable / diverged (raw 1.95604e+08), MuJoCo unstable / diverged (raw 4212767) |
| points[k=1e+06, noFF].carrier.err_settle_mm | 0.0006278356 | 0.005479251 (+772.72%) | — | — | Gazebo explicit PD unstable / diverged (raw 2.007188e+08), MuJoCo unstable / diverged (raw 2204384) |
| points[k=1e+06, noFF].payload.travel_m | 4.48391 | 4.6875 (+4.54%) | — | — | Gazebo explicit PD unstable / diverged (raw -8.966518e-12), MuJoCo unstable / diverged (raw 868.0412) |
| points[k=1e+06, noFF].payload.lag_mm | 203.5892 | -3.959756e-05 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw -1.197236e+07), MuJoCo unstable / diverged (raw -1.03233e+07) |
| points[k=1e+06, noFF].payload.final_z_m | 0.8000069 | 0.7999709 (-0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.05314469), MuJoCo unstable / diverged (raw 1736.842) |
| points[k=1e+07, noFF].stiffness | 1e+07 | 1e+07 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 1e+07), MuJoCo unstable / diverged (raw 1e+07) |
| points[k=1e+07, noFF].damping | 6324.555 | 6324.555 (+0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 6324.555), MuJoCo unstable / diverged (raw 6324.555) |
| points[k=1e+07, noFF].carrier.travel_m | 4.6875 | 4.6875 (-0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 9443.885), MuJoCo unstable / diverged (raw -2436.645) |
| points[k=1e+07, noFF].carrier.err_max_mm | 1.186132 | 1.39799 (+17.86%) | — | — | Gazebo explicit PD unstable / diverged (raw 8.062356e+08), MuJoCo unstable / diverged (raw 2.37051e+07) |
| points[k=1e+07, noFF].carrier.err_plateau_mean_mm | 0.6494444 | 0.8604031 (+32.48%) | — | — | Gazebo explicit PD unstable / diverged (raw 1.9414e+08), MuJoCo unstable / diverged (raw 2468692) |
| points[k=1e+07, noFF].carrier.err_settle_mm | 0.0002503395 | 0.005090781 (+1933.55%) | — | — | Gazebo explicit PD unstable / diverged (raw 2.934294e+08), MuJoCo unstable / diverged (raw 847768.1) |
| points[k=1e+07, noFF].payload.travel_m | 4.489343 | 4.6875 (+4.41%) | — | — | Gazebo explicit PD unstable / diverged (raw 8.966478e-12), MuJoCo unstable / diverged (raw 4340.195) |
| points[k=1e+07, noFF].payload.lag_mm | 198.1573 | -3.956503e-05 (-100.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 9443885), MuJoCo unstable / diverged (raw -6776840) |
| points[k=1e+07, noFF].payload.final_z_m | 0.8000018 | 0.7999709 (-0.00%) | — | — | Gazebo explicit PD unstable / diverged (raw 0.05314469), MuJoCo unstable / diverged (raw 8681.123) |
| — | — | — | — | — | Gazebo explicit PD unstable / diverged: points[k=10000, noFF], points[k=10000, FF], points[k=100000, noFF], points[k=100000, FF], points[k=1e+06, noFF], points[k=1e+06, FF], points[k=1e+07, noFF], points[k=1e+07, FF] |
| — | — | — | — | — | MuJoCo unstable / diverged: points[k=1e+06, noFF], points[k=1e+07, noFF] |

</details>

## D1-viz · D1 visualization

Frame statistics, steady following lag and visible reference gap.

Isaac isaac_sim 6.0.1, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `7ff1922345e68ab7caf6c6dc1bd418b8531d4a00`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:11:04.287548+00:00.
MuJoCo mujoco 3.12.0, revision `3ff24633f9c16a3a7ca7499314bd8b78ab6f4074`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:11:24.527037+00:00.

[Gazebo result](../test/results/D1-viz.json)
[Isaac recording](../test/isaac_ref/D1-viz-6.0.1.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/D1-viz.json)
[MuJoCo frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/artifacts/D1-frames/D1-1e+04-00.png)
[MuJoCo video](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/artifacts/D1-viz.mp4)
[Gazebo frame](../test/results/artifacts/D1-10000-08.png)
[Gazebo frame](../test/results/artifacts/D1-1000000-08.png)
[Gazebo video](../test/results/artifacts/D1-side-by-side.mp4)

| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |
|---|---|---|---|---|
| nonblack_10000 | 32 · all frames | 32 (Δ +0) ✓ | — | — |
| nonblack_1e+06 | 32 · all frames | 32 (Δ +0) ✓ | — | — |
| gap | None · Trace has no pixel gap measurements | N/A (Trace has no pixel gap measurements) | — | — |
| mean_lum_0 | [12, 245] · inclusive interval | — | 150.2264 (Δ to band +0) ✓ | 128.5975 (Δ to band +0) ✓ |
| nonblack_frac_0 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_0 | 10 · inclusive interval | — | 23.9365 (Δ +13.94) ✓ | 56.25159 (Δ +46.25) ✓ |
| lum_span_0 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_0 | 0.009 · rel 1e-08 | — | 0.009 (Δ +0%) ✓ | 0 (Δ +0) ✓ |
| mean_lum_1 | [12, 245] · inclusive interval | — | 149.8874 (Δ to band +0) ✓ | 128.5716 (Δ to band +0) ✓ |
| nonblack_frac_1 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_1 | 10 · inclusive interval | — | 24.72325 (Δ +14.72) ✓ | 56.24117 (Δ +46.24) ✓ |
| lum_span_1 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_1 | 0.153 · rel 1e-08 | — | 0.153 (Δ +0%) ✓ | 0.161 (Δ +0%) ✓ |
| mean_lum_2 | [12, 245] · inclusive interval | — | 149.8849 (Δ to band +0) ✓ | 128.5595 (Δ to band +0) ✓ |
| nonblack_frac_2 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_2 | 10 · inclusive interval | — | 24.7265 (Δ +14.73) ✓ | 56.23985 (Δ +46.24) ✓ |
| lum_span_2 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_2 | 0.329 · rel 1e-08 | — | 0.329 (Δ +0%) ✓ | 0.321 (Δ +0%) ✓ |
| mean_lum_3 | [12, 245] · inclusive interval | — | 149.8856 (Δ to band +0) ✓ | 128.5478 (Δ to band +0) ✓ |
| nonblack_frac_3 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_3 | 10 · inclusive interval | — | 24.72576 (Δ +14.73) ✓ | 56.23676 (Δ +46.24) ✓ |
| lum_span_3 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_3 | 0.489 · rel 1e-08 | — | 0.489 (Δ +0%) ✓ | 0.482 (Δ +0%) ✓ |
| mean_lum_4 | [12, 245] · inclusive interval | — | 149.886 (Δ to band +0) ✓ | 128.5353 (Δ to band +0) ✓ |
| nonblack_frac_4 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_4 | 10 · inclusive interval | — | 24.72511 (Δ +14.73) ✓ | 56.23496 (Δ +46.23) ✓ |
| lum_span_4 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_4 | 0.649 · rel 1e-08 | — | 0.649 (Δ +0%) ✓ | 0.643 (Δ +0%) ✓ |
| lag_4 | 8 · rel 0.03 | — | 8 (Δ -1.998e-12%) ✓ | 8 (Δ -5.995e-13%) ✓ |
| gap_4 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_5 | [12, 245] · inclusive interval | — | 148.3486 (Δ to band +0) ✓ | 128.524 (Δ to band +0) ✓ |
| nonblack_frac_5 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_5 | 10 · inclusive interval | — | 31.82643 (Δ +21.83) ✓ | 56.23324 (Δ +46.23) ✓ |
| lum_span_5 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_5 | 0.809 · rel 1e-08 | — | 0.809 (Δ +0%) ✓ | 0.803 (Δ +0%) ✓ |
| lag_5 | 8 · rel 0.03 | — | 8 (Δ -4.075e-12%) ✓ | 8 (Δ -3.375e-12%) ✓ |
| gap_5 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_6 | [12, 245] · inclusive interval | — | 145.8582 (Δ to band +0) ✓ | 128.5126 (Δ to band +0) ✓ |
| nonblack_frac_6 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_6 | 10 · inclusive interval | — | 40.50413 (Δ +30.5) ✓ | 56.23221 (Δ +46.23) ✓ |
| lum_span_6 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_6 | 0.969 · rel 1e-08 | — | 0.969 (Δ +0%) ✓ | 0.964 (Δ +0%) ✓ |
| lag_6 | 8 · rel 0.03 | — | 8 (Δ -4.075e-12%) ✓ | 8 (Δ -4.075e-12%) ✓ |
| gap_6 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_7 | [12, 245] · inclusive interval | — | 144.0325 (Δ to band +0) ✓ | 128.5001 (Δ to band +0) ✓ |
| nonblack_frac_7 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_7 | 10 · inclusive interval | — | 46.23923 (Δ +36.24) ✓ | 56.23137 (Δ +46.23) ✓ |
| lum_span_7 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_7 | 1.129 · rel 1e-08 | — | 1.129 (Δ +0%) ✓ | 1.125 (Δ +0%) ✓ |
| lag_7 | 8 · rel 0.03 | — | 8 (Δ -4.774e-12%) ✓ | 8 (Δ -3.375e-12%) ✓ |
| gap_7 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_8 | [12, 245] · inclusive interval | — | 142.1832 (Δ to band +0) ✓ | 128.4888 (Δ to band +0) ✓ |
| nonblack_frac_8 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_8 | 10 · inclusive interval | — | 51.04224 (Δ +41.04) ✓ | 56.2301 (Δ +46.23) ✓ |
| lum_span_8 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_8 | 1.289 · rel 1e-08 | — | 1.289 (Δ +0%) ✓ | 1.285 (Δ +0%) ✓ |
| lag_8 | 8 · rel 0.03 | — | 8 (Δ +2.864e-12%) ✓ | 8 (Δ +4.263e-12%) ✓ |
| gap_8 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_9 | [12, 245] · inclusive interval | — | 140.3474 (Δ to band +0) ✓ | 128.47 (Δ to band +0) ✓ |
| nonblack_frac_9 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_9 | 10 · inclusive interval | — | 52.07789 (Δ +42.08) ✓ | 56.23713 (Δ +46.24) ✓ |
| lum_span_9 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_9 | 1.449 · rel 1e-08 | — | 1.449 (Δ +0%) ✓ | 1.446 (Δ +0%) ✓ |
| lag_9 | 8 · rel 0.03 | — | 8 (Δ +1.465e-12%) ✓ | 8 (Δ +2.864e-12%) ✓ |
| gap_9 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_10 | [12, 245] · inclusive interval | — | 138.4948 (Δ to band +0) ✓ | 128.4386 (Δ to band +0) ✓ |
| nonblack_frac_10 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_10 | 10 · inclusive interval | — | 52.09002 (Δ +42.09) ✓ | 56.23661 (Δ +46.24) ✓ |
| lum_span_10 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_10 | 1.609 · rel 1e-08 | — | 1.609 (Δ +0%) ✓ | 1.606 (Δ +0%) ✓ |
| lag_10 | 8 · rel 0.03 | — | 8 (Δ +1.465e-12%) ✓ | 8 (Δ +4.263e-12%) ✓ |
| gap_10 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_11 | [12, 245] · inclusive interval | — | 137.4952 (Δ to band +0) ✓ | 128.441 (Δ to band +0) ✓ |
| nonblack_frac_11 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_11 | 10 · inclusive interval | — | 52.09495 (Δ +42.09) ✓ | 56.24382 (Δ +46.24) ✓ |
| lum_span_11 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_11 | 1.769 · rel 1e-08 | — | 1.769 (Δ +0%) ✓ | 1.767 (Δ +0%) ✓ |
| lag_11 | 8 · rel 0.03 | — | 8 (Δ +2.864e-12%) ✓ | 8 (Δ +2.864e-12%) ✓ |
| gap_11 | [10.95048, 14.95048] · inclusive interval | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ |
| mean_lum_12 | [12, 245] · inclusive interval | — | 138.3277 (Δ to band +0) ✓ | 128.4003 (Δ to band +0) ✓ |
| nonblack_frac_12 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_12 | 10 · inclusive interval | — | 52.14058 (Δ +42.14) ✓ | 56.26895 (Δ +46.27) ✓ |
| lum_span_12 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_12 | 1.929 · rel 1e-08 | — | 1.929 (Δ +0%) ✓ | 1.928 (Δ +0%) ✓ |
| mean_lum_13 | [12, 245] · inclusive interval | — | 139.5251 (Δ to band +0) ✓ | 128.3805 (Δ to band +0) ✓ |
| nonblack_frac_13 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_13 | 10 · inclusive interval | — | 52.09472 (Δ +42.09) ✓ | 56.28483 (Δ +46.28) ✓ |
| lum_span_13 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_13 | 2.089 · rel 1e-08 | — | 2.089 (Δ +0%) ✓ | 2.088 (Δ +0%) ✓ |
| mean_lum_14 | [12, 245] · inclusive interval | — | 139.5132 (Δ to band +0) ✓ | 128.4072 (Δ to band +0) ✓ |
| nonblack_frac_14 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_14 | 10 · inclusive interval | — | 52.09748 (Δ +42.1) ✓ | 56.28492 (Δ +46.28) ✓ |
| lum_span_14 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 153 (Δ to band +0) ✓ |
| sample_time_14 | 2.249 · rel 1e-08 | — | 2.249 (Δ +0%) ✓ | 2.249 (Δ +0%) ✓ |
| mean_lum_15 | [12, 245] · inclusive interval | — | 139.514 (Δ to band +0) ✓ | 128.4328 (Δ to band +0) ✓ |
| nonblack_frac_15 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_15 | 10 · inclusive interval | — | 52.09752 (Δ +42.1) ✓ | 56.28661 (Δ +46.29) ✓ |
| lum_span_15 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_15 | 2.409 · rel 1e-08 | — | 2.409 (Δ +0%) ✓ | 2.41 (Δ +0%) ✓ |
| mean_lum_16 | [12, 245] · inclusive interval | — | 139.5162 (Δ to band +0) ✓ | 128.4403 (Δ to band +0) ✓ |
| nonblack_frac_16 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_16 | 10 · inclusive interval | — | 52.09689 (Δ +42.1) ✓ | 56.28713 (Δ +46.29) ✓ |
| lum_span_16 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_16 | 2.569 · rel 1e-08 | — | 2.569 (Δ +0%) ✓ | 2.57 (Δ +0%) ✓ |
| contact_16 | True · required | — | True ✓ | True ✓ |
| lag_16 | 8.4905 · rel 0.03 | — | 8.490398 (Δ -0.001203%) ✓ | 8.511431 (Δ +0.1522%) ✓ |
| gap_16 | [11.74434, 15.74434] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_17 | [12, 245] · inclusive interval | — | 139.5161 (Δ to band +0) ✓ | 128.4309 (Δ to band +0) ✓ |
| nonblack_frac_17 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_17 | 10 · inclusive interval | — | 52.09688 (Δ +42.1) ✓ | 56.28314 (Δ +46.28) ✓ |
| lum_span_17 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_17 | 2.729 · rel 1e-08 | — | 2.729 (Δ +0%) ✓ | 2.731 (Δ +0%) ✓ |
| contact_17 | True · required | — | True ✓ | True ✓ |
| lag_17 | 8.4905 · rel 0.03 | — | 8.49048 (Δ -0.0002408%) ✓ | 8.571312 (Δ +0.8568%) ✓ |
| gap_17 | [11.74448, 15.74448] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_18 | [12, 245] · inclusive interval | — | 139.5175 (Δ to band +0) ✓ | 128.4184 (Δ to band +0) ✓ |
| nonblack_frac_18 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_18 | 10 · inclusive interval | — | 52.09657 (Δ +42.1) ✓ | 56.28437 (Δ +46.28) ✓ |
| lum_span_18 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_18 | 2.889 · rel 1e-08 | — | 2.889 (Δ +0%) ✓ | 2.892 (Δ +0%) ✓ |
| contact_18 | True · required | — | True ✓ | True ✓ |
| lag_18 | 8.4905 · rel 0.03 | — | 8.490496 (Δ -4.821e-05%) ✓ | 8.536373 (Δ +0.4456%) ✓ |
| gap_18 | [11.7445, 15.7445] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_19 | [12, 245] · inclusive interval | — | 139.5166 (Δ to band +0) ✓ | 128.4055 (Δ to band +0) ✓ |
| nonblack_frac_19 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_19 | 10 · inclusive interval | — | 52.09679 (Δ +42.1) ✓ | 56.28625 (Δ +46.29) ✓ |
| lum_span_19 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_19 | 3.049 · rel 1e-08 | — | 3.049 (Δ +0%) ✓ | 3.052 (Δ +0%) ✓ |
| contact_19 | True · required | — | True ✓ | True ✓ |
| lag_19 | 8.4905 · rel 0.03 | — | 8.490499 (Δ -9.629e-06%) ✓ | 8.556657 (Δ +0.6843%) ✓ |
| gap_19 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_20 | [12, 245] · inclusive interval | — | 139.5154 (Δ to band +0) ✓ | 128.3892 (Δ to band +0) ✓ |
| nonblack_frac_20 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_20 | 10 · inclusive interval | — | 52.09714 (Δ +42.1) ✓ | 56.29011 (Δ +46.29) ✓ |
| lum_span_20 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_20 | 3.209 · rel 1e-08 | — | 3.209 (Δ +0%) ✓ | 3.213 (Δ +0%) ✓ |
| contact_20 | True · required | — | True ✓ | True ✓ |
| lag_20 | 8.4905 · rel 0.03 | — | 8.4905 (Δ -1.904e-06%) ✓ | 8.565455 (Δ +0.7878%) ✓ |
| gap_20 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_21 | [12, 245] · inclusive interval | — | 139.5134 (Δ to band +0) ✓ | 128.376 (Δ to band +0) ✓ |
| nonblack_frac_21 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_21 | 10 · inclusive interval | — | 52.0976 (Δ +42.1) ✓ | 56.29895 (Δ +46.3) ✓ |
| lum_span_21 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_21 | 3.369 · rel 1e-08 | — | 3.369 (Δ +0%) ✓ | 3.374 (Δ +0%) ✓ |
| contact_21 | True · required | — | True ✓ | True ✓ |
| lag_21 | 8.4905 · rel 0.03 | — | 8.4905 (Δ -3.579e-07%) ✓ | 8.534201 (Δ +0.4201%) ✓ |
| gap_21 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_22 | [12, 245] · inclusive interval | — | 139.5152 (Δ to band +0) ✓ | 128.3467 (Δ to band +0) ✓ |
| nonblack_frac_22 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_22 | 10 · inclusive interval | — | 52.09716 (Δ +42.1) ✓ | 56.30281 (Δ +46.3) ✓ |
| lum_span_22 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_22 | 3.529 · rel 1e-08 | — | 3.529 (Δ +0%) ✓ | 3.534 (Δ +0%) ✓ |
| contact_22 | True · required | — | True ✓ | True ✓ |
| lag_22 | 8.4905 · rel 0.03 | — | 8.4905 (Δ -4.863e-08%) ✓ | 8.53075 (Δ +0.3795%) ✓ |
| gap_22 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_23 | [12, 245] · inclusive interval | — | 139.5172 (Δ to band +0) ✓ | 128.3162 (Δ to band +0) ✓ |
| nonblack_frac_23 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_23 | 10 · inclusive interval | — | 52.09659 (Δ +42.1) ✓ | 56.30415 (Δ +46.3) ✓ |
| lum_span_23 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_23 | 3.689 · rel 1e-08 | — | 3.689 (Δ +0%) ✓ | 3.695 (Δ +0%) ✓ |
| contact_23 | True · required | — | True ✓ | True ✓ |
| lag_23 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +1.31e-08%) ✓ | 8.532915 (Δ +0.405%) ✓ |
| gap_23 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_24 | [12, 245] · inclusive interval | — | 139.5169 (Δ to band +0) ✓ | 128.2907 (Δ to band +0) ✓ |
| nonblack_frac_24 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_24 | 10 · inclusive interval | — | 52.09665 (Δ +42.1) ✓ | 56.30654 (Δ +46.31) ✓ |
| lum_span_24 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_24 | 3.849 · rel 1e-08 | — | 3.849 (Δ +0%) ✓ | 3.855 (Δ +0%) ✓ |
| contact_24 | True · required | — | True ✓ | True ✓ |
| lag_24 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.534e-08%) ✓ | 8.549744 (Δ +0.603%) ✓ |
| gap_24 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_25 | [12, 245] · inclusive interval | — | 139.5162 (Δ to band +0) ✓ | 128.2672 (Δ to band +0) ✓ |
| nonblack_frac_25 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_25 | 10 · inclusive interval | — | 52.09693 (Δ +42.1) ✓ | 56.30771 (Δ +46.31) ✓ |
| lum_span_25 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_25 | 4.009 · rel 1e-08 | — | 4.009 (Δ +0%) ✓ | 4.016 (Δ +0%) ✓ |
| contact_25 | True · required | — | True ✓ | True ✓ |
| lag_25 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.772e-08%) ✓ | 8.500053 (Δ +0.01828%) ✓ |
| gap_25 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_26 | [12, 245] · inclusive interval | — | 139.5153 (Δ to band +0) ✓ | 128.2407 (Δ to band +0) ✓ |
| nonblack_frac_26 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_26 | 10 · inclusive interval | — | 52.09712 (Δ +42.1) ✓ | 56.30962 (Δ +46.31) ✓ |
| lum_span_26 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_26 | 4.169 · rel 1e-08 | — | 4.169 (Δ +0%) ✓ | 4.177 (Δ +0%) ✓ |
| contact_26 | True · required | — | True ✓ | True ✓ |
| lag_26 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.815e-08%) ✓ | 8.525202 (Δ +0.3142%) ✓ |
| gap_26 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_27 | [12, 245] · inclusive interval | — | 139.5154 (Δ to band +0) ✓ | 128.2047 (Δ to band +0) ✓ |
| nonblack_frac_27 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_27 | 10 · inclusive interval | — | 52.09715 (Δ +42.1) ✓ | 56.30987 (Δ +46.31) ✓ |
| lum_span_27 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_27 | 4.345 · rel 1e-08 | — | 4.345 (Δ +0%) ✓ | 4.337 (Δ +0%) ✓ |
| contact_27 | True · required | — | True ✓ | True ✓ |
| lag_27 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.825e-08%) ✓ | 8.545122 (Δ +0.5486%) ✓ |
| gap_27 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_28 | [12, 245] · inclusive interval | — | 139.5153 (Δ to band +0) ✓ | 128.1524 (Δ to band +0) ✓ |
| nonblack_frac_28 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_28 | 10 · inclusive interval | — | 52.09712 (Δ +42.1) ✓ | 56.30819 (Δ +46.31) ✓ |
| lum_span_28 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_28 | 4.505 · rel 1e-08 | — | 4.505 (Δ +0%) ✓ | 4.498 (Δ +0%) ✓ |
| contact_28 | True · required | — | True ✓ | True ✓ |
| lag_28 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.579123 (Δ +0.9487%) ✓ |
| gap_28 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_29 | [12, 245] · inclusive interval | — | 139.5177 (Δ to band +0) ✓ | 128.0927 (Δ to band +0) ✓ |
| nonblack_frac_29 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_29 | 10 · inclusive interval | — | 52.0965 (Δ +42.1) ✓ | 56.30784 (Δ +46.31) ✓ |
| lum_span_29 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_29 | 4.665 · rel 1e-08 | — | 4.665 (Δ +0%) ✓ | 4.659 (Δ +0%) ✓ |
| contact_29 | True · required | — | True ✓ | True ✓ |
| lag_29 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.573997 (Δ +0.8884%) ✓ |
| gap_29 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_30 | [12, 245] · inclusive interval | — | 139.5177 (Δ to band +0) ✓ | 128.0431 (Δ to band +0) ✓ |
| nonblack_frac_30 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_30 | 10 · inclusive interval | — | 52.09648 (Δ +42.1) ✓ | 56.31026 (Δ +46.31) ✓ |
| lum_span_30 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_30 | 4.825 · rel 1e-08 | — | 4.825 (Δ +0%) ✓ | 4.819 (Δ +0%) ✓ |
| contact_30 | True · required | — | True ✓ | True ✓ |
| lag_30 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.583345 (Δ +0.9983%) ✓ |
| gap_30 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_31 | [12, 245] · inclusive interval | — | 139.5139 (Δ to band +0) ✓ | 128.0206 (Δ to band +0) ✓ |
| nonblack_frac_31 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_31 | 10 · inclusive interval | — | 52.09737 (Δ +42.1) ✓ | 56.31163 (Δ +46.31) ✓ |
| lum_span_31 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_31 | 4.985 · rel 1e-08 | — | 4.985 (Δ +0%) ✓ | 4.98 (Δ +0%) ✓ |
| contact_31 | True · required | — | True ✓ | True ✓ |
| lag_31 | 8.4905 · rel 0.03 | — | 8.4905 (Δ +2.826e-08%) ✓ | 8.52011 (Δ +0.2543%) ✓ |
| gap_31 | [11.74451, 15.74451] · inclusive interval | — | 13 (Δ to band +0) ✓ | 14 (Δ to band +0) ✓ |
| mean_lum_32 | [12, 245] · inclusive interval | — | 150.3871 (Δ to band +0) ✓ | 128.5975 (Δ to band +0) ✓ |
| nonblack_frac_32 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_32 | 10 · inclusive interval | — | 23.63242 (Δ +13.63) ✓ | 56.25159 (Δ +46.25) ✓ |
| lum_span_32 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_32 | 0.0087 · rel 1e-08 | — | 0.0087 (Δ +0%) ✓ | 0 (Δ +0) ✓ |
| mean_lum_33 | [12, 245] · inclusive interval | — | 150.3878 (Δ to band +0) ✓ | 128.5702 (Δ to band +0) ✓ |
| nonblack_frac_33 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_33 | 10 · inclusive interval | — | 23.63156 (Δ +13.63) ✓ | 56.24064 (Δ +46.24) ✓ |
| lum_span_33 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_33 | 0.1527 · rel 1e-08 | — | 0.1527 (Δ +0%) ✓ | 0.1606 (Δ +0%) ✓ |
| mean_lum_34 | [12, 245] · inclusive interval | — | 150.3895 (Δ to band +0) ✓ | 128.5582 (Δ to band +0) ✓ |
| nonblack_frac_34 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_34 | 10 · inclusive interval | — | 23.62923 (Δ +13.63) ✓ | 56.23919 (Δ +46.24) ✓ |
| lum_span_34 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_34 | 0.3287 · rel 1e-08 | — | 0.3287 (Δ +0%) ✓ | 0.3213 (Δ +0%) ✓ |
| mean_lum_35 | [12, 245] · inclusive interval | — | 150.3896 (Δ to band +0) ✓ | 128.5464 (Δ to band +0) ✓ |
| nonblack_frac_35 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_35 | 10 · inclusive interval | — | 23.62885 (Δ +13.63) ✓ | 56.23638 (Δ +46.24) ✓ |
| lum_span_35 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_35 | 0.4887 · rel 1e-08 | — | 0.4887 (Δ +0%) ✓ | 0.4819 (Δ +0%) ✓ |
| mean_lum_36 | [12, 245] · inclusive interval | — | 150.3911 (Δ to band +0) ✓ | 128.5343 (Δ to band +0) ✓ |
| nonblack_frac_36 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_36 | 10 · inclusive interval | — | 23.62659 (Δ +13.63) ✓ | 56.2346 (Δ +46.23) ✓ |
| lum_span_36 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_36 | 0.6487 · rel 1e-08 | — | 0.6487 (Δ +0%) ✓ | 0.6426 (Δ +0%) ✓ |
| lag_36 | 0.8 · rel 0.03 | — | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +3.062e-11%) ✓ |
| gap_36 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_37 | [12, 245] · inclusive interval | — | 148.8595 (Δ to band +0) ✓ | 128.5221 (Δ to band +0) ✓ |
| nonblack_frac_37 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_37 | 10 · inclusive interval | — | 31.02992 (Δ +21.03) ✓ | 56.23251 (Δ +46.23) ✓ |
| lum_span_37 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_37 | 0.8087 · rel 1e-08 | — | 0.8087 (Δ +0%) ✓ | 0.8032 (Δ +0%) ✓ |
| lag_37 | 0.8 · rel 0.03 | — | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +2.367e-11%) ✓ |
| gap_37 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_38 | [12, 245] · inclusive interval | — | 146.3589 (Δ to band +0) ✓ | 128.5106 (Δ to band +0) ✓ |
| nonblack_frac_38 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_38 | 10 · inclusive interval | — | 39.96187 (Δ +29.96) ✓ | 56.23257 (Δ +46.23) ✓ |
| lum_span_38 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_38 | 0.9687 · rel 1e-08 | — | 0.9687 (Δ +0%) ✓ | 0.9639 (Δ +0%) ✓ |
| lag_38 | 0.8 · rel 0.03 | — | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +3.062e-11%) ✓ |
| gap_38 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_39 | [12, 245] · inclusive interval | — | 144.5318 (Δ to band +0) ✓ | 128.4989 (Δ to band +0) ✓ |
| nonblack_frac_39 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_39 | 10 · inclusive interval | — | 45.82599 (Δ +35.83) ✓ | 56.23068 (Δ +46.23) ✓ |
| lum_span_39 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_39 | 1.1287 · rel 1e-08 | — | 1.1287 (Δ +0%) ✓ | 1.1245 (Δ +0%) ✓ |
| lag_39 | 0.8 · rel 0.03 | — | 0.8 (Δ +3.062e-11%) ✓ | 0.8 (Δ +2.367e-11%) ✓ |
| gap_39 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_40 | [12, 245] · inclusive interval | — | 142.6946 (Δ to band +0) ✓ | 128.4873 (Δ to band +0) ✓ |
| nonblack_frac_40 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_40 | 10 · inclusive interval | — | 50.72096 (Δ +40.72) ✓ | 56.2304 (Δ +46.23) ✓ |
| lum_span_40 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_40 | 1.2887 · rel 1e-08 | — | 1.2887 (Δ +0%) ✓ | 1.2852 (Δ +0%) ✓ |
| lag_40 | 0.8 · rel 0.03 | — | 0.8 (Δ -2.489e-11%) ✓ | 0.8 (Δ -3.877e-11%) ✓ |
| gap_40 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_41 | [12, 245] · inclusive interval | — | 140.8501 (Δ to band +0) ✓ | 128.4677 (Δ to band +0) ✓ |
| nonblack_frac_41 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_41 | 10 · inclusive interval | — | 51.9746 (Δ +41.97) ✓ | 56.23658 (Δ +46.24) ✓ |
| lum_span_41 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_41 | 1.4487 · rel 1e-08 | — | 1.4487 (Δ +0%) ✓ | 1.4458 (Δ +0%) ✓ |
| lag_41 | 0.8 · rel 0.03 | — | 0.8 (Δ -2.489e-11%) ✓ | 0.8 (Δ -2.489e-11%) ✓ |
| gap_41 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_42 | [12, 245] · inclusive interval | — | 139.0083 (Δ to band +0) ✓ | 128.4344 (Δ to band +0) ✓ |
| nonblack_frac_42 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_42 | 10 · inclusive interval | — | 51.98663 (Δ +41.99) ✓ | 56.23603 (Δ +46.24) ✓ |
| lum_span_42 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_42 | 1.6087 · rel 1e-08 | — | 1.6087 (Δ +0%) ✓ | 1.6065 (Δ +0%) ✓ |
| lag_42 | 0.8 · rel 0.03 | — | 0.8 (Δ -1.101e-11%) ✓ | 0.8 (Δ -5.265e-11%) ✓ |
| gap_42 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_43 | [12, 245] · inclusive interval | — | 138.0121 (Δ to band +0) ✓ | 128.4411 (Δ to band +0) ✓ |
| nonblack_frac_43 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_43 | 10 · inclusive interval | — | 51.98895 (Δ +41.99) ✓ | 56.2446 (Δ +46.24) ✓ |
| lum_span_43 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_43 | 1.7687 · rel 1e-08 | — | 1.7687 (Δ +0%) ✓ | 1.7671 (Δ +0%) ✓ |
| lag_43 | 0.8 · rel 0.03 | — | 0.8 (Δ -3.877e-11%) ✓ | 0.8 (Δ -3.877e-11%) ✓ |
| gap_43 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_44 | [12, 245] · inclusive interval | — | 138.8352 (Δ to band +0) ✓ | 128.3948 (Δ to band +0) ✓ |
| nonblack_frac_44 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_44 | 10 · inclusive interval | — | 52.01886 (Δ +42.02) ✓ | 56.27165 (Δ +46.27) ✓ |
| lum_span_44 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_44 | 1.9287 · rel 1e-08 | — | 1.9287 (Δ +0%) ✓ | 1.9277 (Δ +0%) ✓ |
| mean_lum_45 | [12, 245] · inclusive interval | — | 139.9418 (Δ to band +0) ✓ | 128.3823 (Δ to band +0) ✓ |
| nonblack_frac_45 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_45 | 10 · inclusive interval | — | 52.01813 (Δ +42.02) ✓ | 56.28459 (Δ +46.28) ✓ |
| lum_span_45 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 152 (Δ to band +0) ✓ |
| sample_time_45 | 2.0887 · rel 1e-08 | — | 2.0887 (Δ +0%) ✓ | 2.0884 (Δ +0%) ✓ |
| mean_lum_46 | [12, 245] · inclusive interval | — | 139.9414 (Δ to band +0) ✓ | 128.4114 (Δ to band +0) ✓ |
| nonblack_frac_46 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_46 | 10 · inclusive interval | — | 52.01814 (Δ +42.02) ✓ | 56.28447 (Δ +46.28) ✓ |
| lum_span_46 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 173 (Δ to band +0) ✓ |
| sample_time_46 | 2.2487 · rel 1e-08 | — | 2.2487 (Δ +0%) ✓ | 2.249 (Δ +0%) ✓ |
| mean_lum_47 | [12, 245] · inclusive interval | — | 139.9439 (Δ to band +0) ✓ | 128.435 (Δ to band +0) ✓ |
| nonblack_frac_47 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_47 | 10 · inclusive interval | — | 52.01749 (Δ +42.02) ✓ | 56.28565 (Δ +46.29) ✓ |
| lum_span_47 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_47 | 2.4087 · rel 1e-08 | — | 2.4087 (Δ +0%) ✓ | 2.4097 (Δ +0%) ✓ |
| mean_lum_48 | [12, 245] · inclusive interval | — | 139.9462 (Δ to band +0) ✓ | 128.4377 (Δ to band +0) ✓ |
| nonblack_frac_48 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_48 | 10 · inclusive interval | — | 52.01688 (Δ +42.02) ✓ | 56.2875 (Δ +46.29) ✓ |
| lum_span_48 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_48 | 2.5687 · rel 1e-08 | — | 2.5687 (Δ +0%) ✓ | 2.5703 (Δ +0%) ✓ |
| contact_48 | True · required | — | True ✓ | True ✓ |
| lag_48 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -1.834e-10%) ✓ | 0.8023361 (Δ -0.3291%) ✓ |
| gap_48 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_49 | [12, 245] · inclusive interval | — | 139.9423 (Δ to band +0) ✓ | 128.4289 (Δ to band +0) ✓ |
| nonblack_frac_49 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_49 | 10 · inclusive interval | — | 52.0179 (Δ +42.02) ✓ | 56.28229 (Δ +46.28) ✓ |
| lum_span_49 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_49 | 2.7287 · rel 1e-08 | — | 2.7287 (Δ +0%) ✓ | 2.731 (Δ +0%) ✓ |
| contact_49 | True · required | — | True ✓ | True ✓ |
| lag_49 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8031471 (Δ -0.2283%) ✓ |
| gap_49 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_50 | [12, 245] · inclusive interval | — | 139.9419 (Δ to band +0) ✓ | 128.4164 (Δ to band +0) ✓ |
| nonblack_frac_50 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_50 | 10 · inclusive interval | — | 52.018 (Δ +42.02) ✓ | 56.28321 (Δ +46.28) ✓ |
| lum_span_50 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_50 | 2.8887 · rel 1e-08 | — | 2.8887 (Δ +0%) ✓ | 2.8916 (Δ +0%) ✓ |
| contact_50 | True · required | — | True ✓ | True ✓ |
| lag_50 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -1.834e-10%) ✓ | 0.8021758 (Δ -0.349%) ✓ |
| gap_50 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_51 | [12, 245] · inclusive interval | — | 139.942 (Δ to band +0) ✓ | 128.4036 (Δ to band +0) ✓ |
| nonblack_frac_51 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_51 | 10 · inclusive interval | — | 52.01803 (Δ +42.02) ✓ | 56.28592 (Δ +46.29) ✓ |
| lum_span_51 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_51 | 3.0487 · rel 1e-08 | — | 3.0487 (Δ +0%) ✓ | 3.0523 (Δ +0%) ✓ |
| contact_51 | True · required | — | True ✓ | True ✓ |
| lag_51 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8133017 (Δ +1.033%) ✓ |
| gap_51 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_52 | [12, 245] · inclusive interval | — | 139.9423 (Δ to band +0) ✓ | 128.3862 (Δ to band +0) ✓ |
| nonblack_frac_52 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_52 | 10 · inclusive interval | — | 52.01797 (Δ +42.02) ✓ | 56.29224 (Δ +46.29) ✓ |
| lum_span_52 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_52 | 3.2087 · rel 1e-08 | — | 3.2087 (Δ +0%) ✓ | 3.2129 (Δ +0%) ✓ |
| contact_52 | True · required | — | True ✓ | True ✓ |
| lag_52 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -4.68e-09%) ✓ | 0.8013981 (Δ -0.4456%) ✓ |
| gap_52 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_53 | [12, 245] · inclusive interval | — | 139.9425 (Δ to band +0) ✓ | 128.3712 (Δ to band +0) ✓ |
| nonblack_frac_53 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_53 | 10 · inclusive interval | — | 52.0178 (Δ +42.02) ✓ | 56.2986 (Δ +46.3) ✓ |
| lum_span_53 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_53 | 3.3687 · rel 1e-08 | — | 3.3687 (Δ +0%) ✓ | 3.3735 (Δ +0%) ✓ |
| contact_53 | True · required | — | True ✓ | True ✓ |
| lag_53 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.804082 (Δ -0.1122%) ✓ |
| gap_53 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_54 | [12, 245] · inclusive interval | — | 139.9452 (Δ to band +0) ✓ | 128.3428 (Δ to band +0) ✓ |
| nonblack_frac_54 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_54 | 10 · inclusive interval | — | 52.01708 (Δ +42.02) ✓ | 56.30389 (Δ +46.3) ✓ |
| lum_span_54 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_54 | 3.5287 · rel 1e-08 | — | 3.5287 (Δ +0%) ✓ | 3.5342 (Δ +0%) ✓ |
| contact_54 | True · required | — | True ✓ | True ✓ |
| lag_54 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -4.869e-10%) ✓ | 0.8024099 (Δ -0.3199%) ✓ |
| gap_54 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_55 | [12, 245] · inclusive interval | — | 139.9451 (Δ to band +0) ✓ | 128.3137 (Δ to band +0) ✓ |
| nonblack_frac_55 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_55 | 10 · inclusive interval | — | 52.01721 (Δ +42.02) ✓ | 56.30264 (Δ +46.3) ✓ |
| lum_span_55 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_55 | 3.6887 · rel 1e-08 | — | 3.6887 (Δ +0%) ✓ | 3.6948 (Δ +0%) ✓ |
| contact_55 | True · required | — | True ✓ | True ✓ |
| lag_55 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8040242 (Δ -0.1194%) ✓ |
| gap_55 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_56 | [12, 245] · inclusive interval | — | 139.9407 (Δ to band +0) ✓ | 128.287 (Δ to band +0) ✓ |
| nonblack_frac_56 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_56 | 10 · inclusive interval | — | 52.01832 (Δ +42.02) ✓ | 56.30706 (Δ +46.31) ✓ |
| lum_span_56 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_56 | 3.8487 · rel 1e-08 | — | 3.8487 (Δ +0%) ✓ | 3.8555 (Δ +0%) ✓ |
| contact_56 | True · required | — | True ✓ | True ✓ |
| lag_56 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8024249 (Δ -0.318%) ✓ |
| gap_56 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_57 | [12, 245] · inclusive interval | — | 139.941 (Δ to band +0) ✓ | 128.2642 (Δ to band +0) ✓ |
| nonblack_frac_57 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_57 | 10 · inclusive interval | — | 52.01829 (Δ +42.02) ✓ | 56.30713 (Δ +46.31) ✓ |
| lum_span_57 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_57 | 4.0087 · rel 1e-08 | — | 4.0087 (Δ +0%) ✓ | 4.0161 (Δ +0%) ✓ |
| contact_57 | True · required | — | True ✓ | True ✓ |
| lag_57 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8021543 (Δ -0.3516%) ✓ |
| gap_57 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_58 | [12, 245] · inclusive interval | — | 139.944 (Δ to band +0) ✓ | 128.2377 (Δ to band +0) ✓ |
| nonblack_frac_58 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_58 | 10 · inclusive interval | — | 52.01745 (Δ +42.02) ✓ | 56.30902 (Δ +46.31) ✓ |
| lum_span_58 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_58 | 4.1847 · rel 1e-08 | — | 4.1847 (Δ +0%) ✓ | 4.1768 (Δ +0%) ✓ |
| contact_58 | True · required | — | True ✓ | True ✓ |
| lag_58 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.386e-10%) ✓ | 0.8023977 (Δ -0.3214%) ✓ |
| gap_58 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_59 | [12, 245] · inclusive interval | — | 139.9444 (Δ to band +0) ✓ | 128.1985 (Δ to band +0) ✓ |
| nonblack_frac_59 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_59 | 10 · inclusive interval | — | 52.01737 (Δ +42.02) ✓ | 56.3093 (Δ +46.31) ✓ |
| lum_span_59 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_59 | 4.3447 · rel 1e-08 | — | 4.3447 (Δ +0%) ✓ | 4.3374 (Δ +0%) ✓ |
| contact_59 | True · required | — | True ✓ | True ✓ |
| lag_59 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -1.866e-09%) ✓ | 0.8041711 (Δ -0.1011%) ✓ |
| gap_59 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_60 | [12, 245] · inclusive interval | — | 139.944 (Δ to band +0) ✓ | 128.1452 (Δ to band +0) ✓ |
| nonblack_frac_60 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_60 | 10 · inclusive interval | — | 52.01747 (Δ +42.02) ✓ | 56.30799 (Δ +46.31) ✓ |
| lum_span_60 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_60 | 4.5047 · rel 1e-08 | — | 4.5047 (Δ +0%) ✓ | 4.4981 (Δ +0%) ✓ |
| contact_60 | True · required | — | True ✓ | True ✓ |
| lag_60 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.11e-10%) ✓ | 0.8022705 (Δ -0.3372%) ✓ |
| gap_60 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_61 | [12, 245] · inclusive interval | — | 139.9431 (Δ to band +0) ✓ | 128.0831 (Δ to band +0) ✓ |
| nonblack_frac_61 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_61 | 10 · inclusive interval | — | 52.01769 (Δ +42.02) ✓ | 56.30899 (Δ +46.31) ✓ |
| lum_span_61 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_61 | 4.6647 · rel 1e-08 | — | 4.6647 (Δ +0%) ✓ | 4.6587 (Δ +0%) ✓ |
| contact_61 | True · required | — | True ✓ | True ✓ |
| lag_61 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -5.145e-10%) ✓ | 0.8097494 (Δ +0.5919%) ✓ |
| gap_61 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_62 | [12, 245] · inclusive interval | — | 139.9421 (Δ to band +0) ✓ | 128.0391 (Δ to band +0) ✓ |
| nonblack_frac_62 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_62 | 10 · inclusive interval | — | 52.01798 (Δ +42.02) ✓ | 56.3104 (Δ +46.31) ✓ |
| lum_span_62 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_62 | 4.8247 · rel 1e-08 | — | 4.8247 (Δ +0%) ✓ | 4.8194 (Δ +0%) ✓ |
| contact_62 | True · required | — | True ✓ | True ✓ |
| lag_62 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8092133 (Δ +0.5253%) ✓ |
| gap_62 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| mean_lum_63 | [12, 245] · inclusive interval | — | 139.9406 (Δ to band +0) ✓ | 128.018 (Δ to band +0) ✓ |
| nonblack_frac_63 | [0.5, 1] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| channel_std_63 | 10 · inclusive interval | — | 52.01834 (Δ +42.02) ✓ | 56.31131 (Δ +46.31) ✓ |
| lum_span_63 | [40, 255] · inclusive interval | — | 119 (Δ to band +0) ✓ | 175 (Δ to band +0) ✓ |
| sample_time_63 | 4.9847 · rel 1e-08 | — | 4.9847 (Δ +0%) ✓ | 4.98 (Δ +0%) ✓ |
| contact_63 | True · required | — | True ✓ | True ✓ |
| lag_63 | 0.804905 · rel 0.03 | — | 0.804905 (Δ -2.662e-10%) ✓ | 0.8022752 (Δ -0.3366%) ✓ |
| gap_63 | [-1, 2] · inclusive interval | — | 1 (Δ to band +0) ✓ | 1 (Δ to band +0) ✓ |
| **Law pass** | | **PASS** | **PASS** | **PASS** |

The Isaac source is a 6.0.1 render trace. Compare command, plate, cube and image luminance at the recorded ticks.

<details>
<summary>Isaac-matched numeric deviations for D1-viz</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| frames[k=10000, frame 0].i | 0 | 0 (0.00%) | 0 (0.00%) | — |
| frames[k=10000, frame 0].t_s | 1 | 0.01666667 (-98.33%) | 1 (+0.00%) | — |
| frames[k=10000, frame 0].cmd_x_m | 0 | 0 (0.00%) | 0 (0.00%) | — |
| frames[k=10000, frame 0].actual_x_m | 0 | 0 (0.00%) | 0 (0.00%) | — |
| frames[k=10000, frame 0].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 0].cube_speed_mps | 7.417368e-06 | 0.000998365 (+13359.83%) | 9.057971e-19 (-100.00%) | — |
| frames[k=10000, frame 0].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 0].backoff_mm | 0 | 0 (0.00%) | 0 (0.00%) | — |
| frames[k=10000, frame 0].mean_lum | 156.1227 | 150.494 (-3.61%) | — | — |
| frames[k=10000, frame 1].i | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| frames[k=10000, frame 1].t_s | 1.233333 | 0.1666667 (-86.49%) | 1.233333 (+0.00%) | — |
| frames[k=10000, frame 1].cmd_x_m | 0.09333333 | 0.06 (-35.71%) | 0.09333333 (+0.00%) | — |
| frames[k=10000, frame 1].actual_x_m | 0.08835535 | 0.05200447 (-41.14%) | 0.08533359 (-3.42%) | — |
| frames[k=10000, frame 1].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 1].cube_speed_mps | 7.683034e-06 | 0.0009552434 (+12333.15%) | -6.814948e-19 (-100.00%) | — |
| frames[k=10000, frame 1].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 1].backoff_mm | 4.977978 | 7.995528 (+60.62%) | 7.999741 (+60.70%) | — |
| frames[k=10000, frame 1].mean_lum | 156.1256 | 149.4073 (-4.30%) | — | — |
| frames[k=10000, frame 2].i | 2 | 2 (+0.00%) | 2 (+0.00%) | — |
| frames[k=10000, frame 2].t_s | 1.45 | 0.3166667 (-78.16%) | 1.45 (+0.00%) | — |
| frames[k=10000, frame 2].cmd_x_m | 0.18 | 0.12 (-33.33%) | 0.18 (+0.00%) | — |
| frames[k=10000, frame 2].actual_x_m | 0.1750221 | 0.112 (-36.01%) | 0.172 (-1.73%) | — |
| frames[k=10000, frame 2].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 2].cube_speed_mps | 1.869927e-06 | 0.0008726313 (+46566.59%) | 1.780356e-14 (-100.00%) | — |
| frames[k=10000, frame 2].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 2].backoff_mm | 4.977949 | 7.999999 (+60.71%) | 8 (+60.71%) | — |
| frames[k=10000, frame 2].mean_lum | 156.1284 | 149.4046 (-4.31%) | — | — |
| frames[k=10000, frame 3].i | 3 | 3 (+0.00%) | 3 (+0.00%) | — |
| frames[k=10000, frame 3].t_s | 1.683333 | 0.4833333 (-71.29%) | 1.683333 (+0.00%) | — |
| frames[k=10000, frame 3].cmd_x_m | 0.2733333 | 0.1866667 (-31.71%) | 0.2733333 (+0.00%) | — |
| frames[k=10000, frame 3].actual_x_m | 0.2683554 | 0.1786667 (-33.42%) | 0.2653333 (-1.13%) | — |
| frames[k=10000, frame 3].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 3].cube_speed_mps | 7.672592e-06 | 0.0007891921 (+10185.86%) | -3.607179e-15 (-100.00%) | — |
| frames[k=10000, frame 3].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 3].backoff_mm | 4.977934 | 8.000001 (+60.71%) | 8 (+60.71%) | — |
| frames[k=10000, frame 3].mean_lum | 156.1285 | 149.4088 (-4.30%) | — | — |
| frames[k=10000, frame 4].i | 4 | 4 (+0.00%) | 4 (+0.00%) | — |
| frames[k=10000, frame 4].t_s | 1.9 | 0.65 (-65.79%) | 1.9 (+0.00%) | — |
| frames[k=10000, frame 4].cmd_x_m | 0.36 | 0.2533333 (-29.63%) | 0.36 (+0.00%) | — |
| frames[k=10000, frame 4].actual_x_m | 0.3550221 | 0.2453333 (-30.90%) | 0.352 (-0.85%) | — |
| frames[k=10000, frame 4].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 4].cube_speed_mps | 1.449414e-05 | 0.0007137312 (+4824.27%) | 1.325919e-14 (-100.00%) | — |
| frames[k=10000, frame 4].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 4].backoff_mm | 4.977927 | 8.000001 (+60.71%) | 8 (+60.71%) | — |
| frames[k=10000, frame 4].mean_lum | 156.1317 | 149.4045 (-4.31%) | — | — |
| frames[k=10000, frame 5].i | 5 | 5 (+0.00%) | 5 (+0.00%) | — |
| frames[k=10000, frame 5].t_s | 2.133333 | 0.8 (-62.50%) | 2.133333 (+0.00%) | — |
| frames[k=10000, frame 5].cmd_x_m | 0.4533333 | 0.3133333 (-30.88%) | 0.4533333 (+0.00%) | — |
| frames[k=10000, frame 5].actual_x_m | 0.4483554 | 0.3053333 (-31.90%) | 0.4453333 (-0.67%) | — |
| frames[k=10000, frame 5].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 5].cube_speed_mps | 2.84303e-06 | 0.0006520057 (+22833.48%) | 5.054551e-13 (-100.00%) | — |
| frames[k=10000, frame 5].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 5].backoff_mm | 4.977927 | 8.000001 (+60.71%) | 8 (+60.71%) | — |
| frames[k=10000, frame 5].mean_lum | 156.1342 | 148.0158 (-5.20%) | — | — |
| frames[k=10000, frame 6].i | 6 | 6 (+0.00%) | 6 (+0.00%) | — |
| frames[k=10000, frame 6].t_s | 2.35 | 0.9666667 (-58.87%) | 2.35 (+0.00%) | — |
| frames[k=10000, frame 6].cmd_x_m | 0.54 | 0.38 (-29.63%) | 0.54 (+0.00%) | — |
| frames[k=10000, frame 6].actual_x_m | 0.5350218 | 0.372 (-30.47%) | 0.532 (-0.56%) | — |
| frames[k=10000, frame 6].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 6].cube_speed_mps | 7.319569e-06 | 0.0005896623 (+7955.97%) | 3.777146e-13 (-100.00%) | — |
| frames[k=10000, frame 6].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 6].backoff_mm | 4.978158 | 8.000001 (+60.70%) | 8 (+60.70%) | — |
| frames[k=10000, frame 6].mean_lum | 156.1361 | 145.4193 (-6.86%) | — | — |
| frames[k=10000, frame 7].i | 7 | 7 (+0.00%) | 7 (+0.00%) | — |
| frames[k=10000, frame 7].t_s | 2.583333 | 1.116667 (-56.77%) | 2.583333 (-0.00%) | — |
| frames[k=10000, frame 7].cmd_x_m | 0.6333333 | 0.44 (-30.53%) | 0.6333333 (+0.00%) | — |
| frames[k=10000, frame 7].actual_x_m | 0.6283551 | 0.432 (-31.25%) | 0.6253333 (-0.48%) | — |
| frames[k=10000, frame 7].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 7].cube_speed_mps | 2.740691e-06 | 0.0005386667 (+19554.41%) | -6.815568e-12 (-100.00%) | — |
| frames[k=10000, frame 7].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 7].backoff_mm | 4.978247 | 8.000001 (+60.70%) | 8 (+60.70%) | — |
| frames[k=10000, frame 7].mean_lum | 156.1343 | 143.7089 (-7.96%) | — | — |
| frames[k=10000, frame 8].i | 8 | 8 (+0.00%) | 8 (+0.00%) | — |
| frames[k=10000, frame 8].t_s | 2.8 | 1.283333 (-54.17%) | 2.8 (+0.00%) | — |
| frames[k=10000, frame 8].cmd_x_m | 0.72 | 0.5066667 (-29.63%) | 0.72 (+0.00%) | — |
| frames[k=10000, frame 8].actual_x_m | 0.7150218 | 0.4986667 (-30.26%) | 0.712 (-0.42%) | — |
| frames[k=10000, frame 8].cube_x_m | 1.000003 | 1 (-0.00%) | 1 (-0.00%) | — |
| frames[k=10000, frame 8].cube_speed_mps | 7.698639e-06 | 0.0004871605 (+6227.88%) | 8.711549e-13 (-100.00%) | — |
| frames[k=10000, frame 8].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 8].backoff_mm | 4.978211 | 8.000001 (+60.70%) | 8 (+60.70%) | — |
| frames[k=10000, frame 8].mean_lum | 156.1213 | 141.7992 (-9.17%) | — | — |
| frames[k=10000, frame 9].i | 9 | 9 (+0.00%) | 9 (+0.00%) | — |
| frames[k=10000, frame 9].t_s | 3.033333 | 1.45 (-52.20%) | 3.033333 (+0.00%) | — |
| frames[k=10000, frame 9].cmd_x_m | 0.8133333 | 0.5733333 (-29.51%) | 0.8133333 (+0.00%) | — |
| frames[k=10000, frame 9].actual_x_m | 0.8065103 | 0.5653333 (-29.90%) | 0.8053333 (-0.15%) | — |
| frames[k=10000, frame 9].cube_x_m | 1.006522 | 1 (-0.65%) | 1 (-0.65%) | — |
| frames[k=10000, frame 9].cube_speed_mps | 0.3390752 | 0.0004405792 (-99.87%) | 3.024184e-12 (-100.00%) | — |
| frames[k=10000, frame 9].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 9].backoff_mm | 6.823064 | 8.000001 (+17.25%) | 8 (+17.25%) | — |
| frames[k=10000, frame 9].mean_lum | 156.102 | 139.8778 (-10.39%) | — | — |
| frames[k=10000, frame 10].i | 10 | 10 (+0.00%) | 10 (+0.00%) | — |
| frames[k=10000, frame 10].t_s | 3.25 | 1.6 (-50.77%) | 3.25 (+0.00%) | — |
| frames[k=10000, frame 10].cmd_x_m | 0.9 | 0.6333333 (-29.63%) | 0.9 (+0.00%) | — |
| frames[k=10000, frame 10].actual_x_m | 0.8944715 | 0.6253333 (-30.09%) | 0.8894148 (-0.57%) | — |
| frames[k=10000, frame 10].cube_x_m | 1.094505 | 1 (-8.63%) | 1.088629 (-0.54%) | — |
| frames[k=10000, frame 10].cube_speed_mps | 0.400036 | 0.0004024767 (-99.90%) | 0.4532432 (+13.30%) | — |
| frames[k=10000, frame 10].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 10].backoff_mm | 5.528474 | 8.000001 (+44.71%) | 10.58518 (+91.47%) | — |
| frames[k=10000, frame 10].mean_lum | 156.1012 | 138.1587 (-11.49%) | — | — |
| frames[k=10000, frame 11].i | 11 | 11 (+0.00%) | 11 (+0.00%) | — |
| frames[k=10000, frame 11].t_s | 3.483333 | 1.766667 (-49.28%) | 3.483333 (+0.00%) | — |
| frames[k=10000, frame 11].cmd_x_m | 0.9933333 | 0.7 (-29.53%) | 0.9933333 (+0.00%) | — |
| frames[k=10000, frame 11].actual_x_m | 0.9878047 | 0.692 (-29.95%) | 0.9853985 (-0.24%) | — |
| frames[k=10000, frame 11].cube_x_m | 1.187839 | 1 (-15.81%) | 1.190042 (+0.19%) | — |
| frames[k=10000, frame 11].cube_speed_mps | 0.4000574 | 0.0003639927 (-99.91%) | 0.3486007 (-12.86%) | — |
| frames[k=10000, frame 11].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 11].backoff_mm | 5.528682 | 8.000001 (+44.70%) | 7.934824 (+43.52%) | — |
| frames[k=10000, frame 11].mean_lum | 156.1021 | 137.0452 (-12.21%) | — | — |
| frames[k=10000, frame 12].i | 12 | 12 (+0.00%) | 12 (+0.00%) | — |
| frames[k=10000, frame 12].t_s | 3.7 | 1.933333 (-47.75%) | 3.7 (+0.00%) | — |
| frames[k=10000, frame 12].cmd_x_m | 1.08 | 0.7666667 (-29.01%) | 1.08 (+0.00%) | — |
| frames[k=10000, frame 12].actual_x_m | 1.074471 | 0.7586667 (-29.39%) | 1.071988 (-0.23%) | — |
| frames[k=10000, frame 12].cube_x_m | 1.274504 | 1 (-21.54%) | 1.269026 (-0.43%) | — |
| frames[k=10000, frame 12].cube_speed_mps | 0.3999215 | 0.0003291885 (-99.92%) | 0.1854665 (-53.62%) | — |
| frames[k=10000, frame 12].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 12].backoff_mm | 5.529122 | 8.000001 (+44.69%) | 8.012066 (+44.91%) | — |
| frames[k=10000, frame 12].mean_lum | 156.1017 | 137.6239 (-11.84%) | — | — |
| frames[k=10000, frame 13].i | 13 | 13 (+0.00%) | 13 (+0.00%) | — |
| frames[k=10000, frame 13].t_s | 3.933333 | 2.083333 (-47.03%) | 3.933333 (+0.00%) | — |
| frames[k=10000, frame 13].cmd_x_m | 1.173333 | 0.8266667 (-29.55%) | 1.173333 (+0.00%) | — |
| frames[k=10000, frame 13].actual_x_m | 1.167804 | 0.8124495 (-30.43%) | 1.165409 (-0.21%) | — |
| frames[k=10000, frame 13].cube_x_m | 1.367838 | 1.007149 (-26.37%) | 1.368019 (+0.01%) | — |
| frames[k=10000, frame 13].cube_speed_mps | 0.3999573 | 0.2693419 (-32.66%) | 0.4600116 (+15.02%) | — |
| frames[k=10000, frame 13].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 13].backoff_mm | 5.528973 | 14.21715 (+157.14%) | 7.924307 (+43.32%) | — |
| frames[k=10000, frame 13].mean_lum | 156.1028 | 139.0387 (-10.93%) | — | — |
| frames[k=10000, frame 14].i | 14 | 14 (+0.00%) | 14 (+0.00%) | — |
| frames[k=10000, frame 14].t_s | 4.15 | 2.25 (-45.78%) | 4.15 (+0.00%) | — |
| frames[k=10000, frame 14].cmd_x_m | 1.26 | 0.8933333 (-29.10%) | 1.26 (+0.00%) | — |
| frames[k=10000, frame 14].actual_x_m | 1.254471 | 0.882126 (-29.68%) | 1.252007 (-0.20%) | — |
| frames[k=10000, frame 14].cube_x_m | 1.454505 | 1.076992 (-25.95%) | 1.463912 (+0.65%) | — |
| frames[k=10000, frame 14].cube_speed_mps | 0.400036 | 0.3963736 (-0.92%) | 0.2341466 (-41.47%) | — |
| frames[k=10000, frame 14].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 14].backoff_mm | 5.528579 | 11.20735 (+102.72%) | 7.993466 (+44.58%) | — |
| frames[k=10000, frame 14].mean_lum | 156.1008 | 139.2187 (-10.81%) | — | — |
| frames[k=10000, frame 15].i | 15 | 15 (+0.00%) | 15 (+0.00%) | — |
| frames[k=10000, frame 15].t_s | 4.383333 | 2.416667 (-44.87%) | 4.383333 (+0.00%) | — |
| frames[k=10000, frame 15].cmd_x_m | 1.353333 | 0.96 (-29.06%) | 1.353333 (+0.00%) | — |
| frames[k=10000, frame 15].actual_x_m | 1.347805 | 0.9484469 (-29.63%) | 1.345316 (-0.18%) | — |
| frames[k=10000, frame 15].cube_x_m | 1.547839 | 1.14348 (-26.12%) | 1.558759 (+0.71%) | — |
| frames[k=10000, frame 15].cube_speed_mps | 0.4000646 | 0.4017046 (+0.41%) | 0.2494494 (-37.65%) | — |
| frames[k=10000, frame 15].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 15].backoff_mm | 5.52831 | 11.55308 (+108.98%) | 8.01709 (+45.02%) | — |
| frames[k=10000, frame 15].mean_lum | 156.1002 | 139.174 (-10.84%) | — | — |
| frames[k=10000, frame 16].i | 16 | 16 (+0.00%) | 16 (+0.00%) | — |
| frames[k=10000, frame 16].t_s | 4.6 | 2.566667 (-44.20%) | 4.6 (+0.00%) | — |
| frames[k=10000, frame 16].cmd_x_m | 1.44 | 1.02 (-29.17%) | 1.44 (+0.00%) | — |
| frames[k=10000, frame 16].actual_x_m | 1.434471 | 1.008455 (-29.70%) | 1.431989 (-0.17%) | — |
| frames[k=10000, frame 16].cube_x_m | 1.634504 | 1.203637 (-26.36%) | 1.627753 (-0.41%) | — |
| frames[k=10000, frame 16].cube_speed_mps | 0.399943 | 0.4009544 (+0.25%) | 0.06203817 (-84.49%) | — |
| frames[k=10000, frame 16].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 16].backoff_mm | 5.529346 | 11.54544 (+108.80%) | 8.010656 (+44.88%) | — |
| frames[k=10000, frame 16].mean_lum | 156.1014 | 139.1617 (-10.85%) | — | — |
| frames[k=10000, frame 17].i | 17 | 17 (+0.00%) | 17 (+0.00%) | — |
| frames[k=10000, frame 17].t_s | 4.833333 | 2.733333 (-43.45%) | 4.833333 (+0.00%) | — |
| frames[k=10000, frame 17].cmd_x_m | 1.533333 | 1.086667 (-29.13%) | 1.533333 (+0.00%) | — |
| frames[k=10000, frame 17].actual_x_m | 1.527804 | 1.075122 (-29.63%) | 1.523211 (-0.30%) | — |
| frames[k=10000, frame 17].cube_x_m | 1.727838 | 1.270471 (-26.47%) | 1.720161 (-0.44%) | — |
| frames[k=10000, frame 17].cube_speed_mps | 0.3999358 | 0.4009984 (+0.27%) | 0.3653968 (-8.64%) | — |
| frames[k=10000, frame 17].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 17].backoff_mm | 5.529078 | 11.54491 (+108.80%) | 10.12185 (+83.07%) | — |
| frames[k=10000, frame 17].mean_lum | 156.0997 | 139.1468 (-10.86%) | — | — |
| frames[k=10000, frame 18].i | 18 | 18 (+0.00%) | 18 (+0.00%) | — |
| frames[k=10000, frame 18].t_s | 5.05 | 2.883333 (-42.90%) | 5.05 (+0.00%) | — |
| frames[k=10000, frame 18].cmd_x_m | 1.62 | 1.146667 (-29.22%) | 1.62 (+0.00%) | — |
| frames[k=10000, frame 18].actual_x_m | 1.614471 | 1.135122 (-29.69%) | 1.612085 (-0.15%) | — |
| frames[k=10000, frame 18].cube_x_m | 1.814505 | 1.330621 (-26.67%) | 1.817755 (+0.18%) | — |
| frames[k=10000, frame 18].cube_speed_mps | 0.4000503 | 0.4009992 (+0.24%) | 0.4133904 (+3.33%) | — |
| frames[k=10000, frame 18].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 18].backoff_mm | 5.528684 | 11.54502 (+108.82%) | 7.915154 (+43.17%) | — |
| frames[k=10000, frame 18].mean_lum | 156.0994 | 139.1433 (-10.86%) | — | — |
| frames[k=10000, frame 19].i | 19 | 19 (+0.00%) | 19 (+0.00%) | — |
| frames[k=10000, frame 19].t_s | 5.283333 | 3.05 (-42.27%) | 5.283333 (+0.00%) | — |
| frames[k=10000, frame 19].cmd_x_m | 1.713333 | 1.213333 (-29.18%) | 1.713333 (+0.00%) | — |
| frames[k=10000, frame 19].actual_x_m | 1.707805 | 1.201788 (-29.63%) | 1.705321 (-0.15%) | — |
| frames[k=10000, frame 19].cube_x_m | 1.907839 | 1.397454 (-26.75%) | 1.900345 (-0.39%) | — |
| frames[k=10000, frame 19].cube_speed_mps | 0.4000646 | 0.400999 (+0.23%) | 0.07158018 (-82.11%) | — |
| frames[k=10000, frame 19].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 19].backoff_mm | 5.528296 | 11.54501 (+108.83%) | 8.012581 (+44.94%) | — |
| frames[k=10000, frame 19].mean_lum | 156.0995 | 139.1415 (-10.86%) | — | — |
| frames[k=10000, frame 20].i | 20 | 20 (+0.00%) | 20 (+0.00%) | — |
| frames[k=10000, frame 20].t_s | 5.5 | 3.216667 (-41.52%) | 5.5 (+0.00%) | — |
| frames[k=10000, frame 20].cmd_x_m | 1.8 | 1.28 (-28.89%) | 1.8 (+0.00%) | — |
| frames[k=10000, frame 20].actual_x_m | 1.794471 | 1.268455 (-29.31%) | 1.790457 (-0.22%) | — |
| frames[k=10000, frame 20].cube_x_m | 1.994504 | 1.464287 (-26.58%) | 1.992791 (-0.09%) | — |
| frames[k=10000, frame 20].cube_speed_mps | 0.3999644 | 0.400999 (+0.26%) | 0.6929824 (+73.26%) | — |
| frames[k=10000, frame 20].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 20].backoff_mm | 5.528855 | 11.54502 (+108.81%) | 9.542871 (+72.60%) | — |
| frames[k=10000, frame 20].mean_lum | 156.0989 | 139.1347 (-10.87%) | — | — |
| frames[k=10000, frame 21].i | 21 | 21 (+0.00%) | 21 (+0.00%) | — |
| frames[k=10000, frame 21].t_s | 5.733333 | 3.366667 (-41.28%) | 5.733333 (+0.00%) | — |
| frames[k=10000, frame 21].cmd_x_m | 1.893333 | 1.34 (-29.23%) | 1.893333 (+0.00%) | — |
| frames[k=10000, frame 21].actual_x_m | 1.887804 | 1.328455 (-29.63%) | 1.885352 (-0.13%) | — |
| frames[k=10000, frame 21].cube_x_m | 2.087837 | 1.524437 (-26.98%) | 2.087098 (-0.04%) | — |
| frames[k=10000, frame 21].cube_speed_mps | 0.399943 | 0.400999 (+0.26%) | 0.3688354 (-7.78%) | — |
| frames[k=10000, frame 21].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 21].backoff_mm | 5.529302 | 11.54502 (+108.80%) | 7.981537 (+44.35%) | — |
| frames[k=10000, frame 21].mean_lum | 156.0978 | 139.123 (-10.87%) | — | — |
| frames[k=10000, frame 22].i | 22 | 22 (+0.00%) | 22 (+0.00%) | — |
| frames[k=10000, frame 22].t_s | 5.95 | 3.533333 (-40.62%) | 5.95 (+0.00%) | — |
| frames[k=10000, frame 22].cmd_x_m | 1.98 | 1.406667 (-28.96%) | 1.98 (+0.00%) | — |
| frames[k=10000, frame 22].actual_x_m | 1.974472 | 1.395122 (-29.34%) | 1.970076 (-0.22%) | — |
| frames[k=10000, frame 22].cube_x_m | 2.174505 | 1.59127 (-26.82%) | 2.171887 (-0.12%) | — |
| frames[k=10000, frame 22].cube_speed_mps | 0.4000574 | 0.400999 (+0.24%) | 0.6310449 (+57.74%) | — |
| frames[k=10000, frame 22].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 22].backoff_mm | 5.528431 | 11.54502 (+108.83%) | 9.924086 (+79.51%) | — |
| frames[k=10000, frame 22].mean_lum | 156.0973 | 139.1122 (-10.88%) | — | — |
| frames[k=10000, frame 23].i | 23 | 23 (+0.00%) | 23 (+0.00%) | — |
| frames[k=10000, frame 23].t_s | 6.183333 | 3.7 (-40.16%) | 6.183333 (+0.00%) | — |
| frames[k=10000, frame 23].cmd_x_m | 2 | 1.473333 (-26.33%) | 2 (+0.00%) | — |
| frames[k=10000, frame 23].actual_x_m | 2 | 1.461788 (-26.91%) | 2.000002 (+0.00%) | — |
| frames[k=10000, frame 23].cube_x_m | 2.20583 | 1.658103 (-24.83%) | 2.2083 (+0.11%) | — |
| frames[k=10000, frame 23].cube_speed_mps | 1.443302e-05 | 0.400999 (+2778245.39%) | -0.0004198591 (-3009.02%) | — |
| frames[k=10000, frame 23].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 23].backoff_mm | 0.0003576279 | 11.54502 (+3228122.21%) | -0.001560759 (-536.42%) | — |
| frames[k=10000, frame 23].mean_lum | 156.0987 | 139.1146 (-10.88%) | — | — |
| frames[k=10000, frame 24].i | 24 | 24 (+0.00%) | 24 (+0.00%) | — |
| frames[k=10000, frame 24].t_s | 6.4 | 3.85 (-39.84%) | 6.4 (+0.00%) | — |
| frames[k=10000, frame 24].cmd_x_m | 2 | 1.533333 (-23.33%) | 2 (+0.00%) | — |
| frames[k=10000, frame 24].actual_x_m | 2 | 1.521788 (-23.91%) | 2 (+0.00%) | — |
| frames[k=10000, frame 24].cube_x_m | 2.205829 | 1.718253 (-22.10%) | 2.208278 (+0.11%) | — |
| frames[k=10000, frame 24].cube_speed_mps | 1.445296e-05 | 0.400999 (+2774411.47%) | -1.2264e-05 (-184.85%) | — |
| frames[k=10000, frame 24].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 24].backoff_mm | 0.0003576279 | 11.54502 (+3228122.66%) | -1.862119e-07 (-100.05%) | — |
| frames[k=10000, frame 24].mean_lum | 156.0991 | 139.0985 (-10.89%) | — | — |
| frames[k=10000, frame 25].i | 25 | 25 (+0.00%) | 25 (+0.00%) | — |
| frames[k=10000, frame 25].t_s | 6.633333 | 4.016667 (-39.45%) | 6.633333 (+0.00%) | — |
| frames[k=10000, frame 25].cmd_x_m | 2 | 1.6 (-20.00%) | 2 (+0.00%) | — |
| frames[k=10000, frame 25].actual_x_m | 2 | 1.588455 (-20.58%) | 2 (+0.00%) | — |
| frames[k=10000, frame 25].cube_x_m | 2.205829 | 1.785086 (-19.07%) | 2.208278 (+0.11%) | — |
| frames[k=10000, frame 25].cube_speed_mps | 1.444371e-05 | 0.400999 (+2776188.78%) | -2.879195e-07 (-101.99%) | — |
| frames[k=10000, frame 25].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 25].backoff_mm | 0.0003576279 | 11.54503 (+3228123.11%) | -6.217249e-12 (-100.00%) | — |
| frames[k=10000, frame 25].mean_lum | 156.0984 | 139.0949 (-10.89%) | — | — |
| frames[k=10000, frame 26].i | 26 | 26 (+0.00%) | 26 (+0.00%) | — |
| frames[k=10000, frame 26].t_s | 6.85 | 4.183333 (-38.93%) | 6.85 (+0.00%) | — |
| frames[k=10000, frame 26].cmd_x_m | 2 | 1.666667 (-16.67%) | 2 (+0.00%) | — |
| frames[k=10000, frame 26].actual_x_m | 2 | 1.655122 (-17.24%) | 2 (+0.00%) | — |
| frames[k=10000, frame 26].cube_x_m | 2.205829 | 1.851919 (-16.04%) | 2.208277 (+0.11%) | — |
| frames[k=10000, frame 26].cube_speed_mps | 1.447056e-05 | 0.400999 (+2771037.49%) | -8.846778e-09 (-100.06%) | — |
| frames[k=10000, frame 26].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 26].backoff_mm | 0.0003576279 | 11.54503 (+3228123.53%) | 0 (-100.00%) | — |
| frames[k=10000, frame 26].mean_lum | 156.0983 | 139.0847 (-10.90%) | — | — |
| frames[k=10000, frame 27].i | 27 | 27 (+0.00%) | 27 (+0.00%) | — |
| frames[k=10000, frame 27].t_s | 7.083333 | 4.333333 (-38.82%) | 7.083333 (+0.00%) | — |
| frames[k=10000, frame 27].cmd_x_m | 2 | 1.726667 (-13.67%) | 2 (+0.00%) | — |
| frames[k=10000, frame 27].actual_x_m | 2 | 1.715122 (-14.24%) | 2 (+0.00%) | — |
| frames[k=10000, frame 27].cube_x_m | 2.205829 | 1.912069 (-13.32%) | 2.208277 (+0.11%) | — |
| frames[k=10000, frame 27].cube_speed_mps | 1.444589e-05 | 0.400999 (+2775768.45%) | -2.079538e-10 (-100.00%) | — |
| frames[k=10000, frame 27].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 27].backoff_mm | 0.0003576279 | 11.54503 (+3228123.87%) | 0 (-100.00%) | — |
| frames[k=10000, frame 27].mean_lum | 156.0991 | 139.0869 (-10.90%) | — | — |
| frames[k=10000, frame 28].i | 28 | 28 (+0.00%) | 28 (+0.00%) | — |
| frames[k=10000, frame 28].t_s | 7.3 | 4.5 (-38.36%) | 7.3 (+0.00%) | — |
| frames[k=10000, frame 28].cmd_x_m | 2 | 1.793333 (-10.33%) | 2 (+0.00%) | — |
| frames[k=10000, frame 28].actual_x_m | 2 | 1.781788 (-10.91%) | 2 (+0.00%) | — |
| frames[k=10000, frame 28].cube_x_m | 2.205829 | 1.978902 (-10.29%) | 2.208277 (+0.11%) | — |
| frames[k=10000, frame 28].cube_speed_mps | 1.437127e-05 | 0.400999 (+2790182.22%) | -6.389844e-12 (-100.00%) | — |
| frames[k=10000, frame 28].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 28].backoff_mm | 0.0003576279 | 11.54503 (+3228124.22%) | 0 (-100.00%) | — |
| frames[k=10000, frame 28].mean_lum | 156.0979 | 139.0714 (-10.91%) | — | — |
| frames[k=10000, frame 29].i | 29 | 29 (+0.00%) | 29 (+0.00%) | — |
| frames[k=10000, frame 29].t_s | 7.533333 | 4.666667 (-38.05%) | 7.533333 (+0.00%) | — |
| frames[k=10000, frame 29].cmd_x_m | 2 | 1.86 (-7.00%) | 2 (+0.00%) | — |
| frames[k=10000, frame 29].actual_x_m | 2 | 1.848455 (-7.58%) | 2 (+0.00%) | — |
| frames[k=10000, frame 29].cube_x_m | 2.205829 | 2.045736 (-7.26%) | 2.208277 (+0.11%) | — |
| frames[k=10000, frame 29].cube_speed_mps | 1.492006e-05 | 0.400999 (+2687550.89%) | 4.345885e-10 (-100.00%) | — |
| frames[k=10000, frame 29].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 29].backoff_mm | 0.0003576279 | 11.54503 (+3228124.54%) | 0 (-100.00%) | — |
| frames[k=10000, frame 29].mean_lum | 156.0982 | 139.065 (-10.91%) | — | — |
| frames[k=10000, frame 30].i | 30 | 30 (+0.00%) | 30 (+0.00%) | — |
| frames[k=10000, frame 30].t_s | 7.75 | 4.816667 (-37.85%) | 7.75 (+0.00%) | — |
| frames[k=10000, frame 30].cmd_x_m | 2 | 1.92 (-4.00%) | 2 (+0.00%) | — |
| frames[k=10000, frame 30].actual_x_m | 2 | 1.908455 (-4.58%) | 2 (+0.00%) | — |
| frames[k=10000, frame 30].cube_x_m | 2.20583 | 2.105885 (-4.53%) | 2.208277 (+0.11%) | — |
| frames[k=10000, frame 30].cube_speed_mps | 1.446641e-05 | 0.400999 (+2771831.03%) | 1.967191e-10 (-100.00%) | — |
| frames[k=10000, frame 30].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 30].backoff_mm | 0.0003576279 | 11.54503 (+3228124.80%) | 0 (-100.00%) | — |
| frames[k=10000, frame 30].mean_lum | 156.0982 | 139.0609 (-10.91%) | — | — |
| frames[k=10000, frame 31].i | 31 | 31 (+0.00%) | 31 (+0.00%) | — |
| frames[k=10000, frame 31].t_s | 7.983333 | 4.983333 (-37.58%) | 7.983333 (+0.00%) | — |
| frames[k=10000, frame 31].cmd_x_m | 2 | 1.986667 (-0.67%) | 2 (+0.00%) | — |
| frames[k=10000, frame 31].actual_x_m | 2 | 1.975122 (-1.24%) | 2 (+0.00%) | — |
| frames[k=10000, frame 31].cube_x_m | 2.20583 | 2.172719 (-1.50%) | 2.208277 (+0.11%) | — |
| frames[k=10000, frame 31].cube_speed_mps | 1.433663e-05 | 0.400999 (+2796924.57%) | 1.665811e-10 (-100.00%) | — |
| frames[k=10000, frame 31].k | 10000 | 10000 (+0.00%) | 10000 (+0.00%) | — |
| frames[k=10000, frame 31].backoff_mm | 0.0003576279 | 11.54503 (+3228125.06%) | 0 (-100.00%) | — |
| frames[k=10000, frame 31].mean_lum | 156.0973 | 139.0574 (-10.92%) | — | — |
| frames[k=1e+06, frame 0].i | 0 | 0 (0.00%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 0].step | 60 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 0].t_s | 1 | 0.01666667 (-98.33%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 0].cmd_x_m | 0 | 0 (0.00%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 0].actual_x_m | 0 | 0 (0.00%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 0].back_off_mm | 0 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 0].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 0].cube_speed_mps | 7.417368e-06 | 0.000998365 (+13359.83%) | — | MuJoCo unstable / diverged (raw 9.057971e-19) |
| frames[k=1e+06, frame 0].frame_mean_pixel | 156.0849 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 0].frame_mean_luminance | 156.1228 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 0].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 0].backoff_mm | 0 | 0 (0.00%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 0].mean_lum | 156.1228 | 150.494 (-3.61%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 1].i | 1 | 1 (+0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 1].step | 74 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 1].t_s | 1.233333 | 0.1666667 (-86.49%) | — | MuJoCo unstable / diverged (raw 1.233333) |
| frames[k=1e+06, frame 1].cmd_x_m | 0.09333333 | 0.06 (-35.71%) | — | MuJoCo unstable / diverged (raw 0.09333333) |
| frames[k=1e+06, frame 1].actual_x_m | 0.09333266 | 0.0592 (-36.57%) | — | MuJoCo unstable / diverged (raw -164.0032) |
| frames[k=1e+06, frame 1].back_off_mm | 0.0006776055 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 1].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 1].cube_speed_mps | 7.683034e-06 | 0.0009552434 (+12333.15%) | — | MuJoCo unstable / diverged (raw -5.304166e-15) |
| frames[k=1e+06, frame 1].frame_mean_pixel | 156.0876 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 1].frame_mean_luminance | 156.1267 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 1].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 1].backoff_mm | 0.0006776055 | 0.8000003 (+117962.85%) | — | MuJoCo unstable / diverged (raw 164096.5) |
| frames[k=1e+06, frame 1].mean_lum | 156.1267 | 150.3576 (-3.70%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 2].i | 2 | 2 (+0.00%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 2].step | 87 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 2].t_s | 1.45 | 0.3166667 (-78.16%) | — | MuJoCo unstable / diverged (raw 1.45) |
| frames[k=1e+06, frame 2].cmd_x_m | 0.18 | 0.12 (-33.33%) | — | MuJoCo unstable / diverged (raw 0.18) |
| frames[k=1e+06, frame 2].actual_x_m | 0.1799994 | 0.1192 (-33.78%) | — | MuJoCo unstable / diverged (raw -8.119591) |
| frames[k=1e+06, frame 2].back_off_mm | 0.0006484985 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 2].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 2].cube_speed_mps | 1.869927e-06 | 0.0008726313 (+46566.59%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 2].frame_mean_pixel | 156.0897 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 2].frame_mean_luminance | 156.1287 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 2].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 2].backoff_mm | 0.0006484985 | 0.8000003 (+123261.93%) | — | MuJoCo unstable / diverged (raw 8299.591) |
| frames[k=1e+06, frame 2].mean_lum | 156.1287 | 150.357 (-3.70%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 3].i | 3 | 3 (+0.00%) | — | MuJoCo unstable / diverged (raw 3) |
| frames[k=1e+06, frame 3].step | 101 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 3].t_s | 1.683333 | 0.4833333 (-71.29%) | — | MuJoCo unstable / diverged (raw 1.683333) |
| frames[k=1e+06, frame 3].cmd_x_m | 0.2733333 | 0.1866667 (-31.71%) | — | MuJoCo unstable / diverged (raw 0.2733333) |
| frames[k=1e+06, frame 3].actual_x_m | 0.2733327 | 0.1858667 (-32.00%) | — | MuJoCo unstable / diverged (raw -12.69677) |
| frames[k=1e+06, frame 3].back_off_mm | 0.0006779035 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 3].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 3].cube_speed_mps | 7.672592e-06 | 0.0007891921 (+10185.86%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 3].frame_mean_pixel | 156.09 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 3].frame_mean_luminance | 156.1277 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 3].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 3].backoff_mm | 0.0006779035 | 0.8000003 (+117910.94%) | — | MuJoCo unstable / diverged (raw 12970.1) |
| frames[k=1e+06, frame 3].mean_lum | 156.1277 | 150.3571 (-3.70%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 4].i | 4 | 4 (+0.00%) | — | MuJoCo unstable / diverged (raw 4) |
| frames[k=1e+06, frame 4].step | 114 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 4].t_s | 1.9 | 0.65 (-65.79%) | — | MuJoCo unstable / diverged (raw 1.9) |
| frames[k=1e+06, frame 4].cmd_x_m | 0.36 | 0.2533333 (-29.63%) | — | MuJoCo unstable / diverged (raw 0.36) |
| frames[k=1e+06, frame 4].actual_x_m | 0.3599993 | 0.2525333 (-29.85%) | — | MuJoCo unstable / diverged (raw 2.858684) |
| frames[k=1e+06, frame 4].back_off_mm | 0.0006711483 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 4].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 4].cube_speed_mps | 1.449414e-05 | 0.0007137312 (+4824.27%) | — | MuJoCo unstable / diverged (raw -3.58886e-15) |
| frames[k=1e+06, frame 4].frame_mean_pixel | 156.0921 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 4].frame_mean_luminance | 156.1309 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 4].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 4].backoff_mm | 0.0006711483 | 0.8000003 (+119098.74%) | — | MuJoCo unstable / diverged (raw -2498.684) |
| frames[k=1e+06, frame 4].mean_lum | 156.1309 | 150.3579 (-3.70%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 5].i | 5 | 5 (+0.00%) | — | MuJoCo unstable / diverged (raw 5) |
| frames[k=1e+06, frame 5].step | 128 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 5].t_s | 2.133333 | 0.8 (-62.50%) | — | MuJoCo unstable / diverged (raw 2.133333) |
| frames[k=1e+06, frame 5].cmd_x_m | 0.4533333 | 0.3133333 (-30.88%) | — | MuJoCo unstable / diverged (raw 0.4533333) |
| frames[k=1e+06, frame 5].actual_x_m | 0.4533327 | 0.3125333 (-31.06%) | — | MuJoCo unstable / diverged (raw 3.613808) |
| frames[k=1e+06, frame 5].back_off_mm | 0.0006707509 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 5].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 5].cube_speed_mps | 2.84303e-06 | 0.0006520057 (+22833.48%) | — | MuJoCo unstable / diverged (raw -3.58886e-15) |
| frames[k=1e+06, frame 5].frame_mean_pixel | 156.0967 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 5].frame_mean_luminance | 156.1351 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 5].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 5].backoff_mm | 0.0006707509 | 0.8000003 (+119169.35%) | — | MuJoCo unstable / diverged (raw -3160.475) |
| frames[k=1e+06, frame 5].mean_lum | 156.1351 | 148.9647 (-4.59%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 6].i | 6 | 6 (+0.00%) | — | MuJoCo unstable / diverged (raw 6) |
| frames[k=1e+06, frame 6].step | 141 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 6].t_s | 2.35 | 0.9666667 (-58.87%) | — | MuJoCo unstable / diverged (raw 2.35) |
| frames[k=1e+06, frame 6].cmd_x_m | 0.54 | 0.38 (-29.63%) | — | MuJoCo unstable / diverged (raw 0.54) |
| frames[k=1e+06, frame 6].actual_x_m | 0.5399993 | 0.3792 (-29.78%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 6].back_off_mm | 0.0006937981 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 6].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 6].cube_speed_mps | 7.319569e-06 | 0.0005896623 (+7955.97%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 6].frame_mean_pixel | 156.0975 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 6].frame_mean_luminance | 156.1365 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 6].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 6].backoff_mm | 0.0006937981 | 0.8000003 (+115207.37%) | — | MuJoCo unstable / diverged (raw 540) |
| frames[k=1e+06, frame 6].mean_lum | 156.1365 | 146.3734 (-6.25%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 7].i | 7 | 7 (+0.00%) | — | MuJoCo unstable / diverged (raw 7) |
| frames[k=1e+06, frame 7].step | 155 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 7].t_s | 2.583333 | 1.116667 (-56.77%) | — | MuJoCo unstable / diverged (raw 2.583333) |
| frames[k=1e+06, frame 7].cmd_x_m | 0.6333333 | 0.44 (-30.53%) | — | MuJoCo unstable / diverged (raw 0.6333333) |
| frames[k=1e+06, frame 7].actual_x_m | 0.6333327 | 0.4392 (-30.65%) | — | MuJoCo unstable / diverged (raw -30.35159) |
| frames[k=1e+06, frame 7].back_off_mm | 0.0006635984 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 7].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 7].cube_speed_mps | 2.740691e-06 | 0.0005386667 (+19554.41%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 7].frame_mean_pixel | 156.0962 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 7].frame_mean_luminance | 156.1336 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 7].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 7].backoff_mm | 0.0006635984 | 0.8000003 (+120454.89%) | — | MuJoCo unstable / diverged (raw 30984.92) |
| frames[k=1e+06, frame 7].mean_lum | 156.1336 | 144.6576 (-7.35%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 8].i | 8 | 8 (+0.00%) | — | MuJoCo unstable / diverged (raw 8) |
| frames[k=1e+06, frame 8].step | 168 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 8].t_s | 2.8 | 1.283333 (-54.17%) | — | MuJoCo unstable / diverged (raw 2.8) |
| frames[k=1e+06, frame 8].cmd_x_m | 0.72 | 0.5066667 (-29.63%) | — | MuJoCo unstable / diverged (raw 0.72) |
| frames[k=1e+06, frame 8].actual_x_m | 0.7199993 | 0.5058667 (-29.74%) | — | MuJoCo unstable / diverged (raw 247.638) |
| frames[k=1e+06, frame 8].back_off_mm | 0.0006866455 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 8].cube_x_m | 1.000003 | 1 (-0.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 8].cube_speed_mps | 7.698639e-06 | 0.0004871605 (+6227.88%) | — | MuJoCo unstable / diverged (raw -8.022464e-15) |
| frames[k=1e+06, frame 8].frame_mean_pixel | 156.0872 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 8].frame_mean_luminance | 156.1198 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 8].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 8].backoff_mm | 0.0006866455 | 0.8000003 (+116408.49%) | — | MuJoCo unstable / diverged (raw -246918) |
| frames[k=1e+06, frame 8].mean_lum | 156.1198 | 142.751 (-8.56%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 9].i | 9 | 9 (+0.00%) | — | MuJoCo unstable / diverged (raw 9) |
| frames[k=1e+06, frame 9].step | 182 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 9].t_s | 3.033333 | 1.45 (-52.20%) | — | MuJoCo unstable / diverged (raw 3.033333) |
| frames[k=1e+06, frame 9].cmd_x_m | 0.8133333 | 0.5733333 (-29.51%) | — | MuJoCo unstable / diverged (raw 0.8133333) |
| frames[k=1e+06, frame 9].actual_x_m | 0.8133082 | 0.5725333 (-29.60%) | — | MuJoCo unstable / diverged (raw 13706.1) |
| frames[k=1e+06, frame 9].back_off_mm | 0.02509435 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 9].cube_x_m | 1.013229 | 1 (-1.31%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 9].cube_speed_mps | 0.3681582 | 0.0004405792 (-99.88%) | — | MuJoCo unstable / diverged (raw -2.340396e-15) |
| frames[k=1e+06, frame 9].frame_mean_pixel | 156.0799 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 9].frame_mean_luminance | 156.1049 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 9].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 9].backoff_mm | 0.02509435 | 0.8000003 (+3087.97%) | — | MuJoCo unstable / diverged (raw -1.370529e+07) |
| frames[k=1e+06, frame 9].mean_lum | 156.1049 | 140.8314 (-9.78%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 10].i | 10 | 10 (+0.00%) | — | MuJoCo unstable / diverged (raw 10) |
| frames[k=1e+06, frame 10].step | 195 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 10].t_s | 3.25 | 1.6 (-50.77%) | — | MuJoCo unstable / diverged (raw 3.25) |
| frames[k=1e+06, frame 10].cmd_x_m | 0.9 | 0.6333333 (-29.63%) | — | MuJoCo unstable / diverged (raw 0.9) |
| frames[k=1e+06, frame 10].actual_x_m | 0.9000112 | 0.6325333 (-29.72%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 10].back_off_mm | 0.01118183 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 10].cube_x_m | 1.100639 | 1 (-9.14%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 10].cube_speed_mps | 0.4436895 | 0.0004024767 (-99.91%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 10].frame_mean_pixel | 156.0785 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 10].frame_mean_luminance | 156.1028 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 10].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 10].backoff_mm | 0.01118183 | 0.8000003 (+7054.47%) | — | MuJoCo unstable / diverged (raw 900) |
| frames[k=1e+06, frame 10].mean_lum | 156.1028 | 139.1077 (-10.89%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 11].i | 11 | 11 (+0.00%) | — | MuJoCo unstable / diverged (raw 11) |
| frames[k=1e+06, frame 11].step | 209 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 11].t_s | 3.483333 | 1.766667 (-49.28%) | — | MuJoCo unstable / diverged (raw 3.483333) |
| frames[k=1e+06, frame 11].cmd_x_m | 0.9933333 | 0.7 (-29.53%) | — | MuJoCo unstable / diverged (raw 0.9933333) |
| frames[k=1e+06, frame 11].actual_x_m | 0.9933474 | 0.6992 (-29.61%) | — | MuJoCo unstable / diverged (raw -48.00641) |
| frames[k=1e+06, frame 11].back_off_mm | 0.01407305 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 11].cube_x_m | 1.194197 | 1 (-16.26%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 11].cube_speed_mps | 0.4595508 | 0.0003639927 (-99.92%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 11].frame_mean_pixel | 156.0793 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 11].frame_mean_luminance | 156.1032 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 11].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 11].backoff_mm | 0.01407305 | 0.8000003 (+5584.62%) | — | MuJoCo unstable / diverged (raw 48999.74) |
| frames[k=1e+06, frame 11].mean_lum | 156.1032 | 137.9984 (-11.60%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 12].i | 12 | 12 (+0.00%) | — | MuJoCo unstable / diverged (raw 12) |
| frames[k=1e+06, frame 12].step | 222 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 12].t_s | 3.7 | 1.933333 (-47.75%) | — | MuJoCo unstable / diverged (raw 3.7) |
| frames[k=1e+06, frame 12].cmd_x_m | 1.08 | 0.7666667 (-29.01%) | — | MuJoCo unstable / diverged (raw 1.08) |
| frames[k=1e+06, frame 12].actual_x_m | 1.079969 | 0.7658667 (-29.08%) | — | MuJoCo unstable / diverged (raw 375.1352) |
| frames[k=1e+06, frame 12].back_off_mm | 0.0309515 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 12].cube_x_m | 1.279885 | 1 (-21.87%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 12].cube_speed_mps | 0.3441193 | 0.0003291885 (-99.90%) | — | MuJoCo unstable / diverged (raw -8.022464e-15) |
| frames[k=1e+06, frame 12].frame_mean_pixel | 156.0793 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 12].frame_mean_luminance | 156.1019 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 12].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 12].backoff_mm | 0.0309515 | 0.8000003 (+2484.69%) | — | MuJoCo unstable / diverged (raw -374055.2) |
| frames[k=1e+06, frame 12].mean_lum | 156.1019 | 138.5981 (-11.21%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 13].i | 13 | 13 (+0.00%) | — | MuJoCo unstable / diverged (raw 13) |
| frames[k=1e+06, frame 13].step | 236 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 13].t_s | 3.933333 | 2.083333 (-47.03%) | — | MuJoCo unstable / diverged (raw 3.933333) |
| frames[k=1e+06, frame 13].cmd_x_m | 1.173333 | 0.8266667 (-29.55%) | — | MuJoCo unstable / diverged (raw 1.173333) |
| frames[k=1e+06, frame 13].actual_x_m | 1.173303 | 0.821978 (-29.94%) | — | MuJoCo unstable / diverged (raw 20038.7) |
| frames[k=1e+06, frame 13].back_off_mm | 0.03008684 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 13].cube_x_m | 1.373221 | 1.016161 (-26.00%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 13].cube_speed_mps | 0.3435683 | 0.463854 (+35.01%) | — | MuJoCo unstable / diverged (raw -2.340396e-15) |
| frames[k=1e+06, frame 13].frame_mean_pixel | 156.0787 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 13].frame_mean_luminance | 156.1011 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 13].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 13].backoff_mm | 0.03008684 | 4.688666 (+15483.78%) | — | MuJoCo unstable / diverged (raw -2.003753e+07) |
| frames[k=1e+06, frame 13].mean_lum | 156.1011 | 139.7184 (-10.49%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 14].i | 14 | 14 (+0.00%) | — | MuJoCo unstable / diverged (raw 14) |
| frames[k=1e+06, frame 14].step | 249 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 14].t_s | 4.15 | 2.25 (-45.78%) | — | MuJoCo unstable / diverged (raw 4.15) |
| frames[k=1e+06, frame 14].cmd_x_m | 1.26 | 0.8933333 (-29.10%) | — | MuJoCo unstable / diverged (raw 1.26) |
| frames[k=1e+06, frame 14].actual_x_m | 1.260014 | 0.890964 (-29.29%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 14].back_off_mm | 0.01393795 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 14].cube_x_m | 1.460871 | 1.085314 (-25.71%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 14].cube_speed_mps | 0.4598629 | 0.4054413 (-11.83%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 14].frame_mean_pixel | 156.0809 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 14].frame_mean_luminance | 156.1033 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 14].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 14].backoff_mm | 0.01393795 | 2.369299 (+16898.90%) | — | MuJoCo unstable / diverged (raw 1260) |
| frames[k=1e+06, frame 14].mean_lum | 156.1033 | 139.9328 (-10.36%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 15].i | 15 | 15 (+0.00%) | — | MuJoCo unstable / diverged (raw 15) |
| frames[k=1e+06, frame 15].step | 263 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 15].t_s | 4.383333 | 2.416667 (-44.87%) | — | MuJoCo unstable / diverged (raw 4.383333) |
| frames[k=1e+06, frame 15].cmd_x_m | 1.353333 | 0.96 (-29.06%) | — | MuJoCo unstable / diverged (raw 1.353333) |
| frames[k=1e+06, frame 15].actual_x_m | 1.353345 | 0.9576459 (-29.24%) | — | MuJoCo unstable / diverged (raw -65.66123) |
| frames[k=1e+06, frame 15].back_off_mm | 0.01158396 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 15].cube_x_m | 1.553939 | 1.152162 (-25.86%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 15].cube_speed_mps | 0.4416749 | 0.4010867 (-9.19%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 15].frame_mean_pixel | 156.0798 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 15].frame_mean_luminance | 156.1021 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 15].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 15].backoff_mm | 0.01158396 | 2.354097 (+20222.03%) | — | MuJoCo unstable / diverged (raw 67014.56) |
| frames[k=1e+06, frame 15].mean_lum | 156.1021 | 139.9239 (-10.36%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 16].i | 16 | 16 (+0.00%) | — | MuJoCo unstable / diverged (raw 16) |
| frames[k=1e+06, frame 16].step | 276 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 16].t_s | 4.6 | 2.566667 (-44.20%) | — | MuJoCo unstable / diverged (raw 4.6) |
| frames[k=1e+06, frame 16].cmd_x_m | 1.44 | 1.02 (-29.17%) | — | MuJoCo unstable / diverged (raw 1.44) |
| frames[k=1e+06, frame 16].actual_x_m | 1.43997 | 1.017644 (-29.33%) | — | MuJoCo unstable / diverged (raw 502.6323) |
| frames[k=1e+06, frame 16].back_off_mm | 0.0297451 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 16].cube_x_m | 1.63989 | 1.21231 (-26.07%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 16].cube_speed_mps | 0.3467494 | 0.4010015 (+15.65%) | — | MuJoCo unstable / diverged (raw -8.022464e-15) |
| frames[k=1e+06, frame 16].frame_mean_pixel | 156.0805 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 16].frame_mean_luminance | 156.1022 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 16].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 16].backoff_mm | 0.0297451 | 2.355827 (+7820.05%) | — | MuJoCo unstable / diverged (raw -501192.3) |
| frames[k=1e+06, frame 16].mean_lum | 156.1022 | 139.9146 (-10.37%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 17].i | 17 | 17 (+0.00%) | — | MuJoCo unstable / diverged (raw 17) |
| frames[k=1e+06, frame 17].step | 290 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 17].t_s | 4.833333 | 2.733333 (-43.45%) | — | MuJoCo unstable / diverged (raw 4.833333) |
| frames[k=1e+06, frame 17].cmd_x_m | 1.533333 | 1.086667 (-29.13%) | — | MuJoCo unstable / diverged (raw 1.533333) |
| frames[k=1e+06, frame 17].actual_x_m | 1.533303 | 1.084311 (-29.28%) | — | MuJoCo unstable / diverged (raw 26371.29) |
| frames[k=1e+06, frame 17].back_off_mm | 0.03043016 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 17].cube_x_m | 1.733221 | 1.279143 (-26.20%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 17].cube_speed_mps | 0.3452949 | 0.4009989 (+16.13%) | — | MuJoCo unstable / diverged (raw -2.340396e-15) |
| frames[k=1e+06, frame 17].frame_mean_pixel | 156.0793 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 17].frame_mean_luminance | 156.1014 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 17].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 17].backoff_mm | 0.03043016 | 2.355923 (+7642.07%) | — | MuJoCo unstable / diverged (raw -2.636976e+07) |
| frames[k=1e+06, frame 17].mean_lum | 156.1014 | 139.9048 (-10.38%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 18].i | 18 | 18 (+0.00%) | — | MuJoCo unstable / diverged (raw 18) |
| frames[k=1e+06, frame 18].step | 303 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 18].t_s | 5.05 | 2.883333 (-42.90%) | — | MuJoCo unstable / diverged (raw 5.05) |
| frames[k=1e+06, frame 18].cmd_x_m | 1.62 | 1.146667 (-29.22%) | — | MuJoCo unstable / diverged (raw 1.62) |
| frames[k=1e+06, frame 18].actual_x_m | 1.620013 | 1.144311 (-29.36%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 18].back_off_mm | 0.01252174 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 18].cube_x_m | 1.820621 | 1.339293 (-26.44%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 18].cube_speed_mps | 0.4428666 | 0.400999 (-9.45%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 18].frame_mean_pixel | 156.0817 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 18].frame_mean_luminance | 156.1035 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 18].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 18].backoff_mm | 0.01252174 | 2.355927 (+18714.69%) | — | MuJoCo unstable / diverged (raw 1620) |
| frames[k=1e+06, frame 18].mean_lum | 156.1035 | 139.8953 (-10.38%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 19].i | 19 | 19 (+0.00%) | — | MuJoCo unstable / diverged (raw 19) |
| frames[k=1e+06, frame 19].step | 317 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 19].t_s | 5.283333 | 3.05 (-42.27%) | — | MuJoCo unstable / diverged (raw 5.283333) |
| frames[k=1e+06, frame 19].cmd_x_m | 1.713333 | 1.213333 (-29.18%) | — | MuJoCo unstable / diverged (raw 1.713333) |
| frames[k=1e+06, frame 19].actual_x_m | 1.713347 | 1.210977 (-29.32%) | — | MuJoCo unstable / diverged (raw -83.31605) |
| frames[k=1e+06, frame 19].back_off_mm | 0.01386325 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 19].cube_x_m | 1.914249 | 1.406126 (-26.54%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 19].cube_speed_mps | 0.4623182 | 0.400999 (-13.26%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 19].frame_mean_pixel | 156.0811 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 19].frame_mean_luminance | 156.1026 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 19].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 19].backoff_mm | 0.01386325 | 2.355929 (+16894.06%) | — | MuJoCo unstable / diverged (raw 85029.39) |
| frames[k=1e+06, frame 19].mean_lum | 156.1026 | 139.8921 (-10.38%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 20].i | 20 | 20 (+0.00%) | — | MuJoCo unstable / diverged (raw 20) |
| frames[k=1e+06, frame 20].step | 330 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 20].t_s | 5.5 | 3.216667 (-41.52%) | — | MuJoCo unstable / diverged (raw 5.5) |
| frames[k=1e+06, frame 20].cmd_x_m | 1.8 | 1.28 (-28.89%) | — | MuJoCo unstable / diverged (raw 1.8) |
| frames[k=1e+06, frame 20].actual_x_m | 1.79997 | 1.277644 (-29.02%) | — | MuJoCo unstable / diverged (raw 630.1294) |
| frames[k=1e+06, frame 20].back_off_mm | 0.03008842 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 20].cube_x_m | 1.99988 | 1.472959 (-26.35%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 20].cube_speed_mps | 0.3540758 | 0.400999 (+13.25%) | — | MuJoCo unstable / diverged (raw -8.022464e-15) |
| frames[k=1e+06, frame 20].frame_mean_pixel | 156.0808 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 20].frame_mean_luminance | 156.1013 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 20].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 20].backoff_mm | 0.03008842 | 2.35593 (+7730.02%) | — | MuJoCo unstable / diverged (raw -628329.4) |
| frames[k=1e+06, frame 20].mean_lum | 156.1013 | 139.8892 (-10.39%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 21].i | 21 | 21 (+0.00%) | — | MuJoCo unstable / diverged (raw 21) |
| frames[k=1e+06, frame 21].step | 344 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 21].t_s | 5.733333 | 3.366667 (-41.28%) | — | MuJoCo unstable / diverged (raw 5.733333) |
| frames[k=1e+06, frame 21].cmd_x_m | 1.893333 | 1.34 (-29.23%) | — | MuJoCo unstable / diverged (raw 1.893333) |
| frames[k=1e+06, frame 21].actual_x_m | 1.8933 | 1.337644 (-29.35%) | — | MuJoCo unstable / diverged (raw 32703.89) |
| frames[k=1e+06, frame 21].back_off_mm | 0.03291925 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 21].cube_x_m | 2.093219 | 1.533109 (-26.76%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 21].cube_speed_mps | 0.354932 | 0.400999 (+12.98%) | — | MuJoCo unstable / diverged (raw -2.340396e-15) |
| frames[k=1e+06, frame 21].frame_mean_pixel | 156.081 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 21].frame_mean_luminance | 156.1022 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 21].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 21].backoff_mm | 0.03291925 | 2.355931 (+7056.70%) | — | MuJoCo unstable / diverged (raw -3.2702e+07) |
| frames[k=1e+06, frame 21].mean_lum | 156.1022 | 139.8785 (-10.39%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 22].i | 22 | 22 (+0.00%) | — | MuJoCo unstable / diverged (raw 22) |
| frames[k=1e+06, frame 22].step | 357 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 22].t_s | 5.95 | 3.533333 (-40.62%) | — | MuJoCo unstable / diverged (raw 5.95) |
| frames[k=1e+06, frame 22].cmd_x_m | 1.98 | 1.406667 (-28.96%) | — | MuJoCo unstable / diverged (raw 1.98) |
| frames[k=1e+06, frame 22].actual_x_m | 1.980015 | 1.404311 (-29.08%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 22].back_off_mm | 0.01468182 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 22].cube_x_m | 2.180786 | 1.599942 (-26.63%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 22].cube_speed_mps | 0.4536088 | 0.400999 (-11.60%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 22].frame_mean_pixel | 156.0816 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 22].frame_mean_luminance | 156.1021 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 22].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 22].backoff_mm | 0.01468182 | 2.355932 (+15946.60%) | — | MuJoCo unstable / diverged (raw 1980) |
| frames[k=1e+06, frame 22].mean_lum | 156.1021 | 139.869 (-10.40%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 23].i | 23 | 23 (+0.00%) | — | MuJoCo unstable / diverged (raw 23) |
| frames[k=1e+06, frame 23].step | 371 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 23].t_s | 6.183333 | 3.7 (-40.16%) | — | MuJoCo unstable / diverged (raw 6.183333) |
| frames[k=1e+06, frame 23].cmd_x_m | 2 | 1.473333 (-26.33%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 23].actual_x_m | 2 | 1.470977 (-26.45%) | — | MuJoCo unstable / diverged (raw -98.08234) |
| frames[k=1e+06, frame 23].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 23].cube_x_m | 2.200018 | 1.666776 (-24.24%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 23].cube_speed_mps | 1.597016e-05 | 0.400999 (+2510826.90%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 23].frame_mean_pixel | 156.0816 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 23].frame_mean_luminance | 156.1019 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 23].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 23].backoff_mm | 0.0002384186 | 2.355933 (+988049.74%) | — | MuJoCo unstable / diverged (raw 100082.3) |
| frames[k=1e+06, frame 23].mean_lum | 156.1019 | 139.8606 (-10.40%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 24].i | 24 | 24 (+0.00%) | — | MuJoCo unstable / diverged (raw 24) |
| frames[k=1e+06, frame 24].step | 384 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 24].t_s | 6.4 | 3.85 (-39.84%) | — | MuJoCo unstable / diverged (raw 6.4) |
| frames[k=1e+06, frame 24].cmd_x_m | 2 | 1.533333 (-23.33%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 24].actual_x_m | 2 | 1.530977 (-23.45%) | — | MuJoCo unstable / diverged (raw 708.3173) |
| frames[k=1e+06, frame 24].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 24].cube_x_m | 2.200018 | 1.726925 (-21.50%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 24].cube_speed_mps | 1.456984e-05 | 0.400999 (+2752154.40%) | — | MuJoCo unstable / diverged (raw -8.022464e-15) |
| frames[k=1e+06, frame 24].frame_mean_pixel | 156.0802 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 24].frame_mean_luminance | 156.1007 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 24].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 24].backoff_mm | 0.0002384186 | 2.355933 (+988050.03%) | — | MuJoCo unstable / diverged (raw -706317.3) |
| frames[k=1e+06, frame 24].mean_lum | 156.1007 | 139.8559 (-10.41%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 25].i | 25 | 25 (+0.00%) | — | MuJoCo unstable / diverged (raw 25) |
| frames[k=1e+06, frame 25].step | 398 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 25].t_s | 6.633333 | 4.016667 (-39.45%) | — | MuJoCo unstable / diverged (raw 6.633333) |
| frames[k=1e+06, frame 25].cmd_x_m | 2 | 1.6 (-20.00%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 25].actual_x_m | 2 | 1.597644 (-20.12%) | — | MuJoCo unstable / diverged (raw 35181.09) |
| frames[k=1e+06, frame 25].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 25].cube_x_m | 2.200018 | 1.793759 (-18.47%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 25].cube_speed_mps | 2.870872e-05 | 0.400999 (+1396684.64%) | — | MuJoCo unstable / diverged (raw -2.340396e-15) |
| frames[k=1e+06, frame 25].frame_mean_pixel | 156.0808 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 25].frame_mean_luminance | 156.1013 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 25].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 25].backoff_mm | 0.0002384186 | 2.355934 (+988050.33%) | — | MuJoCo unstable / diverged (raw -3.517909e+07) |
| frames[k=1e+06, frame 25].mean_lum | 156.1013 | 139.8462 (-10.41%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 26].i | 26 | 26 (+0.00%) | — | MuJoCo unstable / diverged (raw 26) |
| frames[k=1e+06, frame 26].step | 411 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 26].t_s | 6.85 | 4.183333 (-38.93%) | — | MuJoCo unstable / diverged (raw 6.85) |
| frames[k=1e+06, frame 26].cmd_x_m | 2 | 1.666667 (-16.67%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 26].actual_x_m | 2 | 1.664311 (-16.78%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 26].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 26].cube_x_m | 2.200018 | 1.860592 (-15.43%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 26].cube_speed_mps | 1.441644e-05 | 0.400999 (+2781439.76%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 26].frame_mean_pixel | 156.0813 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 26].frame_mean_luminance | 156.1017 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 26].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 26].backoff_mm | 0.0002384186 | 2.355935 (+988050.60%) | — | MuJoCo unstable / diverged (raw 2000) |
| frames[k=1e+06, frame 26].mean_lum | 156.1017 | 139.84 (-10.42%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 27].i | 27 | 27 (+0.00%) | — | MuJoCo unstable / diverged (raw 27) |
| frames[k=1e+06, frame 27].step | 425 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 27].t_s | 7.083333 | 4.333333 (-38.82%) | — | MuJoCo unstable / diverged (raw 7.083333) |
| frames[k=1e+06, frame 27].cmd_x_m | 2 | 1.726667 (-13.67%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 27].actual_x_m | 2 | 1.724311 (-13.78%) | — | MuJoCo unstable / diverged (raw -98.08234) |
| frames[k=1e+06, frame 27].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 27].cube_x_m | 2.200018 | 1.920742 (-12.69%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 27].cube_speed_mps | 2.866693e-05 | 0.400999 (+1398721.14%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 27].frame_mean_pixel | 156.0819 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 27].frame_mean_luminance | 156.1019 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 27].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 27].backoff_mm | 0.0002384186 | 2.355935 (+988050.83%) | — | MuJoCo unstable / diverged (raw 100082.3) |
| frames[k=1e+06, frame 27].mean_lum | 156.1019 | 139.8398 (-10.42%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 28].i | 28 | 28 (+0.00%) | — | MuJoCo unstable / diverged (raw 28) |
| frames[k=1e+06, frame 28].step | 438 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 28].t_s | 7.3 | 4.5 (-38.36%) | — | MuJoCo unstable / diverged (raw 7.3) |
| frames[k=1e+06, frame 28].cmd_x_m | 2 | 1.793333 (-10.33%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 28].actual_x_m | 2 | 1.790977 (-10.45%) | — | MuJoCo unstable / diverged (raw 708.3173) |
| frames[k=1e+06, frame 28].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 28].cube_x_m | 2.200018 | 1.987575 (-9.66%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 28].cube_speed_mps | 2.869741e-05 | 0.400999 (+1397235.31%) | — | MuJoCo unstable / diverged (raw -8.022464e-15) |
| frames[k=1e+06, frame 28].frame_mean_pixel | 156.0833 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 28].frame_mean_luminance | 156.103 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 28].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 28].backoff_mm | 0.0002384186 | 2.355936 (+988051.05%) | — | MuJoCo unstable / diverged (raw -706317.3) |
| frames[k=1e+06, frame 28].mean_lum | 156.103 | 139.8247 (-10.43%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 29].i | 29 | 29 (+0.00%) | — | MuJoCo unstable / diverged (raw 29) |
| frames[k=1e+06, frame 29].step | 452 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 29].t_s | 7.533333 | 4.666667 (-38.05%) | — | MuJoCo unstable / diverged (raw 7.533333) |
| frames[k=1e+06, frame 29].cmd_x_m | 2 | 1.86 (-7.00%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 29].actual_x_m | 2 | 1.857644 (-7.12%) | — | MuJoCo unstable / diverged (raw 35181.09) |
| frames[k=1e+06, frame 29].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 29].cube_x_m | 2.200018 | 2.054408 (-6.62%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 29].cube_speed_mps | 2.867999e-05 | 0.400999 (+1398083.77%) | — | MuJoCo unstable / diverged (raw -2.340396e-15) |
| frames[k=1e+06, frame 29].frame_mean_pixel | 156.0827 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 29].frame_mean_luminance | 156.1024 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 29].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 29].backoff_mm | 0.0002384186 | 2.355936 (+988051.26%) | — | MuJoCo unstable / diverged (raw -3.517909e+07) |
| frames[k=1e+06, frame 29].mean_lum | 156.1024 | 139.8234 (-10.43%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 30].i | 30 | 30 (+0.00%) | — | MuJoCo unstable / diverged (raw 30) |
| frames[k=1e+06, frame 30].step | 465 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 30].t_s | 7.75 | 4.816667 (-37.85%) | — | MuJoCo unstable / diverged (raw 7.75) |
| frames[k=1e+06, frame 30].cmd_x_m | 2 | 1.92 (-4.00%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 30].actual_x_m | 2 | 1.917644 (-4.12%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 30].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 30].cube_x_m | 2.200018 | 2.114558 (-3.88%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 30].cube_speed_mps | 2.866693e-05 | 0.400999 (+1398721.13%) | — | MuJoCo unstable / diverged (raw 0) |
| frames[k=1e+06, frame 30].frame_mean_pixel | 156.082 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 30].frame_mean_luminance | 156.1018 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 30].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 30].backoff_mm | 0.0002384186 | 2.355937 (+988051.43%) | — | MuJoCo unstable / diverged (raw 2000) |
| frames[k=1e+06, frame 30].mean_lum | 156.1018 | 139.8136 (-10.43%) | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 31].i | 31 | 31 (+0.00%) | — | MuJoCo unstable / diverged (raw 31) |
| frames[k=1e+06, frame 31].step | 479 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 31].t_s | 7.983333 | 4.983333 (-37.58%) | — | MuJoCo unstable / diverged (raw 7.983333) |
| frames[k=1e+06, frame 31].cmd_x_m | 2 | 1.986667 (-0.67%) | — | MuJoCo unstable / diverged (raw 2) |
| frames[k=1e+06, frame 31].actual_x_m | 2 | 1.984311 (-0.78%) | — | MuJoCo unstable / diverged (raw -98.08234) |
| frames[k=1e+06, frame 31].back_off_mm | 0.0002384186 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 31].cube_x_m | 2.200018 | 2.181391 (-0.85%) | — | MuJoCo unstable / diverged (raw 1) |
| frames[k=1e+06, frame 31].cube_speed_mps | 2.876696e-05 | 0.400999 (+1393856.83%) | — | MuJoCo unstable / diverged (raw -1.165003e-14) |
| frames[k=1e+06, frame 31].frame_mean_pixel | 156.0804 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 31].frame_mean_luminance | 156.1006 | — | — | MuJoCo unstable / diverged |
| frames[k=1e+06, frame 31].k | 1000000 | 1000000 (+0.00%) | — | MuJoCo unstable / diverged (raw 1000000) |
| frames[k=1e+06, frame 31].backoff_mm | 0.0002384186 | 2.355937 (+988051.60%) | — | MuJoCo unstable / diverged (raw 100082.3) |
| frames[k=1e+06, frame 31].mean_lum | 156.1006 | 139.8145 (-10.43%) | — | MuJoCo unstable / diverged |
| — | — | — | — | MuJoCo unstable / diverged: frames[k=1e+06, frame 0], frames[k=1e+06, frame 1], frames[k=1e+06, frame 2], frames[k=1e+06, frame 3], frames[k=1e+06, frame 4], frames[k=1e+06, frame 5], frames[k=1e+06, frame 6], frames[k=1e+06, frame 7], frames[k=1e+06, frame 8], frames[k=1e+06, frame 9], frames[k=1e+06, frame 10], frames[k=1e+06, frame 11], frames[k=1e+06, frame 12], frames[k=1e+06, frame 13], frames[k=1e+06, frame 14], frames[k=1e+06, frame 15], frames[k=1e+06, frame 16], frames[k=1e+06, frame 17], frames[k=1e+06, frame 18], frames[k=1e+06, frame 19], frames[k=1e+06, frame 20], frames[k=1e+06, frame 21], frames[k=1e+06, frame 22], frames[k=1e+06, frame 23], frames[k=1e+06, frame 24], frames[k=1e+06, frame 25], frames[k=1e+06, frame 26], frames[k=1e+06, frame 27], frames[k=1e+06, frame 28], frames[k=1e+06, frame 29], frames[k=1e+06, frame 30], frames[k=1e+06, frame 31] |

</details>

## #209 · Visual and metric acceptance

Scene inventory, pose, dimensions, projection and frame statistics.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `baf293768111244d91d56f4fe505f01786dd9de5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:12:08.013511+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:43.956177+00:00.

[Gazebo result](../test/results/209.json)
[Isaac recording](../test/isaac_ref/209-visual-metric.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/209.json)
[MuJoCo frame](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/artifacts/209-frame.png)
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

<details>
<summary>Isaac-matched numeric deviations for #209</summary>

Isaac dt = None s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| inventory.cubes | 148 | 148 (+0.00%) | 148 (+0.00%) | — |
| inventory.lights | 2 | 2 (+0.00%) | 2 (+0.00%) | — |
| inventory.cameras | 1 | 1 (+0.00%) | 1 (+0.00%) | — |
| inventory.materials | 5 | 5 (+0.00%) | 5 (+0.00%) | — |
| parts[base].pose_err_m | 0 | 0 (0.00%) | 0 (0.00%) | — |
| parts[base].dim_err_m | 1.192093e-08 | 0 (-100.00%) | 0 (-100.00%) | — |
| parts[base].ndc[0] | -0.02836187 | -0.02837967 (-0.06%) | -0.02832551 (+0.13%) | — |
| parts[base].ndc[1] | -0.08559143 | -0.08564514 (-0.06%) | -0.0854817 (+0.13%) | — |
| frame.mean_lum | 147.2198 | 161.9856 (+10.03%) | 88.74539 (-39.72%) | — |
| frame.nonblack_frac | 1 | 1 (+0.00%) | 0.5986198 (-40.14%) | — |
| frame.channel_std | 32.83087 | 26.73142 (-18.58%) | 84.10057 (+156.16%) | — |
| frame.lum_span | 177.6798 | 137 (-22.90%) | 221.8068 (+24.84%) | — |

</details>

## #94 · Model A primitive stability

Rigid chassis tracking, bounded clutter, settling and pallet engagement.

Isaac isaac_sim 6.2.0, revision `30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f`.
Gazebo gz_sim 8.11.0, gz_physics 7.6.0, physics_plugin dartsim, revision `baf293768111244d91d56f4fe505f01786dd9de5`, image `physics-codex-679669/gazebo:941f33fc7cb2`, 2026-12-08T02:12:34.513370+00:00.
MuJoCo mujoco 3.12.0, revision `3be4ead84ebab08b3bcd1e4989f3843f743c298e`, image `mujoco-physics-r3:065da2adb311`, 2026-12-08T02:10:48.939990+00:00.

[Gazebo result](../test/results/94.json)
[Isaac recording](../test/isaac_ref/94-modela-stability.json)
[MuJoCo result](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/329cdeb064644b740fad1447a906076306073b4f/test/results/94.json)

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

<details>
<summary>Isaac-matched numeric deviations for #94</summary>

Isaac dt = 0.01666667 s. Relative deviation is (engine − Isaac) / |Isaac|. An exact zero reference uses absolute delta.

| Quantity | Isaac | Gazebo (deviation) | MuJoCo (deviation) | Diagnostic |
|---|---|---|---|---|
| chassis.track_pos_max_m | 2.639164e-07 | 3.130407e-10 (-99.88%) | 3.250687e-05 (+12217.11%) | — |
| chassis.track_ang_max_deg | 3.415095e-06 | 8.759438e-08 (-97.44%) | 0.0001248611 (+3556.15%) | — |
| chassis.z_drift_m | 0 | 0 (0.00%) | 6.352998e-07 (undefined (Δ +6.352998e-07)) | — |
| chassis.roll_max_deg | 0 | 0 (0.00%) | 1.743534e-05 (undefined (Δ +1.743534e-05)) | — |
| chassis.pitch_max_deg | 0 | 0 (0.00%) | 1.651287e-05 (undefined (Δ +1.651287e-05)) | — |
| bodies[pallet].settle_speed_mps | 2.958593e-05 | 4.180861e-07 (-98.59%) | 8.417853e-11 (-100.00%) | — |
| bodies[pallet].displacement_m | 4.805449 | 4.691083 (-2.38%) | 4.781161 (-0.51%) | — |
| bodies[light_a].settle_speed_mps | 0 | 1.917845e-06 (undefined (Δ +1.917845e-06)) | 5.739306e-10 (undefined (Δ +5.739306e-10)) | — |
| bodies[light_a].displacement_m | 0.3649741 | 4.183936 (+1046.37%) | 0.2471914 (-32.27%) | — |
| bodies[light_b].settle_speed_mps | 0 | 2.762148e-07 (undefined (Δ +2.762148e-07)) | 5.744117e-10 (undefined (Δ +5.744117e-10)) | — |
| bodies[light_b].displacement_m | 0.2991757 | 0.9578916 (+220.18%) | 0.3456842 (+15.55%) | — |
| bodies[medium_a].settle_speed_mps | 0 | 2.254034e-07 (undefined (Δ +2.254034e-07)) | 3.959015e-10 (undefined (Δ +3.959015e-10)) | — |
| bodies[medium_a].displacement_m | 1.018634e-06 | 0.002721903 (+267111.18%) | 1.278513e-10 (-99.99%) | — |
| bodies[heavy_backstop].settle_speed_mps | 0 | 0.009499503 (undefined (Δ +0.009499503)) | 1.075534e-10 (undefined (Δ +1.075534e-10)) | — |
| bodies[heavy_backstop].displacement_m | 0.3482776 | 0.4805079 (+37.97%) | 0.9177714 (+163.52%) | — |
| bodies[baffle_wall].settle_speed_mps | 0 | 2.222241e-07 (undefined (Δ +2.222241e-07)) | 3.925073e-11 (undefined (Δ +3.925073e-11)) | — |
| bodies[baffle_wall].displacement_m | 4.851711e-07 | 3.013178e-06 (+521.05%) | 0.2475162 (+51016166.90%) | — |
| bodies[drop_a].settle_speed_mps | 0 | 0.0002597299 (undefined (Δ +0.0002597299)) | 4.213949e-10 (undefined (Δ +4.213949e-10)) | — |
| bodies[drop_a].displacement_m | 0.8337409 | 0.8472951 (+1.63%) | 3.635886e-11 (-100.00%) | — |
| bodies[drop_b].settle_speed_mps | 0 | 6.673618e-08 (undefined (Δ +6.673618e-08)) | 4.230325e-10 (undefined (Δ +4.230325e-10)) | — |
| bodies[drop_b].displacement_m | 1.08375 | 1.097278 (+1.25%) | 1.050691e-10 (-100.00%) | — |
| bodies[drop_c].settle_speed_mps | 0 | 1.87411e-06 (undefined (Δ +1.87411e-06)) | 5.05678e-10 (undefined (Δ +5.05678e-10)) | — |
| bodies[drop_c].displacement_m | 0.7087409 | 0.7222778 (+1.91%) | 9.079763e-11 (-100.00%) | — |
| pallet_displacement_m | 4.805449 | 4.691083 (-2.38%) | 4.781161 (-0.51%) | — |
| max_abs_coord_m | 6.962605 | 6.751635 (-3.03%) | 6.9183 (-0.64%) | — |

</details>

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
| B-220 | PASS | PASS | PASS | Gazebo differs — Isaac and MuJoCo push by pose teleport. Gazebo static-model teleport imparts negligible displacement. |
| C-221 | PASS | PASS | PASS | partial — jointed carriage agrees. Isaac tree and spring controls are unavailable. |
| C-229 | PASS | PASS | PASS | partial — carriage and acceleration scaling agree. Isaac absolute pendulum peaks remain unexplained. |
| D1 | FAIL | PASS | PASS | partial — all push the cube. Isaac low-gain following lag differs and its trace lacks steady contact-only back-off. |
| D2 | FAIL | PASS | PASS | differs — Isaac payload slips at high gain. Its finer step reduces slip at k=1e5, with substantial slip still measured at higher gain. |
| D1-viz | PASS | PASS | PASS | partial — moving plate and command marker agree visually. Isaac pixel-gap evidence is unavailable. |
| #209 | PASS | PASS | PASS | agrees — common measured behavior |
| #94 | PASS | PASS | PASS | agrees — common measured behavior |
