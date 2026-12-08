# R11 independent verification against the Isaac repos: Gazebo physics tests

The reference for this check is the Isaac repos themselves (isaac, omniverse_web_viewer, isaac_physics_test), not the earlier parity spec. This file holds the part of the verdict about this repo plus the cross-repo summary. Evidence is in [`evidence/r11-claude/`](evidence/r11-claude/).

## Cross-repo summary (R11, Claude verifier)

Reference: `ycpss91255-lab/isaac` @ fd987abf, `omniverse_web_viewer` @ 364b39a, `isaac_physics_test` @ 30e8324.
Targets at the time of the check: gazebo @ a06b061, mujoco @ b5acbc6, gazebo_web_viewer @ 81ab61c, mujoco_web_viewer @ 5542927, gazebo_physics_test @ b0af414, mujoco_physics_test @ ec197b7.
Hosts: core.cyc-nuc-001 (Gazebo), core.cyc-nuc-002 (MuJoCo). PRESENT means I ran it on a NUC. CODE means the code exists but I only read it. False PASS is treated as worse than false FAIL.

| Area | gazebo | mujoco | Verdict |
|---|---|---|---|
| README default flow (`just docker run -t stream -d` with no override) | FAIL | FAIL | Both pin `<engine>_web_viewer:0.1.0`, which is not on GHCR. Only `0.1.0-rc1` exists. |
| README flow with `*_VIEWER_IMAGE=…:0.1.0-rc1` (run, up, browser motion, stop) | PARTIAL: run, up and stop pass. The pendulum renders, but its swing is only a few pixels in the default view. With a GPU browser: rAF 60 fps, ffprobe 60/1, mpdecimate 23 distinct fps. Software GL: 8–11 fps | PASS | MuJoCo with a GPU browser: WebSocket ~58 Hz, rAF 58 fps, 38 distinct fps by mpdecimate. Software GL gives 23 distinct fps. |
| Example scenes incl. warehouse_pushback in the browser | PARTIAL: warehouse_pushback loads (DiffDrive on /cmd_vel) but was not captured in the browser. camera_bot NOT RUN | renders, static | The MuJoCo push-back robot has no actuators. |
| Physics laws re-run (A-212, B-218, D1, planar, load) | PASS, bit-identical to the committed results | PASS, bit-identical | Recomputed from the raw series. B-218 brackets are 3.7–6.25 % below √(2μgL) and pass only on the 10 % tolerance. |
| Effect consistency with Isaac | B-218, load, D1 push: yes. A-212, D1 back-off, planar: partial. D1 lag at k=1e4: no | same | The planar item has no `/cmd_vel` input in either repo. |
| 60 fps real-time videos | #52 PASS. #45, #47, D1-viz and `record_demo.sh` FAIL | #51 PASS. #45 (2× slow motion, no label), #47 and `record_demo.sh` FAIL | |
| Process rules (sims #8+, viewers #6+, physics #11+) | 2 PRs with no issue; #11 video 7 distinct fps | 2 PRs with no issue; #11 video 3.6 distinct fps | Viewers: 3 PRs with no issue. gazebo_physics_test #53 is a roll-up from an unmerged preview. No added code comments anywhere. |

Ranked gaps across repos (fix first at the top)
1. **Publish viewer `v0.1.0` or pin `0.1.0-rc1` in both sims' `script/hooks/post/run.sh`.** Add a CI step that runs `docker manifest inspect` on the pinned tag. Also, MuJoCo leaves the stream container running when the viewer pull fails.
2. **Re-record the screen PRs that are not 60 fps** (gazebo #11, mujoco #11, viewer evidence PRs, physics #45 and #47 in both repos). Make `record_demo.sh` in both physics repos produce 60 fps and fail when ffprobe ≠ 60/1.
3. **The planar chassis does not match Isaac's capability.** Add a live ROS 2 `/cmd_vel` lane with a per-step velocity overwrite on a free body in contact with the ground.
4. **Collision approximation and fork insertion are missing in both engines** (`verify_decomp_pocket`, `verify_real_pallet_insertion`, `verify_pallet_entry_map`). This is the largest untested difference for MuJoCo, whose meshes are convex only.
5. **Give the MuJoCo warehouse_pushback robot actuators wired to `/cmd_vel`.** Isaac's OpenBase is holonomic; Gazebo's robot is diff-drive.
6. **The C-221 artic variant is never run.**
7. **Frame has no `physics_step` or `stamp_estimated`.**
8. **The viewer release is not gated on a real-producer picture.** mujoco_web_viewer's e2e uses a mock server.
9. **Isaac CI and hygiene items are missing:**
   - `script/test`, the pre-push hook and scope groups
   - GUI runtime test
   - upstream tracking bot
   - release-tree check
   - UID matrix
   - linters
   - CONTRIBUTING and the PR template
10. **Docs:**
    - "Differences from official image" table
    - "Stopping a driver" section
    - cache table
    - physics ADRs and CONTEXT glossary
    - `curl` as a host prerequisite for the MuJoCo smoke scripts


## Physics re-run: gazebo_physics_test (Claude verifier, R11)

Host `core.cyc-nuc-001`. Clone `ycpss91255-lab/gazebo_physics_test@b0af414` (main). Image built from `ycpss91255-lab/gazebo@a06b061` with the sim README flow (`./script/checkout_identity.sh isolate && just docker build -t test`), giving `local/gazebo-phys-gz-sim-bacc7fcf:test` (Gazebo Sim 8.11.0, gz-physics 7.6.0, DART). The probe was built and every item run with the REPRODUCE.md `in_gazebo` wrapper. The only change was that each container was labelled `owner=verify-r11-claude`. A wrapper saved the probe rows of each `World.run()` so I could recompute from the raw time series.

```bash
in_gazebo cmake -S src/plugin/physics_probe -B build && in_gazebo cmake --build build --parallel 4
in_gazebo python3 src/script/exp_l25_sag_sweep.py --out r11out/A-212.json              # PASS, 19 s
in_gazebo python3 src/script/exp_l2_carry_speed_limit.py --out r11out/B-218.json       # PASS, 116 s
in_gazebo python3 src/script/exp_l25_dynamic_interaction.py --mode push --out r11out/D1.json  # PASS, 158 s
in_gazebo python3 src/script/exp_planar_drive.py --out r11out/planar-drive.json         # PASS, 3 s
in_gazebo python3 src/script/exp_drive_precision_load.py --out r11out/A-212-load.json   # PASS, 35 s
```

All five fresh `measurements` blocks were bit-identical to the committed `test/results/*.json`, so the results are reproducible. The verdicts below come from my own arithmetic on those numbers and on the probe rows, not from the repository's law checker.

### Results vs Isaac

The Isaac numbers are from `isaac_physics_test@30e8324`, in `test/.reval-6.2.0/<file>` (Isaac 6.2.0) unless a row says otherwise. Law predictions: droop = mg/k; carry slip limit v_c = √(2μgL) with L = 1.1 m; ramp lag = 2v√(m/k); contact back-off = μmg/k (Gazebo uses no cube damping); loaded droop = (M+m)g/k.

| Item | Isaac 6.2.0 (file · field) | Gazebo (re-run) | Law prediction | My verdict | Effect consistent with Isaac? |
|---|---|---|---|---|---|
| A-212 droop k=5e3 / 1e4 / 1e5 / 5e5 / 1e6 | 19.43 / 9.63 / 0.856 / 0.118 / 0.0379 mm (`A-212-sag.json` · `points[].droop_mm`) | 19.620 / 9.810 / 0.9810 / 0.19620 / 0.09810 mm, slope −1.000 | 19.62 / 9.81 / 0.981 / 0.1962 / 0.0981 mm, slope −1 | PASS (error < 1e-9 %, drift 0) | PARTIAL. Within 1–2 % at k ≤ 1e4. Isaac undershoots by 13 % at 1e5 and 61 % at 1e6 (log-log slope −1.16), which Gazebo does not reproduce. Gazebo's matched native-spring lane also gives +159 % vs Isaac at 1e6 (documented). |
| A-212 damping control at k=1e6 (×0.25/0.5/1/2) | −0.010 / 0.012 / 0.038 / 0.061 mm, spread 0.072 mm (`damping_control.points[].droop_mm`) | 0.0981 ×4, spread 9e-13 mm | independent of damping | PASS | NO. Isaac's droop depends on damping; Gazebo's does not. This is a PhysX drive artifact, and Gazebo is right per the law. |
| B-218 carry limit μ=0.2 | carried ≤1.8, fails ≥2.4 m/s (`threshold_by_friction.mu_0.2`, ramp 0.03/0.04 m/tick ×60) | carried 1.974, fails 2.026 m/s | 2.078 m/s | PASS (monotone; bracket 3.7 % below v_c; slip lag vs v²/2μg within 0.5 %) | YES. Gazebo's bracket lies inside Isaac's coarse bracket. |
| B-218 μ=0.5 | 3.0 / 3.6 m/s (`mu_0.5`) | 3.039 / 3.121 m/s | 3.285 m/s | PASS (bracket 6.25 % below v_c; slip lag within 0.8 %) | YES |
| B-218 μ=1.0 | 3.6 / 4.5 m/s (`mu_1.0`) | 4.297 / 4.413 m/s (tipping regime) | 4.646 m/s (slide law not applicable, μ = w/h) | PASS (regime classified as tip) | YES. Inside Isaac's bracket. |
| B-218 teleport carries nothing | `drive_api` note: set_world_pose = no-drag teleport (no numeric lane in the reval JSON) | supported-phase payload excursion 0.0 m at all 6 points. Final excursion −0.249 m after the payload falls off the plate (μ=0.5/1.0 at 0.6 m/s) | 0 during support | PASS | YES |
| D1 unloaded following lag k=1e4/1e5/1e6/1e7 | 3.887 / 2.398 / 0.800 / 0.253 mm (`D1-l25-push.json` · `points[].control_following_lag_mm`) | 8.000 / 2.530 / 0.800 / 0.253 mm | 8.000 / 2.530 / 0.800 / 0.253 mm | PASS | YES for k ≥ 1e5 (within 5 %). NO at 1e4: Isaac's 3.89 mm comes from its coarse 1/60 s step (ωΔt = 1.67). |
| D1 contact back-off | 0 / 0.128 / 0.0151 / 0 mm (`points[].contact_reaction_mm`). Isaac's REPRODUCE claims ~1/k (6.0.1: 6.82/0.355/0.035/0.0082 mm) | 0.4905 / 0.04905 / 0.004905 / 0.000490 mm, slope −1.000 (noFF and FF) | 0.4905 / 0.04905 / 0.004905 / 0.0004905 mm | PASS (−0.0 %) | PARTIAL. Same order and same slope (≈−0.93) between 1e5 and 1e6, but Isaac 6.2.0 is 2.6–3× larger there and reads 0 at 1e4 and 1e7, so Isaac's own 1/k claim is not visible in its 6.2.0 data. |
| D1 cube pushed | 1.207 / 1.200 / 1.200 / 1.200 m (`points[].cube_displacement_x_m`) | 1.208 / 1.214 / 1.216 / 1.216 m, final z 0.150 | ≈1.2 m, stays on ground | PASS | YES |
| Load precision (#184) k=1e5 / 5e3 | 0.9924 / 19.721 mm, ratio 19.87 (`184-precision-load.json` · `points[].error_mm`, `comparison`). 6.0.1: 0.919 / 19.766 (`.drive-precision-load.json`) | 0.990810 / 19.816200 mm, ratio 20.000, contact force 98.100 N | 0.99081 / 19.8162 mm | PASS | YES (Isaac within +0.16 % / −0.48 %). Isaac also reports payload penetration (`payload_gap_mm` −0.42 / −0.56). Gazebo records no gap metric, so that part is not compared. |
| Planar chassis (cmd_vel_planar*, move_openbase_planar*) | no numeric record. Isaac overwrites base_link linear/angular velocity every step from ROS 2 `/cmd_vel` (or fixed CMD_VX/VY/WZ), with gravity off (Gazebo planar_move equivalent) | straight 2.000 m in 4 s, arc final (0.90930, 1.41615, 2.0 rad). Error vs analytic < 1e-9 m; \|v−v_cmd\| ≤ 2.05e-8 m/s | analytic twist integration | PASS (law) | PARTIAL. The mechanism differs: Gazebo servos three x/y/yaw joints to a precomputed pose table, with no velocity overwrite and no `/cmd_vel` subscriber. The live ROS 2 `/cmd_vel` input that every Isaac planar script exposes is not reproduced (`grep cmd_vel src/script/exp_planar_drive.py` → 0). |

![A-212 droop vs k, all engines](evidence/r11-claude/A-212-droop-vs-k.png)
![A-212 time series](evidence/r11-claude/A-212-timeseries.png)
![B-218 slip vs speed](evidence/r11-claude/B-218-lag-vs-speed.png)
![D1 lag and back-off vs k](evidence/r11-claude/D1-vs-k.png)
![D1 back-off time series](evidence/r11-claude/D1-timeseries.png)
![Load precision time series](evidence/r11-claude/A-212-load-timeseries.png)
![Planar drive](evidence/r11-claude/planar-drive.png)

### Video checks

I checked the clips attached to the PRs with ffprobe and default `mpdecimate` on `core.cyc-nuc-001` (`jrottenberg/ffmpeg:7.1-ubuntu`). I checked real time by tiling one frame per video second and reading the burned-in simulation clock.

| Clip | avg_frame_rate | frames / duration | distinct (default mpdecimate) | Real time? | Verdict |
|---|---|---|---|---|---|
| PR #52 A-212 | 60/1 | 600 / 10.0 s | 600 whole-frame (PR's viewport-only count: 16) | yes | PASS for fps; motion is sub-mm, so the viewport is mostly static |
| PR #52 B-218 | 60/1 | 330 / 5.5 s | 330 | yes: sim 0.483→1.483→2.483 s at 1 s steps ([tile](evidence/r11-claude/video-B218-realtime-tile.png)) | PASS |
| PR #52 D1 | 60/1 | 480 / 8.0 s | 480 | yes ([tile](evidence/r11-claude/video-D1-realtime-tile.png)) | PASS |
| PR #52 D1-viz | 60/1 | 300 / 5.0 s | **92** (≈18 distinct/s) | n/a (sampled steady frames) | FAIL as 60 fps motion; the PR itself shows the shortfall |
| PR #45 load precision | **25/1** | 300 / 12.0 s | **25** (≈2 distinct/s) | not verifiable (no clock overlay) | FAIL. 25 fps, nearly static grey silhouettes ([frame](evidence/r11-claude/video-pr45-load-frame.jpg)) |
| PR #47 planar | **25/1** | 300 / 12.0 s | 140 (≈12/s) | not verifiable | FAIL. Not 60 fps; the browser capture loops the trajectories |
| committed `test/results/artifacts/D1-side-by-side.mp4` | **8/1** | 32 / 4.0 s | 32 | no | FAIL. `script/ci/record_demo.sh d1` does not record anything new: it copies this 8 fps file to `.demo-artifacts/demo.mp4`, so the README PR-video recipe yields an 8 fps clip |

### Gaps and fixes (most severe first)

1. **The README PR-video path cannot produce 60 fps.** `script/ci/record_demo.sh d1` copies the stale 8 fps `test/results/artifacts/D1-side-by-side.mp4`, and `carry` mode encodes at `-framerate 24`. Fix: point both modes at `src/script/record_law_videos.py` (60 Hz clock, PR #52), regenerate or delete the 8 fps committed artifact, and make the script fail when ffprobe ≠ 60/1.
2. **PRs #45 (load precision) and #47 (planar) have 25 fps browser captures** without a sim clock, and #45 has about 2 distinct frames/s. Fix: re-record both through `record_law_videos.py` at 60 Hz with a clock overlay, and attach them with an ffprobe and mpdecimate table.
3. **Planar chassis does not match Isaac's mechanism and interface.** Fix: add a lane that overwrites a free body's planar velocity each step (gz `VelocityControl` or a probe `WorldLinearVelocityCmd`/`AngularVelocityCmd` with gravity off), driven from a ROS 2 `/cmd_vel` subscriber like `cmd_vel_planar_standalone.py`, and assert twist integration against it.
4. **A-212 and D1 results keep only summaries, not time series.** The law grader therefore cannot re-derive settling or drift from committed data, and I needed a wrapper to get the rows. Fix: store a decimated q(t) per stiffness in the result JSON, as `A-212-load` and `planar-drive` already do.
5. **A-212 high-k disagreement with Isaac (−61 % at 1e6) and Isaac's damping dependence** are reproduced by neither law lane. This is documented as PhysX-specific. Keep it as "not effect-consistent", not as agreement.
6. **The load-precision item does not measure payload penetration or gap.** Isaac's `payload_gap_mm` has no counterpart. Fix: report payload z minus platform top, like Isaac.
7. Minor: PR #52 says Gazebo Harmonic "8.15.0", but `gz sim --versions` in the image built from main reports 8.11.0, as do the result files.


# Inventory: isaac_physics_test -> gazebo_physics_test, mujoco_physics_test (static read)

Reference: `isaac_physics_test` @ 30e8324. Targets:

- `gazebo_physics_test` @ b0af414: Harmonic, DART default, bullet-featherstone lane, gz-sim system plugin probe
- `mujoco_physics_test` @ ec197b7: mujoco 3.12

Status codes are as in inventory-sim.md: CODE means the code exists but I did not run it. "Ref" means the target holds a copy of the Isaac JSON under `test/isaac_ref/`.

## 1. Scripts (`src/script/`)

| Isaac file | What it is | gazebo_physics_test | mujoco_physics_test |
|---|---|---|---|
| exp_l25_sag_sweep.py | A-212 sag = mg/k sweep | CODE `exp_l25_sag_sweep.py`, `results/A-212.json`, ref | CODE (same names) |
| exp_multijoint_sag.py | A-227 additive 3-link sag | CODE, ref | CODE, ref |
| exp_traj_tracking.py | A-216 sine-tracking RMS ~1/k | CODE, ref | CODE, ref |
| exp_drive_limits.py | A-219 effort cap + hard position limit | CODE, ref | CODE, ref |
| exp_revolute_gain_scaling.py | A-189 deg->rad gain applied once | CODE, ref. The law is USD-specific; the target tests the analogue | CODE, ref |
| exp_l2_kinematic_substitution.py | B-215 kinematic hold | CODE, ref | CODE, ref |
| exp_l2_carry_speed_limit.py | B-218 friction carry per-tick limit, launch, teleport carries nothing | CODE, ref | CODE, ref |
| exp_l2_push_dynamic.py | B-220 kinematic pushes dynamic one-way | CODE, plus `common/b220_teleport.py` and `B-220-teleport.json` | CODE |
| exp_l2_loop_joint_boundary.py | C-221 rigid seam give + `artic` variant (SIGSEGV on 6.0.1, catchable on 6.2.0) | PARTIAL: `weld` seam only. The **artic variant is not exercised**; it is mentioned only in laws.py | PARTIAL: equality-weld only. `C-221-artic.json` ref is pinned but no artic run |
| exp_l2_base_carries_arm.py | C-229 negative result (hierarchy does not carry a floating articulation) | CODE, ref incl. `C-229-hierarchy-6.0.1.json` | CODE, ref `C-229-usd-child-6.0.1.json` |
| exp_l25_dynamic_interaction.py (`push`, `carry`, `viz`) | D1, D2, D1 viz | CODE (all 3 modes -> D1/D2/D1-viz results) | CODE |
| exp_visual_metric_acceptance.py | #209 rendered frame non-black + pose and bbox contract | CODE `results/209.json` | CODE |
| exp_modela_usd_stability.py | #94 Model A forklift 6 kinematic cubes | CODE `exp_modela_stability.py` | CODE |
| exp_drive_precision_load.py | #184 L3/L2.5 precision under external contact load | CODE `results/A-212-load.json` (k = 1e5, 5e3 at dt 1e-4) | CODE `A-212-load.json` |
| exp_sag_livestream.py | A-212 scene watched live over WebRTC | CODE `exp_sag_livestream.py` + `doc/experiments/SAG_LIVESTREAM.md` | CODE + `scenes/a212_livestream.xml` |
| cmd_vel_planar_move.py / cmd_vel_planar_standalone.py | Chassis SE(2) slide: per-step base velocity override from live ROS `/cmd_vel` (ADR-0001/0002) | **PARTIAL**: `exp_planar_drive.py` integrates a fixed twist profile through a prismatic-prismatic-revolute servo chain with gravity off. **No `/cmd_vel` subscription, no live teleop, no contact with ground or obstacles** | **PARTIAL**: same idea (slide-slide-hinge). No `/cmd_vel` |
| cmd_vel_planar_standalone_l2.py | L2 kinematic SE(2): integrate cmd_vel into pose, `set_world_pose` | PARTIAL (servo-chain pose tracking only) | PARTIAL |
| move_openbase_planar.py / move_openbase_planar_standalone.py | Fixed CMD_VX/VY/WZ velocity override on a dynamic base with collision | PARTIAL (no dynamic-body velocity-override variant; no ground contact) | PARTIAL |
| velocity_test.py | OpenBase rim joints in velocity drive (Model B wheel dynamics) | MISSING. `probe_velocity_semantics.py` (P0) probes joint velocity semantics, not wheeled locomotion | MISSING (same P0) |
| poc59_articulation_bypass_wip.py | PoC: velocity bypass on a full mecanum articulation | N/A-acc (WIP, PhysX dynamic_control specific) | N/A-acc |
| forklift_blocky_driver_wip.py | WIP Model A-hybrid forklift driver | N/A-acc (WIP fixture; #94 covers Model A stability) | N/A-acc |
| repro_artic_kinematic_loopjoint_sigsegv.py | PhysX crash reproducer | N/A-acc only if the **artic-variant law** (floating articulation welded to kinematic anchor) is run. Currently it is not, so the C-221 artic row is MISSING | same |
| diag_graph_bridge.py / diag_usd_loop.py / diagnose_inkit.py | Isaac crash bisection and in-kit diagnostics | N/A-acc (Kit/OmniGraph-specific debugging) | N/A-acc |
| sim_version.py | Records engine version in results | CODE `common/engine_version.py` | CODE |
| standalone_common.py / viz_render.py | Shared helpers, RTX render + MP4 | CODE `common/*`, `common/visual.py`, `record_law_videos.py` | CODE `common/render.py`, `tools/record_law_videos.py` |

## 2. Scene

| Isaac | gazebo_physics_test | mujoco_physics_test |
|---|---|---|
| `src/scene/warehouse_pushback.yaml`: openbase (holonomic) + push-back fixture + 3 pallets (variant color) + sensor list | MISSING in the physics repo. It lives in the sim repo (`gazebo/example/warehouse_pushback.yaml`) with a **diff-drive** robot on `/cmd_vel`, not holonomic; acceptable as a sim example | MISSING in the physics repo. The sim repo (`mujoco/example/warehouse_pushback.yaml`) robot is a **passive freejoint body with no actuators**, so it cannot be driven by `/cmd_vel` |

## 3. Tests and verification scripts (`test/`)

| Isaac | What | gazebo | mujoco |
|---|---|---|---|
| integration/test_openbase_l2_smoke.py | kinematic target writable on an articulation | PARTIAL `test/integration/test_l2_gazebo.py` | MISSING (no integration dir; unit only) |
| integration/test_openbase_l2_stability.py | 4-item L2 pose stability (tracking, z-drift, NaN, multi-target) | PARTIAL (B-215 + #94 cover pieces) | PARTIAL (same) |
| verify_collision_import.py / verify_import_fidelity.py / verify_urdf_mesh_collision_path.py | URDF->USD importer fidelity (collision boxes, inertia, mesh approx) | N/A-acc: asset conversion is a separate layer by decision | N/A-acc |
| verify_decomp_pocket.py | Convex decomposition keeps a functional pocket (probe enters slot) | **MISSING**, N/A rejected: an engine-side collision behaviour | **MISSING**, N/A rejected: MuJoCo makes every mesh convex, so this is the most relevant engine difference and is untested |
| verify_pallet_entry_map.py / verify_real_pallet_insertion.py / verify_real_asset_collision.py | Fork tunnel raycast map; fork insertion depth vs collider approximation on a real pallet | **MISSING** (N/A rejected: core forklift contact use case) | **MISSING** (same) |
| gen_review_pdf.py | Consolidated review document (table per experiment, JSON sha256, command) | PARTIAL: `doc/COMPARISON.md` + `doc/experiments/charts/*.md` (no per-item sha/command page) | PARTIAL (same) |
| unit/pytest/test_render_settings.py (listed in README; absent from tree) | — | n/a | n/a |
| Result data: `.prove-*`, `.reval-6.2.0/*`, `.l2-*`, `.l25-*`, `.sag-*`, `.drive-*` | Isaac numbers | CODE copies in `test/isaac_ref/` (17 files + SHA) | CODE (18 files + SHA) |
| `.o3dyn-pockets`, `.pallet-entry-map*`, `.verify-*`, `.proto/*`, `.sag-live-*`, `.revolute-gain-scaling` | collision/import/proto data | MISSING (follows from the missing verify scripts) | MISSING |

## 4. Docs

| Isaac | gazebo | mujoco |
|---|---|---|
| README (+zh-TW/zh-CN/ja), repo structure, running experiments | CODE | CODE |
| `SOURCE.md` (provenance) | PARTIAL (`test/isaac_ref/SHA`) | PARTIAL |
| `doc/experiments/REPRODUCE.md` §1 env spin-up, §2 table, D-region conclusion, §3 visual confirm D1 | CODE (per-item sections + Isaac-matched lane) | CODE |
| ADRs 0001 SE(2) slide, 0002 cmd_vel teleop, 0003 two-track, 0004 Model A-hybrid, 0006 per-sensor yaml, 0008 L2/L3 vocabulary, 0010 devkit, 0021 physics levels on articulations | **MISSING** (no ADR dir; vocabulary used implicitly in laws.py) | **MISSING** |
| `src/doc/CONTEXT.md` (glossary: Model A/B, L2/L2.5/L3) | MISSING | MISSING |
| Target additions | `doc/COMPARISON.md`, charts per item, `VIDEOS.md`, Isaac-matched lanes (explicit-pd / native-spring), physics probe plugin | same, minus the plugin |

## 5. CI

| Isaac | gazebo | mujoco |
|---|---|---|
| py-compile + ci-rollup | CODE + unit (laws sha256 check) + plugin-build + commit-attribution | CODE + unit + commit-attribution |
| (no experiment run in CI) | no experiment run in CI | no experiment run in CI |

## Ranked gaps (physics)

1. **The planar chassis is not the Isaac capability.** Isaac drives OpenBase from live ROS `/cmd_vel`, as a per-step velocity override on a dynamic body with contact and as an L2 kinematic pose integration. Both targets only servo a gravity-free P-P-R joint chain along a scripted twist.
   Fix: add `exp_planar_cmd_vel.py` per engine with two lanes. (a) velocity override on a free dynamic base resting on the ground (gz `VelocityControl`/`PlanarMove`-style system; mujoco `qvel` write each step). (b) kinematic pose integration. Subscribe `/cmd_vel` through the sim repo's ROS bridge. Record tracking error vs integrated twist, plus z-drift while in contact.
2. **No collision-approximation and fork-insertion experiments.** These are `verify_decomp_pocket`, `verify_real_pallet_insertion` and `verify_pallet_entry_map`. For MuJoCo (convex-only meshes) this is the largest uncharacterised difference from Isaac.
   Fix: port with a primitive U-channel and pallet mesh. Report probe entry depth for hull vs decomposition (gz: mesh collider in DART/bullet; mj: convex hull vs multi-geom decomposition).
3. **The C-221 artic variant is not run.** Fix: build a floating multibody welded to a kinematic anchor in each engine and record whether it crashes, raises, or reports give.
4. **No `warehouse_pushback` physics scene.** The MuJoCo sim example robot has no actuators. Fix: give the mujoco robot wheel or planar actuators wired to `/cmd_vel`, and add a pushback-contact experiment (robot pushes pallets into the fixture).
5. **ADRs and CONTEXT glossary missing.** Fix: port ADR-0001/0002/0003/0004/0008/0021 as engine-specific notes (what L2/L2.5/L3 map to: gz kinematic link / joint servo; mj mocap / position actuator).
6. **Model B wheel dynamics (`velocity_test.py`) missing.** Fix: a velocity-driven wheel joint experiment (rim speed vs commanded, slip).
7. **mujoco has no integration tests.** Fix: add an integration test that runs one experiment end to end in the sim container in CI.
8. **No experiment runs in CI** for any of the three repos. Fix: run at least A-212 and B-215 in CI (cheap) to catch regressions in results.


## Process rules on recent PRs (step 4)

Range: sims #8 onward, viewers #6 onward, physics #11 onward (all states). Sources: `gh pr list --json closingIssuesReferences,body`, `gh api pulls/N/commits`, `gh pr diff` filtered for added comment lines in code files (md/json/yaml/sdf/xml/evidence excluded, shebang/SPDX excluded). Videos downloaded from the PR bodies and checked on core.cyc-nuc-001 with `ffprobe` (`avg_frame_rate`) and `ffmpeg -vf mpdecimate` (default thresholds).

| Repo | PR | Linked issue | Commits | Added code comments | Video on PR | 60 fps proof | Tables + charts | Verdict |
|---|---|---|---:|---:|---|---|---|---|
| gazebo | #8 archive verification | none | 1 | 0 | n/a (docs) | n/a | n/a | FAIL: no issue |
| gazebo | #9 verify viewer RC1 | none | 2 | 0 | yes | none | n/a | FAIL: no issue |
| gazebo | #11 warehouse push-back | #10 | 2 | 0 | yes | **no**: measured 25/1, 84 distinct frames in 12.0 s = **7.0 distinct fps** | n/a | FAIL: video not 60 fps |
| gazebo | #13 viewer fps probe | #12 | 6 | 0 | yes | 60/1, 502 distinct / 10 s = 50.2 fps (PR reports the same) | yes | PASS |
| mujoco | #8 archive verification | none | 1 | 0 | n/a (docs) | n/a | n/a | FAIL: no issue |
| mujoco | #9 verify viewer RC1 | none | 2 | 0 | yes | none | n/a | FAIL: no issue |
| mujoco | #11 warehouse push-back | #10 | 4 | 0 | yes | **no**: measured 24/1, 46 distinct frames in 12.75 s = **3.6 distinct fps** | n/a | FAIL: video not 60 fps |
| mujoco | #13 viewer fps probe | #12 | 6 | 0 | yes (2 clips) | 60/1; 46.6 distinct fps default (clip 1), lossless clip 3.1 default / 57.2 zero-threshold (explained in PR) | yes | PASS |
| gazebo_web_viewer | #6 license | none | 1 | 0 | n/a (license) | n/a | n/a | FAIL: no issue |
| gazebo_web_viewer | #7 verification evidence | none | 1 | 0 | yes | **no**: 24/1, 36 distinct / 9.96 s = 3.6 fps | n/a | FAIL: no issue, video not 60 fps |
| mujoco_web_viewer | #6 verification archive | none | 1 | 0 | yes | **no**: 24/1, 61 distinct / 9.96 s = 6.1 fps | n/a | FAIL: no issue, video not 60 fps |
| gazebo_physics_test | #11..#43 (17 per-item doc PRs) | each one | 1-2 | 0 | yes (pre-R10 clips) | none in body | table + charts yes | PARTIAL: clips predate the 60 fps rule, superseded by #52 |
| gazebo_physics_test | #45 load precision | #44 | 4 | 0 | yes | none in body | yes | PARTIAL: no fps proof |
| gazebo_physics_test | #47 planar chassis | #46 | 4 | 0 | yes | none in body | yes | PARTIAL: no fps proof |
| gazebo_physics_test | #49 A-212 live viewer | #48 | 2 | 0 | yes (12 s) | none in body | chart yes | PARTIAL: no fps proof |
| gazebo_physics_test | #52 60 fps law clips | #51 | 7 | 0 | yes | yes | yes | PASS |
| gazebo_physics_test | #53 "sync COMMISON roll-up" | #50 | 1 | 0 | none | none | **no table/chart in body** | FAIL: roll-up rewrite (+1167/-1203) outside a milestone PR, body says the comparison was synced from an unmerged MuJoCo merge preview ("final comparison pending"), typo in title |
| mujoco_physics_test | #11..#43 (17 per-item doc PRs) | each one | 1-2 | 0 | yes (pre-R10 clips) | none in body | yes | PARTIAL: superseded by #51 |
| mujoco_physics_test | #45 load precision | #44 | 5 | 0 | yes | none in body | yes | PARTIAL: no fps proof |
| mujoco_physics_test | #47 planar chassis | #46 | 5 | 0 | yes | none in body | yes | PARTIAL: no fps proof |
| mujoco_physics_test | #49 A-212 stream | #48 | 2 | 0 | yes | none in body | yes | PARTIAL: no fps proof |
| mujoco_physics_test | #51 60 fps law clips | #50 | 5 | 0 | yes | yes | yes | PASS |

Findings
- No PR in range added code comments; commits are small, test-first (`test:` then `feat:`/`fix:`), with TDD logs in the bodies.
- 7 PRs have no linked issue (gazebo #8 #9, mujoco #8 #9, gazebo_web_viewer #6 #7, mujoco_web_viewer #6).
- The screen-related warehouse push-back PRs (gazebo #11, mujoco #11) and the viewer evidence PRs carry 24-25 fps clips with 3.6-7 distinct frames/s. They break the 60 fps real-time rule and should be re-recorded with the #13 probe method.
- gazebo_physics_test #53 is a 1-commit roll-up rewrite of the comparison, copied from an unmerged MuJoCo merge preview, with no table or chart in the body: it violates "only milestone PRs aggregate" and "physics PRs carry tables + charts".


## Evidence


Other files: 
