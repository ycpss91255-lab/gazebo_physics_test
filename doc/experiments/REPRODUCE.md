# Reproduce Gazebo physics experiments

Build the experiment image from the repository root. The base is
`ghcr.io/ycpss91255-lab/gazebo-sim:v0.1.0-rc3@sha256:2141c97a6a50c054ae38cdd73dc0445cbd80288840f27332f0e9fa8d47899646`.
It supplies Gazebo Sim 8.16.0, gz-physics 7.9.0, gz-transport 13.7.1,
gz-msgs 10.4.0 and gz-launch 7.1.2. The experiment layer adds the probe
build tools, Pillow, FFmpeg and the Jazzy bridge from the 2026-11-16 snapshot.
The base no longer includes `ros_bridge`. Only `planar-cmd-vel` needs
`ros_gz_bridge/parameter_bridge` from the Jazzy snapshot. CI checks for
that executable before running the suite. Only the planar publisher and
bridge source Jazzy. The rc3 `/usr/bin/gz`
wrapper handles `libd3d12core.so` when `GALLIUM_DRIVER=d3d12`.
No harness `LD_PRELOAD` workaround is needed.

```bash
export PHYSICS_OWNER=gazebo_physics_test-145
export PHYSICS_IMAGE="gzws/$PHYSICS_OWNER:rc3"
docker buildx build --builder gazebo_ws --load --label ws=gazebo_ws --label "owner=${PHYSICS_OWNER:?}" \
  --tag "$PHYSICS_IMAGE" - < script/ci/experiments.Dockerfile
export PHYSICS_BASE=$(awk 'NR == 1 {print $2}' script/ci/experiments.Dockerfile)
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
in_gazebo() {
  : "${ROS_DOMAIN_ID:?Set an unused nonzero domain other than 73}"
  export GZ_PARTITION="physics-$(cat /proc/sys/kernel/random/uuid)"
  docker run --rm --label ws=gazebo_ws --label "owner=${PHYSICS_OWNER:?}" \
    -e PHYSICS_HOST -e PHYSICS_GPU -e PHYSICS_RENDERER \
    -e ROS_DOMAIN_ID -e ROS_AUTOMATIC_DISCOVERY_RANGE -e GZ_PARTITION \
    --device /dev/dxg -v /usr/lib/wsl:/usr/lib/wsl:ro \
    -e GALLIUM_DRIVER=d3d12 -e LD_LIBRARY_PATH=/usr/lib/wsl/lib \
    -e PHYSICS_IMAGE="$PHYSICS_BASE" -e PHYSICS_FFMPEG -v "$PWD:/work" -w /work --entrypoint bash "${PHYSICS_DOCKER_IMAGE:-$PHYSICS_IMAGE}" \
    -ec 'exec "$@"' bash "$@"
}
in_gazebo cmake -S src/plugin/physics_probe -B build
in_gazebo cmake --build build --parallel 2
```

These flags target headless WSL2. Set an unused `ROS_DOMAIN_ID` before
each invocation. Verify `in_gazebo xvfb-run -a glxinfo -B` reports
`D3D12 (NVIDIA GeForce RTX 5070 Ti)` on the reference workstation.
Set `PHYSICS_RENDERER`, `PHYSICS_GPU` and `PHYSICS_HOST` to the measured
renderer, host GPU and workstation label. The local image tag launches
the experiment layer. Results record the immutable Gazebo base reference.

The mount must allow the image user to write the build and output directories. Gazebo Sim 8.11.0 publishes link-pose changes above a 1 µm translation threshold. Physical pose residuals below that threshold appear as `< 1e-6 m (readback floor)` in the result. Numeric readbacks remain available for grading and diagnosis. Joint coordinates resolve the constrained motion independently of ECM pose publication. The runner allocates a new `GZ_PARTITION` for each world. Each driver writes its result even when a physical check fails and returns exit status 1 for a failed check.

```bash
in_gazebo python3 src/script/run_all.py --out-dir test/results
```

Reserve ROS domain 73 for the `mujoco_ros_io` default. The CI experiments script and planar command driver draw from 1–101, skipping 73. The planar batch uses a distinct domain per case. Setting `ROS_DOMAIN_ID=73` for the CI script or passing `domain=73` to `run_case()` fails before launch. For drivers that inherit `ROS_DOMAIN_ID`, choose an unused nonzero domain other than 73.

Run an individual experiment with the command in its section using the same `in_gazebo` function.

## Run environment

Gazebo drivers use `common.schema.run_env()` to record execution metadata in
the top-level `run_env` object. Set `PHYSICS_IMAGE` and, when known,
`PHYSICS_HOST`, `PHYSICS_GPU` and `PHYSICS_RENDERER` to portable labels.
Pass these variables into the container along with `ROS_DOMAIN_ID`,
`ROS_AUTOMATIC_DISCOVERY_RANGE` and `GZ_PARTITION`. Use an unused nonzero
domain, localhost discovery and a unique partition per run.

The driver reads `gz_sim` and `gz_physics` from the same native packages
as `engine_version`. It also records `gz_transport` and `gz_msgs` when their
installed packages expose upstream versions. Archived results retain
their original versions. TB3 stores workstation details in
`run_env.workstation` and mirrors the group and repeat order in
`run_env.groups[].runs[]`.

The outer identifiers describe the launch environment. Planar trials use
their own `run_env.cases` entries keyed by case name or video shot title.
Each entry records the actual `ros_domain_id` and `gz_partition`.
Publisher timestamps stay in `measurements.cases[].publish_sim_time_ns`.
Replay drops only the top-level `run_env` before comparing results. Keep
prescribed inputs in `params` and observations in `measurements`, including
when adding a driver or an Isaac-matched variant.

## P0

```bash
in_gazebo python3 src/script/probe_velocity_semantics.py --out test/results/P0.json
```

The 2 s motion phase samples while the plate is moving. The velocity-bearing lanes in P0, B-215, B-218 and B-220 overwrite a free gravity-disabled link's pose and velocity before every step. The link has 10⁶ kg mass and 10⁵ kg·m² diagonal inertia. The probe transforms world velocity to the current link frame. The static teleport control commands pose alone. The P0 teleport bound uses full-travel displacement below 5%. The four G1 prismatic servo cross-checks also satisfy the velocity-travel band. B-220 measures a 0.202 mm G1 contact tracking error, so the contact items use G2 for acceptance. [Result](../../test/results/P0.json)

## A-212

```bash
in_gazebo cmake -S src/plugin/physics_probe -B build
in_gazebo cmake --build build --parallel 2
in_gazebo python3 src/script/exp_l25_sag_sweep.py --out test/results/A-212.json
```

Before each A-212 run, export an unused nonzero `ROS_DOMAIN_ID`, set `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, and export a unique `GZ_PARTITION`. The driver records the domain in `run_env` and assigns a separate Gazebo partition to each world. Each case's `trace` occupies one JSON line and records `time_s` and `position_m` after every step.

Generate the chart from the recorded result with Python and Matplotlib.

```bash
python3 tools/plot_a212.py test/results/A-212.json doc/experiments/charts/A-212-sag-time.png
```

Run each Isaac-matched command with its own unused ROS domain. Both record 600 steps per case at 1/60 s.

```bash
in_gazebo python3 src/script/exp_l25_sag_sweep.py --isaac-matched --matched-drive native-spring \
  --out test/results/isaac-matched/native-spring/A-212.json
in_gazebo python3 src/script/exp_l25_sag_sweep.py --isaac-matched --matched-drive explicit-pd \
  --out test/results/isaac-matched/explicit-pd/A-212.json
python3 tools/plot_a212.py test/results/isaac-matched/native-spring/A-212.json \
  doc/experiments/charts/A-212-sag-time-60hz.png \
  --explicit-pd test/results/isaac-matched/explicit-pd/A-212.json
```

The five stiffnesses give approximately 19.62, 9.81, 0.981, 0.1962, and 0.0981 mm of sag. The slope is −1, compared with −1.156 in the pinned Isaac sweep. At 1 MN/m, the numerical spread across four damping factors is far below 0.001 mm. The pinned Isaac recording gives 0.0379 mm at the highest stiffness and about 0.072 mm spread across its damping control. [Gazebo result](../../test/results/A-212.json) · [Isaac recording](../../test/isaac_ref/A-212-sag.json)

## A-212-load

```bash
export ROS_DOMAIN_ID=114
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
in_gazebo env ROS_DOMAIN_ID="$ROS_DOMAIN_ID" ROS_AUTOMATIC_DISCOVERY_RANGE="$ROS_AUTOMATIC_DISCOVERY_RANGE" \
  python3 src/script/exp_drive_precision_load.py --out test/results/A-212-load.json
```

Choose an unused nonzero ROS domain for each NUC run. The experiment records the domain in JSON and the runner assigns a unique Gazebo Transport partition. The world uses built-in box geometry and runs without external model files.

For each stiffness, the driver subtracts the payload's 0.1 m half-height from the probed payload center height and subtracts the platform's top height (its probed center plus 0.02 m). Gazebo reads both heights from published link poses. Isaac reads the payload center and computes its expected resting height as the settled joint coordinate plus 0.32 m. Gazebo reports steady and terminal gap magnitudes below 0.001 mm at the link-pose readback floor. Identical raw values can reflect a held pose publication. The result includes a 200 Hz trace and steady statistics computed from all 10,000 samples in the final second. The maximum absolute steady gap must be at most 1 mm. The raw terminal sample is compared with the exact gap in the pinned Isaac 6.2.0 result. See the [payload gap chart and reference results](charts/A-212.md#a-212-load--payload-gap).

For the 60 fps real-time clip, run `python3 src/script/record_law_videos.py --item A-212-load --out <output-directory>` in the [video image](VIDEOS.md#record-locally), with another unused nonzero ROS domain and localhost discovery.

## A-227

```bash
in_gazebo python3 src/script/exp_multijoint_sag.py --out test/results/A-227.json
```

Three 5 kg links produce 29.43, 19.62, and 9.81 mm of sag. The tip error is 58.86 mm. Stepping the bottom target to 0.5 m temporarily disturbs the other joints. [Result](../../test/results/A-227.json)

## A-216

```bash
in_gazebo python3 src/script/exp_traj_tracking.py --out test/results/A-216.json
```

The driver uses a 0.1 ms step and true critical damping. It records the step transient, two sine cycles, the RK4 reference, and three runs at the middle stiffness for repeatability. [Result](../../test/results/A-216.json)

## A-219

```bash
in_gazebo python3 src/script/exp_drive_limits.py --out test/results/A-219.json
```

The two high caps hold with 0.981 mm sag. The 49.05 N cap stalls at −2 m. The drive force is inferred from `m * (Δv / Δt + g)` using joint velocity samples at least 10 mm from both stops. The stalled case uses the free descent and the holding cases use the steady window. The inferred forces are 49.05 N during descent and 98.10 N during hold. The force-driven speed limit gives 0.30000001 m/s in the low-speed lane. The upper limit settles at 0.5 m. The iteration sweep is N/A for DART's direct Dantzig solver. Isaac's held droop is about 0.856 mm at the same load and its low-speed peak is 0.3267 m/s. [Gazebo result](../../test/results/A-219.json) · [Isaac recording](../../test/isaac_ref/A-219-limits.json)

## A-189

```bash
in_gazebo python3 src/script/exp_revolute_gain_scaling.py --out test/results/A-189.json
```

The per-radian and per-metre gain ratios are 1. Applied loads of 1 N·m and 10 N recover the configured stiffnesses of 800 and 180 from measured deflection. [Result](../../test/results/A-189.json)

## B-215

```bash
in_gazebo python3 src/script/exp_l2_kinematic_substitution.py --out test/results/B-215.json
```

The velocity-bearing free link and static teleport track the six-second translation and yaw under contact for all four shapes. The rotating-link regression checks this trajectory in the test image. Paired runs use the Isaac pusher damping of 0.5 s⁻¹. [Result](../../test/results/B-215.json)

## B-218

```bash
in_gazebo python3 src/script/exp_l2_carry_speed_limit.py --out test/results/B-218.json
```

The 0.2 m cube matches the Isaac payload. With width equal to height, μ = 1 reaches the moment-balance tipping threshold. The Coulomb slip and critical-speed checks apply at μ = 0.2 and 0.5. Their measured carry/fall brackets are 1.9737–2.0257 and 3.0386–3.1207 m/s, both narrower than 5% of predicted critical speed. A matched damping control repeats the sweep with 0.05 s⁻¹ linear damping.

The trace records the first sample with an absolute centre separation greater than 0.9 m, the first loss of established top contact after that footprint loss, the first sample more than 10 mm below the payload’s resting centre height, and final displacement at the end of the sweep. Gazebo and MuJoCo measure event times from the start of carrier motion after warmup. In the μ = 1 cases, tipping requires an absolute pitch greater than 10° at first footprint loss. If the payload keeps its full footprint on the plate, the classifier uses the peak absolute pitch over the trace. The Isaac recording has no orientation data. The plate trailing edge sits 1.0 m from its centre. The 1.1 m in the predicted slip limit is the specification's effective length. At μ = 0.5 and 0.6 m/s static teleport yields zero horizontal excursion during full-footprint support. The payload later tips, gains backward velocity while touching the plate edge, and lands with a final excursion of −0.249 m. This is 8.3% of plate travel. Only the supported phase contributes to B-218's 5% teleport gate. [Result](../../test/results/B-218.json)

Record the two velocity-bearing lanes from the ogre2 camera after building the probe. The camera runs with EGL and software OpenGL. The 60 fps video shows the 0.9× and 1.1× critical-speed cases at μ = 0.5 in sequence.

```bash
bash script/ci/record_demo.sh
```

The carry video is written to `.demo-artifacts/demo.mp4`.

## B-220

```bash
in_gazebo python3 src/script/exp_l2_push_dynamic.py --out test/results/B-220.json
```

G2 tracks within the ECM readback floor, moves the cube 1.216 m and peaks at 0.400 m/s. Its paired 0.2 s⁻¹ damping run travels 1.216 m. The G1 servo's contact tracking error is 0.202 mm, with catch-up velocity after contact. Static-model teleport and the single non-static pose overwrite with zero commanded velocity both move the cube about 3 µm. Both teleport controls record 1,001 contact samples and up to 0.100 m of x-interval overlap. The integrated magnitude of the contact-normal wrench is approximately 4.91 N·s in both, compared with 15.12 N·s for the undamped G2 push. That unsigned integral measures contact activity. Cube displacement supplies the direct response evidence. Isaac and MuJoCo teleport move the cube about 1.19 and 1.21 m in their law/reference lanes. [Result](../../test/results/B-220.json)

### Pose-only engine and timestep attempts

```bash
in_gazebo env PYTHONPATH=src/script python3 -m common.b220_teleport \
  --out test/results/B-220-teleport.json
```

Harmonic in this image ships Bullet Featherstone 7.9.0 and selects it with
`--physics-engine gz-physics-bullet-featherstone-plugin`. The CLI rejects
`--engine-plugin`. Each configuration measures a static plate and a gravity-disabled
10⁶ kg free plate in separate lanes of the same world. Both receive only `WorldPoseCmd`.
The cube has 0.2 s⁻¹ linear damping. Displacement is measured over the five-second push
from the settled baseline at one second. At 60 Hz the 2 m sweep advances 6.667 mm
per tick. The 240 Hz run inserts three evenly spaced positions between those ticks,
and the 1 ms and 0.25 ms runs use the same continuous 0.4 m/s schedule.

Static Bullet Featherstone at 1 ms is the Gazebo pose-only displacement result.
It travels 1.180403 m, 1.08% below Isaac's 1.193331 m. The static plate's reported
speed is zero, its maximum position error is 61 nm, and the cube reaches 0.400007 m/s
and finishes at 0.150000 m in height. The 60 Hz static Bullet Featherstone run travels
0.090317 m. The dynamic 1 ms Bullet Featherstone plate reaches 58.8 m/s during
contact and moves the cube 1.679249 m despite receiving only pose commands.

The DART trials configure the FCL, Bullet, ODE, and DART collision detectors and
Dantzig or PGS solvers. The surface trials request `soft_cfm=0` and `soft_erp=0.8`
under both `contact/ode` and `contact/bullet`, plus `max_vel=10` and `min_depth=0`
under `contact/ode`. DART's collision construction reads the friction settings
but does not read these surface contact fields. The ODE/Dantzig surface trial
reproduces the default 1 ms DART displacements. Bullet/PGS gives the largest DART
displacement at 0.924 mm. [DART integration source](https://github.com/gazebosim/gz-physics/blob/gz-physics7_7.6.0/dartsim/src/SDFFeatures.cc#L890)

The displacement comparison uses the pinned Isaac reference JSON. Its `drive_api`
field describes a kinematic target. The Gazebo trial tests the pose-only recipe
directly and shares the Isaac geometry, sweep and reference displacement. The
[attempt measurements](../../test/results/B-220-teleport.json) give both displacements
for all ten configurations.

## Planar chassis via ROS 2

```bash
export PHYSICS_OWNER=gazebo_physics_test-106
in_gazebo python3 src/script/exp_planar_cmd_vel.py --out test/results/planar-cmd-vel.json
in_gazebo python3 src/script/record_law_videos.py --out .demo-artifacts/planar --item planar-cmd-vel
```

Use a Jazzy image with Gazebo Harmonic, `ros-jazzy-ros-gz-bridge`, and the probe built as above. The recording also requires ogre2 headless rendering, FFmpeg, Pillow and DejaVu Sans. Each trial allocates a nonzero ROS domain, uses localhost discovery, and assigns a unique Gazebo partition. Its result records both identifiers and the publisher timestamps.

The experiment writes the result JSON and exits 1 when any graded law or check fails. The recorded trials pass all four integrated-twist laws and all 14 contact, settling and publication checks.

The 0.15 m tall box drops under gravity from a center height of 0.100 m onto the floor. The external publisher waits at least one simulated second and sends the trial twist at 10 Hz. Both surfaces use `mu=mu2=0` to avoid sliding drag while retaining normal contact. The probe checks ground contact and center height in the final 0.25 s before the command and throughout the four-second command interval. [Results and chart](charts/planar-cmd-vel.md)

## C-221

```bash
in_gazebo python3 src/script/exp_l2_loop_joint_boundary.py --out test/results/C-221.json
```

DART’s fixed-link tree and detachable loop weld held the 0.6 m offset with static give below the 1 µm ECM readback floor across 1, 10, 100 and 1000 kg. The spring seam gave 0.981, 9.809 and 98.097 mm for 1, 10 and 100 kg at 10 kN/m. The impulse and smooth ramp runs record G1 anchor tracking from its prismatic joint alongside the seam measurements. The attachment comparison retains G1 because the read-back verifies anchor motion across masses and topologies. [Result](../../test/results/C-221.json)

## C-229

```bash
in_gazebo python3 src/script/exp_l2_base_carries_arm.py --out test/results/C-229.json
```

The jointed arm followed its pivot. The G1 base retains physically driven acceleration, and generalized joint readback verifies the commanded motion in each acceleration and stiffness case. At 5 m/s² the acceleration peaks were 0.003969 and 0.0003997 rad for 1 and 10 kN·m/rad. The independently simulated nested arm travelled 0 m under the world-prismatic servo and 2.5 m when the parent model was teleported. [Result](../../test/results/C-229.json)

## D1

```bash
in_gazebo python3 src/script/exp_l25_dynamic_interaction.py --mode push --out test/results/D1.json
```

The unloaded noFF lag is 8.000, 2.530, 0.800 and 0.253 mm at 10 kN/m through 10 MN/m. Loaded minus unloaded lag gives a back-off slope of approximately −1 in both lanes. The DART law scene uses zero additional velocity damping on the cube, so the measured resistance is ground friction. Isaac’s coarse implicit-drive result reports maxima, and its feed-forward target was ineffective. [Gazebo result](../../test/results/D1.json) · [Isaac recording](../../test/isaac_ref/D1-l25-push.json)

## D2

```bash
in_gazebo python3 src/script/exp_l25_dynamic_interaction.py --mode carry --out test/results/D2.json
```

The payload remained on the carrier throughout delivery. Final lag is below 0.001 mm across gains and drive modes. The maximum noFF carrier error at 10 kN/m is about 37.42 mm. The solver joint position resolves the small FF errors without the micrometre-scale granularity of the published link transform. The ODE integrates the loading in error coordinates with a 2 kg effective mass. Isaac’s coarse run instead shows 154–204 mm delivery lag from 100 kN/m through 10 MN/m. [Gazebo result](../../test/results/D2.json) · [Isaac recording](../../test/isaac_ref/D2-l25-carry.json)

## D1 visualization

```bash
in_gazebo python3 src/script/exp_l25_dynamic_interaction.py --mode viz --out test/results/D1-viz.json
```

D1 visual acceptance encodes an H.264 MP4 by default. It fails before simulation if the executable in `PHYSICS_FFMPEG` or, when unset, `ffmpeg` on `PATH` is unavailable.

Use `--mode viz --no-video` to run D1 visual acceptance without encoding the MP4. The JSON records `run_env.video_requested: false` and a null MP4 path. The sampled PNGs, GIF, and visual checks are still produced. The default MP4 plays the 32 sampled panels at 8 fps.

For a real-time D1 push clip, run `bash script/ci/record_demo.sh d1` with the [video image](VIDEOS.md#record-locally). To use a standalone FFmpeg binary, pass its path in `PHYSICS_FFMPEG`. The image still supplies ffprobe.

The ogre2 cameras follow the command from the side. Both panels use the same calibrated scale. The transport image timestamp selects the physics step and each view segments the blue near face and the green reference edge from the same image. The 32 samples per gain cover the unloaded and loaded steady windows in the law lane. The Isaac-matched lane uses the exact physics steps from the pinned Isaac trace, including warmup, for both telemetry and images. The 10 kN/m lane shows a 13–14 px gap and the 1 MN/m lane is nearly flush. Each panel shows the command, actual plate x, back-off, cube x and cube speed. The real-time D1 push recipe writes an H.264 MP4 to `.demo-artifacts/demo.mp4`. [Result](../../test/results/D1-viz.json) · [Committed video](../../test/results/artifacts/D1-side-by-side.mp4)

## Issue 209 visual and metric acceptance

```bash
in_gazebo python3 src/script/exp_visual_metric_acceptance.py --out test/results/209.json
```

The probe inventories 148 boxes, 5 diffuse materials and one camera from the ECM. The scene ambient substitutes for the dome and the directional key contributes the second light. The four forklift pieces match the authored bounding boxes and positions, and all four project into the camera frame. [Result](../../test/results/209.json) · [Frame](../../test/results/artifacts/209-frame.png)

## Issue 94 Model A

```bash
in_gazebo python3 src/script/exp_modela_stability.py --out test/results/94.json
```

The Gazebo primitive uses the specified rigid chassis links, world x/y/yaw joints and a 15 kg pallet. Chassis tracking is graded on DART’s generalized x, y and yaw. The measured G1 translation residual is below 10⁻⁶ m. The independently recorded ECM link-pose error peaks at about 1.13 µm, consistent with the translation publication threshold. The constrained z residual is reported at the readback floor. The pallet moves approximately 4.69 m and every dynamic body settles below 0.05 m/s. [Result](../../test/results/94.json)

## Isaac-matched lane

```bash
in_gazebo python3 src/script/run_all.py --isaac-matched
in_gazebo python3 src/script/exp_l2_carry_speed_limit.py --isaac-matched --out test/results/isaac-matched/B-218.json
```

The matched runs use the reference timestep, inputs and measurement windows for cross-engine diagnostics. The acceptance verdict comes from the law run. At dt = 1/60 s, Gazebo runs the native spring by default. The explicit PD control can oscillate or diverge. The resulting response remains specific to DART and its force and joint-limit implementation. Matched payload and cube damping is applied as a world-frame force proportional to velocity because DART ignores SDF velocity decay. The stage-only A-189 case uses SI gain read-back without a physics step. DART uses its native direct solver for A-219. The Model A asset is a primitive analog in both lanes.

### Gazebo drive controls at 1/60 s

```bash
in_gazebo python3 src/script/run_all.py --isaac-matched --matched-drive native-spring
in_gazebo python3 src/script/run_all.py --isaac-matched --matched-drive explicit-pd
```

The switches run A-212, A-227, A-216, A-219, C-229, D1 and D2 at the reference timestep. Add `--item A-212 --item A-227` to reproduce the initial pilots. Results go to `test/results/isaac-matched/native-spring` and `test/results/isaac-matched/explicit-pd`. Individual drive drivers accept the same switches. Bare `--isaac-matched` uses the native spring for the seven drive items. The superseded top-level drive recordings used a backward-Euler approximation that omitted external gravity and load terms. At 5 kN/m this biased the droop to 36.97 mm from the 19.62 mm equilibrium. Unstable explicit runs retain their diagnostic values and are excluded from percentage comparisons. The law commands retain their fine timesteps and existing explicit PD.

The native variant authors the spring reference, stiffness and damping with SDF joint-axis dynamics. DART exposes `Joint::setRestPosition` internally. The installed gz-physics 7.6.0 feature headers expose no spring-reference setter. Gazebo Sim 8.11.0 reads `JointAxis` during construction and passes `JointForceCmd` to `SetForce` during updates. Editing the ECM axis would leave the already-constructed DART spring untouched. [DART SDF construction](https://github.com/gazebosim/gz-physics/blob/gz-physics7_7.6.0/dartsim/src/SDFFeatures.cc#L122-L137) · [Gazebo joint construction](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L1834-L1856) · [Gazebo runtime force dispatch](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2343-L2362)

For a fixed spring reference `r`, DART supplies `k(r − q) − d qdot` implicitly. The probe adds only `k(q_target − r) + d qdot_target`. Adding the terms yields the commanded spring and damper equation for uncapped drives, including A-227's changing target, while leaving the feedback in DART's coupled implicit solve. No joint state is reset. A-219's two held cases compare equilibrium droop. Passive forces bypass the commanded-force cap, so capped transients and the 49.05 N stall have no native effort-clamp verdict. The comparison preserves the explicit PD results and records solver aborts where no numeric measurement exists.

The native pilots settle at 0.0981 mm for A-212 at 1 MN/m and 58.86 mm cumulative sag for A-227. These are +159.07% and −2.24% from the Isaac recordings, respectively. At 5 kN/m A-212 agrees within 1%. The high-gain A-212 discrepancy remains even when the drive is implicit because DART's static equilibrium follows mg/k. The native A-227 coupling peak for the middle joint is about 36.0 mm versus 45.2 mm in Isaac, so agreement on equilibrium does not imply agreement on the transient. [Comparison](../COMPARISON.md)

## VLP-16 LiDAR cost and cadence

Use the pinned rc3 experiments image above with Gazebo Sim 8.16.0,
gz-physics 7.9.0, hardware GL and a private cgroup. Its `/usr/bin/gz` wrapper
handles the D3D12 shutdown crash in [gazebo #82](https://github.com/ycpss91255-lab/gazebo/issues/82).
The harness leaves library preloading to the wrapper.
Set `ISAAC_TEST_MODELS` to the staged model root (default
`~/isaac_test_models`). The driver reads the VLP-16 profile directly and
reports `needs local models` if it is absent or unreadable.

Set `PERF_LOCK` to the shared workstation lock file `gazebo_ws/locks/perf-measure.lock`.
For WSL2 set `HOST_GPU` to the host GPU name, driver and memory. The recorded
local workstation used `NVIDIA GeForce RTX 5070 Ti, 617.14, 16303 MiB`.
Check each sensor launch in `run_env.launches` for exit code 0 and OGRE
renderer `D3D12 (NVIDIA GeForce RTX 5070 Ti)`. The zero-sensor control
does not require a rendering context.

```bash
PERF_LOCK="$HOME/gazebo_ws/locks/perf-measure.lock"
export LIDAR_OWNER=gazebo_physics_test-124
export PHYSICS_IMAGE="gzws/$LIDAR_OWNER:rc3"
export HOST_GPU ROS_DOMAIN_ID ISAAC_TEST_MODELS
docker buildx build --builder gazebo_ws --load \
  --label ws=gazebo_ws --label owner="$LIDAR_OWNER" \
  -t "$PHYSICS_IMAGE" - < script/ci/experiments.Dockerfile
lidar_gazebo() {
  docker run --rm --user 0:0 -e HOME=/tmp -e HOST_GPU --cgroupns=private \
    --label ws=gazebo_ws --label owner="$LIDAR_OWNER" \
    --device /dev/dxg -v /usr/lib/wsl:/usr/lib/wsl:ro -e GALLIUM_DRIVER=d3d12 \
    -e ISAAC_TEST_MODELS=/models -e ROS_DOMAIN_ID="${ROS_DOMAIN_ID:?}" \
    -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST -e GZ_PARTITION="vlp16-$(cat /proc/sys/kernel/random/uuid)" \
    -v "${ISAAC_TEST_MODELS:-$HOME/isaac_test_models}:/models:ro" \
    -v "$PWD:/work" -w /work --entrypoint bash "$PHYSICS_IMAGE" \
    -ec 'export LD_LIBRARY_PATH=/usr/lib/wsl/lib:$LD_LIBRARY_PATH
         exec "$@"' bash "$@"
}
export -f lidar_gazebo
lidar_gazebo cmake -S src/plugin/vlp16_observer -B build/vlp16
lidar_gazebo cmake --build build/vlp16 --parallel 2
flock "$PERF_LOCK" bash -c 'lidar_gazebo "$@"' bash python3 src/script/exp_vlp16_lidar_cost.py \
  --host local-workstation --host-gpu "$HOST_GPU" --observer build/vlp16/vlp16_observer \
  --out test/results/vlp16-lidar-cost.json
python3 tools/plot_vlp16_lidar_cost.py \
  test/results/vlp16-lidar-cost.json test/results/artifacts/vlp16-lidar-cost.png
```

The benchmark repeats fresh launches for 0, 1, 2 and 4 sensors seven times.
It lets the server pace 60 physics steps per simulation second at a real-time
factor of 1. Each measurement starts after all channels have returns and
at least 8 wall seconds and 2 simulation seconds of settling have passed.
The world statistics bracket at least 10 simulation seconds of scans. Every
launch has a separate ROS domain and Gazebo partition. Plot on the host with Matplotlib.

Keep the exclusive lock for the entire sweep and again for the entire recording.
Both scripts sample the first field of `/proc/loadavg` immediately before and
after each Gazebo run. Each entry in `run_env.launches` and the recording’s
proof JSON under `run_env` report `load_avg_1m_before` and `load_avg_1m_after`.
The sweep also records the 1, 5 and 15 minute
Linux load averages in `host_loadavg_before` and `host_loadavg_after`.
The first and last one-minute readings from `/proc/loadavg` also appear in
`run_env.load_avg_1m_before` and `run_env.load_avg_1m_after`. These readings
include the benchmark itself and other workloads on the Linux host.

Gazebo publishes a full-circle range image at each sweep time. The profile
sets 1,810 azimuth columns, 16 beams from −15° to +15°, a 1–100 m range and a
10 Hz sweep rate. Gazebo samples the geometry at the sweep timestamp. Isaac
models rotary firing during the sweep. The static workload follows the LiDAR-only room in
`bench_lidar.py`, published in [Isaac S4, issue #35, part 6](https://github.com/ycpss91255-lab/isaac_physics_test/issues/35#issuecomment-7372357646).
It uses a 180 × 180 × 0.5 m ground slab centered at (0, 0, −0.25), east and
west walls of 0.5 × 22 × 4 m centered at (±10, 0, 2), north and south walls
of 20 × 0.5 × 4 m centered at (0, ±11, 2), and a 2 m cube centered at
(4, 3, 1). Sensor `i` sits at (0, 0.4 × i, 1.5) m. The prediction is 10 sweeps per simulation second
per sensor and 10 × RTF sweeps per wall second. The observer hashes each
hit-bearing range image and uses sensor plus simulation stamp to count fresh
deliveries through identical returns. CPU cores are container CPU seconds
divided by wall seconds. NVML samples device-wide used memory on device 0 at
each statistics callback, including other applications. Gazebo process-group
DRM allocation counters are separate and unavailable through WSL2 dxg.
The result reports medians and full ranges, pooling per-sensor wall rates.

For the video, select a fresh ROS domain outside the sweep (for example 108).
Only this run adds a panning camera and colored surfaces. The server targets
quarter speed to allow rendering every physics step. The recorder requires
360 consecutive camera timestamps at the simulator's integer step of
16,666,666 ns. It projects every sixth azimuth column from the latest scan
onto the camera image, displays each frame on X11 and reads back the screen.
Playback advances one simulation step per frame at 60 fps. The JSON records
FFprobe and mpdecimate results. The TSV includes source hashes before the
overlay, screen hashes and sensor timestamps.

```bash
export ROS_DOMAIN_ID=108
flock "$PERF_LOCK" bash -c 'lidar_gazebo bash -e -c "$1"' bash '
  apt-get -o Dir::Etc::sourcelist=sources.list.d/ubuntu.sources -o Dir::Etc::sourceparts=- update
  DEBIAN_FRONTEND=noninteractive apt-get install --no-install-recommends -y python3-tk python3-pil.imagetk
  xvfb-run -a -s "-screen 0 960x540x24" python3 src/script/record_vlp16_scan.py \
    --observer build/vlp16/vlp16_observer --out build/vlp16-scan.mp4
'
cp build/vlp16-scan.json test/results/artifacts/vlp16-scan-proof.json
cp build/vlp16-scan.tsv test/results/artifacts/vlp16-scan-source.tsv
```

## Hosted experiment checks

The CI experiment job builds the physics probe in a Gazebo Harmonic image and runs the
law lane and standalone diagnostics. It writes fresh JSON to `.ci-experiments`.
The job summary gives the duration for each run and lists the fixture-dependent
counterparts as `needs local models`. The container receives no model mount.

```bash
bash script/ci/experiments.sh
```

Pass `--item A-212` to reproduce a single experiment. Each acceptance run must
pass the driver’s laws and preserve the committed verdict inventory. Numeric
observations allow the largest of 5% of the recording, 10% of the law prediction
or bound, and an absolute floor of 1e-8. The pose-only teleport diagnostic
compares trial displacements and checks the static Bullet lane against Isaac.
The articulation diagnostic compares seam traces with an absolute floor of 1 µm.

To compare two result directories, run
`python3 script/ci/rebaseline.py OLD NEW OUTPUT`. The summary lists boolean
law and check verdicts separately from inventory changes. Each compressed
CSV contains the old and new fields, absolute difference and absolute
difference divided by the magnitude of the old value. A change from zero
has an undefined relative difference, shown blank. Maxima use each field's
original units, including integer indices. Video proofs and report metadata
belong to their original recordings and are excluded from physics comparisons.

### Recreate the rc3 tables

Run the [local Model A batches](MODEL_A_LOCAL.md) in addition to the
other local drivers. For the repository-build sample use 10 blocking
and 8 CLI trials, without a post-CLI control. Use a separate build
directory for the 40/40 and 30/30 batches. Count the occurrences of
each trace SHA-256 in those two batches to reproduce `trace_counts`.
The [rc3 notes](rc3/README.md) describe the archived controls and the
two performance reports retained without remeasurement.

From the rc3 results checkout, regenerate the tables against the rc2
base with the following commands.

```bash
old=$(mktemp -d)
git archive aa214d6 test/results | tar -x -C "$old"
python3 script/ci/rebaseline.py "$old/test/results" test/results "$old/rc3"
diff -r "$old/rc3" doc/experiments/rc3 -x '*.png' -x '*.md' -x '*.json'
```

## Verification and comparison

```bash
PYTHONPATH=src/script python3 -m pytest -q test/unit
in_gazebo env PYTHONPATH=src/script python3 -m pytest -q test/integration
sha256sum --check test/laws.sha256
python3 tools/compare.py --peer /path/to/frozen/mujoco_physics_test/test/results
python3 tools/isaac_adapter.py A-212 --out /tmp/isaac-A-212.json
```

Review the [comparison report](../COMPARISON.md) for per-law verdicts and the [reference SHA](../../test/isaac_ref/SHA) for the pinned Isaac recordings.

## Vendor collision inventory

Run locally with the local USD conversions under
`$ISAAC_TEST_MODELS/converted/vendor-collision/<asset>/model.sdf` and their
relative OBJ files. The OBJ faces must reference vertex normals. The driver
validates the SDF, compares the file inventory and dimensions with Isaac, and
steps each static fixture 200 times with DART. It captures Gazebo's collision
entities at the final step, compares the geometry kinds with the mapped Isaac
collider kinds, and records simulator errors and exit status.

```bash
vendor_gazebo() {
  docker run --rm --ulimit core=0 --label ws=gazebo_ws --label "owner=$PHYSICS_OWNER" \
    -e ROS_DOMAIN_ID -e ROS_AUTOMATIC_DISCOVERY_RANGE -e GZ_PARTITION="vendor-$(cat /proc/sys/kernel/random/uuid)" \
    -e PHYSICS_HOST -e PHYSICS_GPU -e PHYSICS_RENDERER \
    -e PHYSICS_IMAGE="$PHYSICS_BASE" -e ISAAC_TEST_MODELS=/models \
    -v "${ISAAC_TEST_MODELS:-$HOME/isaac_test_models}:/models:ro" -v "$PWD:/work" \
    -w /work --entrypoint bash "$PHYSICS_IMAGE" \
    -ec 'exec "$@"' bash "$@"
}
vendor_gazebo cmake -S src/plugin/physics_probe -B build
vendor_gazebo cmake --build build --parallel 2
vendor_gazebo python3 src/script/exp_vendor_collision.py --out test/results/vendor-collision-inventory.json
```

## Issue 125 D455 camera cost

For the rc3 lab remeasurement of both sensors, see [D455 and VLP-16 on cyc-nuc-001](rc3/SENSORS.md). The following sections describe the historical reports.

The local WSL2 workstation sweep is under `workstation_replay`. The top-level
`runs`, `cases`, cadence and `preview` fields preserve the older AMD NUC
archive. Each sweep lists launch identifiers under `run_env` in run order.
The top-level Sim and Physics versions in `run_env` describe the workstation.

The camera profiles and generated scene require no external models. Each launch
lets the streams initialize, warms up for 120 physics steps, and measures 600
steps at 60 Hz simulation time. The native subscriber hashes full pixel
payloads and counts unique sensor timestamps. A static scene can produce
identical payloads across fresh captures. Sensors 8.4.0 predicts 30 × RTF
captures per wall second with full delivery. Archived Sensors 8.2.2 truncates the
nominal 30 Hz period to 33 ms. With full delivery the wall cadence prediction
is `(1 / 0.033 s) × RTF`. CPU covers the Gazebo server process group. VRAM is
the peak sampled per-client DRM total for that group during the window. The
zero-camera baselines have no render client. The sweep records host load
averages before launch and at the end of measurement and records the Docker
image configuration digest for each launch. Case summaries give the median,
minimum and maximum across three launches in repeated sweeps.

Gazebo derives the depth vertical FOV from horizontal FOV and image aspect
ratio, yielding 56.19° against the 58° target. The RGB intrinsics are authored
for 90° × 65° with a 95 mm RGB-to-depth placement offset. Gazebo applies the
depth camera's 6 m far clip to radial range. The preview shows a circular
`+inf` boundary on the wall. The nominal 4.8 m axial distance gives a
geometric cutoff of about 36.9° off axis (`acos(4.8 / 6)`). The wall box is
centered at 4.8 m and its visible face reads 4.7 m. Isaac's
`distance_to_image_plane` uses a planar far clip, so the whole wall stays
finite. This output difference leaves the reported camera-cost measurements
unchanged.
[Ogre2 radial range check](https://github.com/gazebosim/gz-rendering/blob/gz-rendering8_8.2.3/ogre2/src/media/materials/programs/GLSL/depth_camera_fs.glsl#L160)
[Depth camera implementation](https://github.com/gazebosim/gz-sensors/blob/gz-sensors8_8.2.2/src/DepthCameraSensor.cc#L310)
[Sensor scheduler](https://github.com/gazebosim/gz-sensors/blob/gz-sensors8_8.2.2/src/Sensor.cc#L485)

### Local WSL2 sweep and video

In one shell, run the block twice, once with `job=sweep` and once with
`job=video`. The variables `sweep_dir` and `video_dir` retain the two output
directories. Keep both directories until the report has been assembled.
Reserve 24 consecutive domains for the sweep and a separate one for video.
The driver generates a unique Gazebo partition per launch. The rc3 gz wrapper handles the D3D12 preload (gazebo #82). WSL2 exposed no per-client DRM VRAM counter.

Start from the repository root with the rc3 experiment image in `PHYSICS_IMAGE`. Set
`PERF_LOCK` to the workspace’s shared `locks/perf-measure.lock`. Choose an unused nonzero domain for each
run. The container needs about 1 GiB of temporary storage
for the raw desktop. The stream image needs Xvfb, Tk, Pillow with ImageTk
and XCB, NumPy, FFmpeg and FFprobe. The example installs the extra packages
in the disposable container.

```bash
export D455_IMAGE_DIGEST=$(docker image inspect "$PHYSICS_IMAGE" --format '{{.Id}}')
out=$(mktemp -d)
export out PHYSICS_IMAGE job
case "$job" in sweep) export ROS_DOMAIN_ID=101 ;; video) export ROS_DOMAIN_ID=180 ;; *) exit 1 ;; esac
flock "${PERF_LOCK:?set the shared performance lock path}" bash -e <<'LOCKED'
cut -d' ' -f1 /proc/loadavg > "$out/before"
trap 'cut -d" " -f1 /proc/loadavg > "$out/after"' EXIT
docker run --rm -i --label ws=gazebo_ws --label owner=gazebo_physics_test-125 --device /dev/dxg \
  -v /usr/lib/wsl:/usr/lib/wsl:ro -e GALLIUM_DRIVER=d3d12 -e D455_IMAGE_DIGEST \
  -e job -e ROS_DOMAIN_ID -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
  -e GZ_PARTITION="d455-launch-$(cat /proc/sys/kernel/random/uuid)" -e GZ_IP=127.0.0.1 \
  -e HOME=/tmp -e LP_NUM_THREADS=8 --user 0:0 -v "$PWD:/work:ro" -w /work \
  -v "$out:/out" --entrypoint bash "$PHYSICS_IMAGE" -e <<'CAPTURE'
export LD_LIBRARY_PATH=/usr/lib/wsl/lib:${LD_LIBRARY_PATH:-}
cmake -S src/plugin/d455_capture -B /tmp/d455
cmake --build /tmp/d455 --parallel 1
if [ "$job" = sweep ]; then
  python3 src/script/exp_d455_camera_cost.py --collector /tmp/d455/d455_capture \
    --domain-start "$ROS_DOMAIN_ID" --steps 600 --warmup 120 --repeats 3 \
    --measurement-host "Local workstation (WSL2)" --image-digest "$D455_IMAGE_DIGEST" \
    --out /out/local.json --work-dir /out/runs
  grep -h 'GL_RENDERER =' /out/runs/*/render-home/.gz/rendering/ogre2.log
  exit
fi
apt-get update
apt-get install -y --no-install-recommends xvfb python3-pil.imagetk python3-tk python3-numpy ffmpeg
export DISPLAY=:85
Xvfb :85 -screen 0 1280x720x24 -nolisten tcp &
python3 src/script/exp_d455_camera_cost.py --collector /tmp/d455/d455_capture \
  --domain-start "$ROS_DOMAIN_ID" --steps 480 --warmup 60 --record \
  --measurement-host "Local workstation (WSL2)" --image-digest "$D455_IMAGE_DIGEST" \
  --out /out/video.json --work-dir /tmp/live
run=/tmp/live/run-01
grep -F 'GL_RENDERER = D3D12 (NVIDIA GeForce RTX 5070 Ti)' "$run/render-home/.gz/rendering/ogre2.log"
manifest=/out/artifacts/d455-proof/workstation-frames.jsonl
mkdir -p "$(dirname "$manifest")"
cp "$run/workstation-frames.jsonl" "$manifest"
ffmpeg -v error -f rawvideo -pixel_format rgb24 -video_size 1280x720 -framerate 60 \
  -i "$run/desktop.rgb" -c:v libx264 -threads 3 -crf 0 -pix_fmt yuv420p \
  -movflags +faststart /out/d455.mp4
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=avg_frame_rate,r_frame_rate,nb_read_frames,duration,width,height \
  -of json /out/d455.mp4 >/out/probe.json
ffmpeg -i /out/d455.mp4 -vf mpdecimate=hi=0:lo=0:frac=0 -fps_mode vfr \
  -f null - 2>/out/decimate.log
python3 src/script/d455_preview_proof.py --recording /out/d455.mp4 \
  --run-json /out/video.json --ffprobe /out/probe.json --mpdecimate /out/decimate.log \
  --manifest "$manifest" --results-dir /out --out /out/proof.json
CAPTURE
LOCKED
cat "$out/before" "$out/after"
if [ "$job" = sweep ]; then
  sweep_dir=$out
  python3 tools/plot_results.py test/results/artifacts/d455-workstation.png \
    --title 'D455 camera cost on local WSL2 | D3D12 (NVIDIA GeForce RTX 5070 Ti)
Three launches per case · Unarchived comparisons — Isaac data pending (paused)' d455 "$out/local.json"
else
  video_dir=$out
  cat "$out/proof.json"
fi
```

### Assemble the D455 result

Set `HOST_GPU` to the host GPU name, driver and memory string recorded for
both runs. Use only outputs from the locked localhost commands above. The
report records those conditions and reads each directory’s own `before`
and `after` files. It starts from the historical NUC-only result at
`82c1c5f`, whose launches also used localhost discovery. Fetch that commit
first if using a shallow clone.

```bash
git show 82c1c5f4fcbbfe7bf2187d3fb30466d12fd31802:test/results/d455-camera-cost.json > "$sweep_dir/nuc.json"
python3 src/script/d455_report.py --archive "$sweep_dir/nuc.json" \
  --sweep "${sweep_dir:?}" --video "${video_dir:?}" --host-gpu "${HOST_GPU:?}" \
  --out test/results/d455-camera-cost.json
```

The command combines `local.json` with the archive, verifies `proof.json`
against `video.json`, the MP4, probe and decimation logs and frame manifest,
then copies the manifest beside the report under `artifacts/d455-proof/`.
Distinct captures count timestamp and payload pairs. Distinct payloads count
only the hashes, so identical pixels at different times count once.

Only `--record` requests pose updates for the red box through
`/world/d455/set_pose` on each simulation clock message. The position is
(1.1 sin(1.8 t), −2, 0.5) m at simulation time t in seconds. A background
worker reads timestamped depth and RGB files from the subscriber. Each
panel keeps its latest image until a new one is ready. The wall and
simulation clocks refresh independently of FFmpeg x11grab at 60 Hz.
The upper-left pixel of each thumbnail encodes its one-based trace row
as RGB. Reading it back identifies which payload the desktop showed even
when a panel update overlaps a grab. The source payload hash covers the
original message before thumbnail conversion.

The [manifest](../../test/results/artifacts/d455-proof/workstation-frames.jsonl)
indexes grabs from zero. Each row records elapsed X11 capture time in nanoseconds, the SHA-256 of the unencoded RGB24 screen, and both displayed
topic timestamps and payload hashes. The runner checks these pairs against
the subscriber log. The proof requires 360 different screen hashes, each
grab within half a frame of its scheduled time, 60 fps from FFprobe and
all 360 frames retained by mpdecimate. The 30 Hz simulation sensors can
repeat between grabs. Live timing and hashes vary between runs.

## TurtleBot3 Waffle Pi wheel colliders (#126)

The fixed ten-second endpoints come from [Isaac experiment 16](https://github.com/ycpss91255-lab/isaac_physics_test/issues/16). The staged converter script runs beyond the drive window. Use its model and drive settings only. The six Gazebo runs measure planar displacement from step 600 through step 6600. The nominal prediction is 1.650 m for a 33 mm radius at 5 rad/s. The effective radius divides the last two seconds of planar displacement by elapsed time and then by the mean of both wheel speeds over that interval. Slip can affect this estimate. Ride height is the mean world z of base_footprint over the same interval. The JSON also gives the full drive z range.

### Local conversion

Set `ISAAC_TEST_MODELS` to the staged root. Work outside the checkout in `$ISAAC_TEST_MODELS/tmp/gazebo_physics_test-126`. Use a disposable converter in that directory. Keep the inputs, converter and outputs local. For matching SHA-256 digests use Python 3.12 ElementTree, default `ElementTree.write` serialization without reindentation, and the rc3 image's native `gz sdf -p`.

1. Read `local/isaac_physics_test_ws/data/tb3-converter-engines/asset/turtlebot3_waffle_pi.urdf` under the root (SHA-256 `f0635106e8c8876b04b163de5959c924e410bcb3d8f0477e9a3be8b31e073c0f`). Remove all direct visual children from each link. Append a gazebo element to the robot for each of `caster_back_left_joint` and `caster_back_right_joint`, in that order, with the joint as its reference attribute and a preserveFixedJoint child containing true. Leave all other joints at default reduction. Write stripped.urdf.
2. Parse stdout from `gz sdf -p stripped.urdf`. Take the model element alone, set its name to waffle_pi and write cylinder.sdf. Keep the poses, inertia, joint axes and collision order unchanged. For wheel_left_link and wheel_right_link clear each collision's geometry element with `clear()`, append a parsed `<sphere><radius>0.033</radius></sphere>` and write sphere.sdf. Clear the same elements again and append a parsed `<mesh optimization="convex_hull"><uri>wheel_hull.obj</uri></mesh>` for hull.sdf.
3. Write wheel_hull.obj using Python print with single spaces, default float strings and LF endings. Write two rings of 64 vertex records, first z = −0.009 then +0.009. For i from 0 through 63 use `a = math.tau*i/64`, x = 0.033 cos(a), y = 0.033 sin(a). Using one-based indices, for i from 1 through 64 set j = i mod 64 + 1 and emit triangles (i,j,j+64), (i,j+64,i+64). For i from 2 through 63 emit (1,i+1,i), (65,i+64,i+65). Use only v and f records.
4. Compare `sha256sum cylinder.sdf hull.sdf sphere.sdf wheel_hull.obj` with model_sha256. The runner sets the model pose to (0,0,0.03,0,0,0), replaces collision surfaces with zero restitution and sets ODE mu/mu2 and Bullet friction/friction2 to 0.01 on the separate caster links and 1 elsewhere. It resolves the OBJ URI at runtime.

### Run and record

Build the probe as above using the [rc3 experiment layer](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/614435d75b4d3af45b42f19d013e5192c8ec7731/script/ci/experiments.Dockerfile).
Use the same layer for conversion, physics and capture. Set PHYSICS_DOCKER_IMAGE to the built tag and PHYSICS_IMAGE to the full base reference including its digest. Pass PHYSICS_HOST, PHYSICS_GPU and PHYSICS_RENDERER as described under Run environment. On WSL2 add these arguments to the in_gazebo container invocation with a fresh external directory in FRAMES.

```bash
-v "$ISAAC_TEST_MODELS:/models" -e ISAAC_TEST_MODELS=/models -v "$FRAMES:/frames" \
--device /dev/dxg -v /usr/lib/wsl:/usr/lib/wsl:ro -e GALLIUM_DRIVER=d3d12 \
-e LD_LIBRARY_PATH=/usr/lib/wsl/lib -e PYTHONPATH=src/script
```

Check the renderer with `in_gazebo xvfb-run -a glxinfo -B`. Use a fresh nonzero domain other than 73 for each invocation. The driver also assigns each world its own domain and partition with localhost discovery.

```bash
in_gazebo python3 src/script/exp_tb3_wheel_colliders.py --require-models --out test/results/tb3-wheel-colliders.json
python3 tools/plot_tb3.py
```

For the video, hold the workstation's exclusive perf-measure.lock across both commands below. Record the first field of /proc/loadavg immediately before and after the locked run as load_avg_1m_before and load_avg_1m_after in the proof's run_env and the sweep's run_env.video. Check GL_RENDERER in the container's Ogre2 log before it exits.

```bash
in_gazebo bash -ec 'python3 tools/record_tb3.py /frames
grep -F "GL_RENDERER = $PHYSICS_RENDERER" "$HOME/.gz/rendering/ogre2.log"
python3 tools/record_tb3.py /frames --compose /frames/tb3.mp4'
```

The camera reruns add primitive visuals with cylindrical tires. Each panel uses the closest stamped frame within half a 60 Hz period. The composer checks the decoded frame count, duration, average rate, mpdecimate output and unique source counts. Each SHA-256 covers row-major RGB24 bytes before encoding, without PPM headers. The camera_rgb and time_ns arrays follow the panel order in test/results/artifacts/tb3-video-fps.json. Repeat composition on the same capture to verify hashes. New camera runs can vary in timestamp and rendering.

## #132 TurtleBot3 paired open-loop engine sweep

Prepare a private model directory outside the repository. Start with the staged
`local/isaac_physics_test_ws/data/tb3-converter-engines/asset/turtlebot3_waffle_pi.urdf`.
Remove visuals and set the URDF Gazebo extension `preserveFixedJoint` to true for
both `caster_back_{left,right}_joint` joints before running `gz sdf -p`.
Keep the resulting model element alone, name it `waffle_pi`, and set its pose to
`0 0 0.03 0 0 0` (0.03 m spawn height). Keep the original inertias, caster
geometry and 0.288 m wheel track. Replace each wheel collision geometry with a
0.033 m radius sphere. Replace the wheel and caster collision surfaces with
the following explicit values under `surface/friction`, setting
`surface/bounce/restitution_coefficient` to zero.

| Collision | ode/mu | ode/mu2 | bullet/friction | bullet/friction2 | torsional/coefficient |
|---|---:|---:|---:|---:|---:|
| Both wheels and the driver-created ground | 1 | 1 | 1 | 1 | 0 |
| Both rear casters | 0.01 | 0.01 | 0.01 | 0.01 | 0 |

Bullet combines spinning friction as `s_a * mu_b + s_b * mu_a`. Omitting
torsional friction on the robot leaves the SDF default of 1 active even on
ground with zero torsional friction. Save the model as
`converted/tb3-wheel-colliders/sphere.sdf` under the directory pointed to by
`ISAAC_TEST_MODELS`. With the probe built as above, run from the repository root.
Set GPU and RENDERER to the host GPU description and container GL renderer.
Set LOCATION and QUERY to the run location and renderer query method. The
recorded values were `local workstation (WSL2)` and `glxinfo -B`.

```bash
docker run --rm --network none --label ws=gazebo_ws --label "owner=$PHYSICS_OWNER" \
  -e PHYSICS_IMAGE="$PHYSICS_BASE" -e PHYSICS_HOST -e PHYSICS_GPU -e PHYSICS_RENDERER \
  -v "$PWD:/work" -w /work -v "$ISAAC_TEST_MODELS:/models:ro" \
  -e ISAAC_TEST_MODELS=/models -e ROS_DOMAIN_ID=75 \
  -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST -e GZ_PARTITION="tb3-132-$(cat /proc/sys/kernel/random/uuid)" \
  --entrypoint bash "$PHYSICS_IMAGE" -ec '
  python3 src/script/exp_tb3_open_loop.py --out test/results/132.json --gpu "$1" --renderer "$2" \
    --location "$3" --renderer-query "$4"' bash "$GPU" "$RENDERER" "$LOCATION" "$QUERY"
```

Each trial uses a separate domain and partition. At a 60 Hz command rate,
drive straight for 364 ticks per metre and turn left for 94 ticks per quarter
turn. Repeat the leg and turn 12 times for the square. Measure XY endpoint
distance in the settled start frame immediately after the last command.

The archived Isaac issues give the routes and reference settings. The tick
schedule follows the reconstruction in [MuJoCo #134](https://github.com/ycpss91255-lab/mujoco_physics_test/pull/134).
Turn speed accounts for the Waffle Pi track of 288 mm versus 160 mm on the Burger.

For damping D, convert to `d = D * 180 / pi` N·m·s/rad. For both routes use
the equal-load straight rolling estimate `I = I_wheel + mass * radius² / 2`
(0.000866815 kg·m²). Backward Euler on `I * dw/dt = d * (target - w)`
gives the next velocity command `w + dt * K * (target - w) / I`, where
`K = d / (1 + dt * d / I)`. The probe sends this speed to the engine's
joint motor. K describes the predictor. Contact forces and motor impulses
come from the engine. The approximation neglects yaw inertia and changes
in wheel loading. Applying the predicted torque directly at D = 1 and 600 Hz
caused a DART collision AABB assertion and a Bullet straight error of 41.6 m.
With perfect rolling and post-step velocity integration, summing the decaying
speed deficit predicts straight lag approaching `v * I / d` metres.

Compare state hashes within a host, model and build. The earlier free-wheel
runs at `425cc9d` and `b539069` changed both host and model SHA-256
(`1ef1a5ea…` to `7889fcd9…`). All six 60 Hz Bullet Featherstone groups
differed in that comparison. It cannot isolate a host effect. The current
drive has no matching second-host baseline.

Regenerate the charts, measured pose replay and hash manifests from the
committed JSON. Use Matplotlib 3.11.2, Pillow 13.0.0, DejaVu Sans regular and
bold, FFmpeg with libx264 and ffprobe. Pixel hashes depend on the font files
and rasterizer. Each video frame represents one 60 Hz command interval.

```bash
python3 script/tb3_charts.py
python3 script/tb3_replay.py ./132.mp4
```

## Cartpole engine pair

The driver requires the pinned Newton USD at
`$ISAAC_TEST_MODELS/upstream/newton/cartpole_mjc.usda` and a local SDF conversion at
`$ISAAC_TEST_MODELS/tmp/gazebo_physics_test-127/world.sdf`.
`ISAAC_TEST_MODELS` defaults to `~/isaac_test_models`.
The USD digest is verified at launch. Keep both assets outside the checkout.

The conversion uses the USD box and capsule geometry with homogeneous
1000 kg/m³ density, deriving each centre of mass and inertia from its volume.
The cart and pole belong to a single articulation with self-collision disabled.
The rail geometry sits on its fixed base so the guide rails, which overlap
the authored cart box, do not interfere with the slider. The static floor is
a separate collider. The prismatic and revolute axes, slider travel limits,
and passive damping follow the USD. The uncommanded actuator contributes no
effort. The SDF authors a 0.2 rad pole pitch with zero speed. The probe adds
that offset to the reported hinge coordinate, which starts at zero in Gazebo.

Use the image built from `script/ci/experiments.Dockerfile`. In the
`in_gazebo` wrapper above, set `PHYSICS_OWNER=gazebo_physics_test-127` and add
these Docker arguments before the image name, continuing the shell command.
Export `PHYSICS_HOST`, `PHYSICS_GPU` and `PHYSICS_RENDERER` with the observed
workstation, GPU and container GL renderer strings. Use the same hardware
GL settings for the renderer check and the run.

```bash
--label ws=gazebo_ws -e PHYSICS_HOST -e PHYSICS_GPU -e PHYSICS_RENDERER \
-e ISAAC_TEST_MODELS=/models -v "${ISAAC_TEST_MODELS:-$HOME/isaac_test_models}:/models:ro"
```

Build the probe as above. The driver writes the full result before returning
status 1 for a failed law. Both archived lanes reproduce a failure of the
horizontal momentum check. Run the evidence commands separately after
inspecting the verdicts.

```bash
in_gazebo python3 src/script/exp_cartpole_engine_pair.py --out test/results/cartpole-engine-pair.json
```

With total moving mass M and pole mass m, the horizontal centre of mass
is `X = x_cart + (m l / M) sin(hinge)`. From rest at cart position zero,
the only external horizontal force before either slider stop is the
damper. Integrating gives `M dX/dt = -b x_cart`, with b = 0.05 N s/m.
Thus peak CM drift over T seconds is bounded by `b T max(|x_cart|) / M`
using the sampled peak. Both traces stay inside the ±1 m stops. Their
large cart excursions include numerical drift despite passing the energy
bound.

Generate the chart, source manifest and 10 s replay from the JSON, then
re-render and compare each source hash with `--check`. To check the
committed manifest alone, run only the second command. Use the same
image (Pillow 10.2.0, DejaVu Sans, FFmpeg and ffprobe) for consistent
font rasterization. Keep the video outside version control.

```bash
in_gazebo python3 script/cartpole_artifacts.py /work/build/cartpole.mp4
in_gazebo python3 script/cartpole_artifacts.py /work/build/check.mp4 --check
```

Frame i uses the joint coordinates at i/60 s for i = 0 through 599,
linearly interpolated between physics samples. Each SHA-256 covers the
960 × 540 RGB24 bytes before encoding. Both commands check decoded frame
count, duration, frame rates and `mpdecimate=hi=0:lo=0:frac=0` retention.

The driver uses a random nonzero ROS domain and unique Gazebo partition for
each lane, with ROS discovery restricted to localhost. DART uses the PhysX
step rate (60 Hz), and Bullet Featherstone uses the Newton step rate (100 Hz).
Engine and timestep both vary between lanes. The passive energy bound uses
the rigid-body kinetic energy of both moving links, including the
cart–pole velocity cross term, plus the pole gravitational potential
relative to the downward position. The initial posture perturbs the unstable
upright equilibrium. See the [result and traces](../../test/results/cartpole-engine-pair.json)
and [charts](../../test/results/artifacts/cartpole-engine-pair.png).
The charts show Gazebo traces only. For Isaac per-step traces, cart travel and energy, the status is **Isaac data pending (paused)**.
