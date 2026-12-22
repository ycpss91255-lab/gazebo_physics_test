# Reproduce Gazebo physics experiments

Run from the repository root with the Jazzy Gazebo test image. The results were recorded with Gazebo Sim 8.11.0, gz-physics 7.6.0, and DART using `local/gazebo:941f33fc7cb2` for the baseline and `local/gazebo-fe914c27:stream` for A-212. The A-212 result files include the stream image's SHA-256 digest. The CPU was an AMD Ryzen 9 5950X. The Python drivers use the standard library for physics and Pillow for camera evidence. The test image used for the recordings provides Pillow. D1 visual acceptance requires FFmpeg in the container. The driver uses `PHYSICS_FFMPEG` or searches `PATH`. For PR clips, set `PHYSICS_VIDEO_IMAGE` to an image containing FFmpeg and ffprobe.

```bash
export PHYSICS_IMAGE="${PHYSICS_IMAGE:-local/gazebo:test}"
in_gazebo() {
  docker run --rm --label "owner=${PHYSICS_OWNER:-gazebo-physics-r3}" \
    -e PHYSICS_HOST -e PHYSICS_GPU -e PHYSICS_RENDERER \
    -e ROS_DOMAIN_ID -e ROS_AUTOMATIC_DISCOVERY_RANGE -e GZ_PARTITION \
    -e PHYSICS_IMAGE -e PHYSICS_FFMPEG -v "$PWD:/work" -w /work --entrypoint bash "${PHYSICS_DOCKER_IMAGE:-$PHYSICS_IMAGE}" \
    -ec 'source /opt/ros/jazzy/setup.bash; exec "$@"' bash "$@"
}
in_gazebo cmake -S src/plugin/physics_probe -B build
in_gazebo cmake --build build --parallel 2
```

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

The driver reads `gz_sim` and `gz_physics` from the same ROS vendor packages
as `engine_version`. It also records `gz_transport` and `gz_msgs` when their
package descriptions include upstream versions. Archived results retain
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

Use the stream image identified in the A-212 results. Set `PHYSICS_DOCKER_IMAGE` to its local tag or image ID before building the probe and running the A-212 commands. The neutral tag and image ID are recorded as provenance.

```bash
export PHYSICS_DOCKER_IMAGE="${PHYSICS_DOCKER_IMAGE:-local/gazebo-fe914c27:stream}"
export PHYSICS_IMAGE="local/gazebo-fe914c27:stream@$(docker image inspect --format '{{.Id}}' "$PHYSICS_DOCKER_IMAGE")"
export PHYSICS_OWNER=gazebo_physics_test-112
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
export PHYSICS_IMAGE=local/gazebo:941f33fc7cb2
in_gazebo env PYTHONPATH=src/script python3 -m common.b220_teleport \
  --out test/results/B-220-teleport.json
```

Harmonic in this image ships Bullet Featherstone 7.6.0 and selects it with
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

## Hosted experiment checks

The CI experiment job builds the physics probe in a Gazebo Harmonic image and runs the
law lane and standalone diagnostics. It writes fresh JSON to `.ci-experiments`.
The job summary gives the duration for each run and lists the fixture-dependent
counterparts as `needs local models`. The container receives no model mount.

```bash
docker build --tag gazebo-issue-115:ci - < script/ci/experiments.Dockerfile
bash script/ci/experiments.sh
```

Pass `--item A-212` to reproduce a single experiment. Each acceptance run must
pass the driver’s laws and preserve the committed verdict inventory. Numeric
observations allow the largest of 5% of the recording, 10% of the law prediction
or bound, and an absolute floor of 1e-8. The pose-only teleport diagnostic
compares trial displacements and checks the static Bullet lane against Isaac.
The articulation diagnostic compares seam traces with an absolute floor of 1 µm.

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

Run on the NUC with the local USD conversions under
`$ISAAC_TEST_MODELS/converted/vendor-collision/<asset>/model.sdf` and their
relative OBJ files. The OBJ faces must reference vertex normals. The driver
validates the SDF, compares the file inventory and dimensions with Isaac, and
steps each static fixture 200 times with DART. It captures Gazebo's collision
entities at the final step, compares the geometry kinds with the mapped Isaac
collider kinds, and records simulator errors and exit status.

```bash
export PHYSICS_IMAGE=sha256:ad45e3c4d8f4255a7fcd4719d6a788ff8baf1a3da82e2af7e50a2f8d0d4a6006
vendor_gazebo() {
  docker run --rm --ulimit core=0 --label owner=gazebo_physics_test-97 \
    -e PHYSICS_IMAGE -e ISAAC_TEST_MODELS=/models \
    -v "${ISAAC_TEST_MODELS:-$HOME/isaac_test_models}:/models:ro" -v "$PWD:/work" \
    -w /work --entrypoint bash "$PHYSICS_IMAGE" \
    -ec 'source /opt/ros/jazzy/setup.bash; exec "$@"' bash "$@"
}
vendor_gazebo cmake -S src/plugin/physics_probe -B build
vendor_gazebo cmake --build build --parallel 2
vendor_gazebo python3 src/script/exp_vendor_collision.py --out test/results/vendor-collision-inventory.json
```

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
recorded values were `local workstation (WSL2)` and `surfaceless EGL GL_RENDERER`.

```bash
docker run --rm --network none --label owner=gazebo_physics_test-132 \
  -v "$PWD:/work" -w /work -v "$ISAAC_TEST_MODELS:/models:ro" \
  -e ISAAC_TEST_MODELS=/models -e ROS_DOMAIN_ID=115 \
  -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST -e GZ_PARTITION="tb3-132-$(cat /proc/sys/kernel/random/uuid)" \
  --entrypoint bash "$PHYSICS_IMAGE" -ec 'source /opt/ros/jazzy/setup.bash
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

## Issue 125 D455 camera cost

On the measurement host, set `PHYSICS_IMAGE` to the local Jazzy Gazebo stream
image and reserve 24 consecutive nonzero ROS domains, plus separate domains for
the preview and container startup. The driver sets a unique Gazebo partition
and ROS domain per launch and confines discovery and Gazebo Transport to
loopback. Pass through `/dev/dri/renderD128` for Ogre2 EGL. The result records the
actual GL renderer and Mesa version, so software GL is identifiable if used.

```bash
export D455_IMAGE_DIGEST=$(docker image inspect "$PHYSICS_IMAGE" --format '{{.Id}}')
export D455_HOST=core.cyc-nuc-001
in_gazebo() {
  docker run --rm --label owner=gazebo_physics_test-125 --device /dev/dri/renderD128 \
    --user "$(id -u):$(id -g)" --group-add "$(stat -c %g /dev/dri/renderD128)" \
    -e ROS_DOMAIN_ID=215 -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
    -e GZ_PARTITION="d455-launch-$(cat /proc/sys/kernel/random/uuid)" \
    -v "$PWD:/work" -w /work --entrypoint bash "$PHYSICS_IMAGE" \
    -ec 'source /opt/ros/jazzy/setup.bash; exec "$@"' bash "$@"
}
in_gazebo cmake -S src/plugin/d455_capture -B build/d455
in_gazebo cmake --build build/d455 --parallel 2
```

The camera profiles and generated scene require no external models. Each launch
lets the streams initialize, warms up for 120 physics steps, and measures 600
steps at 60 Hz simulation time. The native subscriber hashes full pixel
payloads and counts unique sensor timestamps. A static scene can produce
identical payloads across fresh captures. Gazebo Sensors 8.2.2 truncates the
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

### Archived NUC preview and recording proof

Run the preview in an environment with Tk, Pillow, NumPy, and a 1280×720 X11
display, such as Xvfb. If using Docker, pass the display socket and `DISPLAY`
into the preview container and give it access to the display. Run the preview
separately from the timing sweep. Use the same ROS and Gazebo isolation as above.

```bash
python3 src/script/exp_d455_camera_cost.py --collector build/d455/d455_capture \
  --domain-start 190 --image-digest "$D455_IMAGE_DIGEST" --measurement-host "$D455_HOST" \
  --preview --steps 660 --work-dir build/d455-preview --out build/d455-preview.json
```

While the two panels and their live clock are visible, capture the display
with FFmpeg. Take a contiguous segment after the clock starts updating, and
encode the exact same segment used to hash the lossless desktop frames.
These commands show the 168-frame proof window from the NUC. Wait for the
preview launch to finish before copying the complete sensor trace.

```bash
ffmpeg -f x11grab -framerate 60 -video_size 1280x720 -i "$DISPLAY" \
  -t 7 -threads 2 -c:v ffv1 -pix_fmt bgr0 build/desktop.mkv
```

After the preview process exits, generate the proof.

```bash
proof=test/results/artifacts/d455-proof
mkdir -p "$proof"
cp build/d455-preview/run-01/preview-sources.jsonl "$proof/"
ffmpeg -ss 0.5 -i build/desktop.mkv -frames:v 168 -pix_fmt bgr0 \
  -f framehash -hash sha256 "$proof/desktop-frame-sha256.txt"
ffmpeg -ss 0.5 -i build/desktop.mkv -frames:v 168 -threads 2 -c:v libx264 \
  -preset fast -crf 18 -pix_fmt yuv420p -movflags +faststart build/d455.mp4
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=avg_frame_rate,r_frame_rate,nb_read_frames,duration,width,height \
  -of json build/d455.mp4 >build/d455-ffprobe.json
ffmpeg -i build/d455.mp4 -vf 'mpdecimate=hi=0:lo=0:frac=0' -fps_mode vfr \
  -f null - 2>build/d455-mpdecimate.log
python3 src/script/d455_preview_proof.py --recording build/d455.mp4 \
  --run-json build/d455-preview.json --ffprobe build/d455-ffprobe.json \
  --mpdecimate build/d455-mpdecimate.log --desktop-hashes "$proof/desktop-frame-sha256.txt" \
  --sensor-trace "$proof/preview-sources.jsonl" --results-dir test/results \
  --out build/d455-preview-proof.json
```

### Sweep and chart

Run the benchmark and render its chart with Matplotlib available.

```bash
in_gazebo python3 src/script/exp_d455_camera_cost.py \
  --collector build/d455/d455_capture --domain-start 191 --repeats 3 \
  --image-digest "$D455_IMAGE_DIGEST" --measurement-host "$D455_HOST" \
  --preview-proof build/d455-preview-proof.json --out build/d455-nuc.json
in_gazebo python3 tools/plot_results.py test/results/artifacts/d455-camera-cost.png \
  --title 'D455 camera cost on the NUC | Ogre2 EGL
Unarchived comparisons — Isaac data pending (paused)' d455 build/d455-nuc.json
```

The chart uses the original three-launch NUC summaries in `cases`. The
[measurement JSON](../../test/results/d455-camera-cost.json) also stores the
single-launch WSL2 validation under `workstation_replay`. Both sweeps use
the same camera settings and measurement window. The preview belongs to
the original NUC sweep.

For the workstation replay, replace the DRM device and group options with
`--device /dev/dxg -v /usr/lib/wsl:/usr/lib/wsl:ro -e GALLIUM_DRIVER=d3d12`
and prepend `/usr/lib/wsl/lib` to `LD_LIBRARY_PATH` after sourcing Jazzy
inside the container. Use a writable build directory, set `D455_HOST` to
`Local workstation (WSL2)` and pass `--repeats 1` with eight unused domains.
Write the replay to `build/d455-local.json` and check `environment.gl_renderer`
against the Ogre2 logs. WSL2 exposed no per-client DRM VRAM counter.
The harness temporarily preloads libd3d12core for the D3D12 server until
#137 resolves the shutdown crash tracked in gazebo #82.

Set `D455_GPU` to the host GPU, driver and memory string. Combine the two
raw sweeps before adding the separate workstation video evidence.

```bash
PYTHONPATH=src/script python3 - <<'PY'
import json
import os
from pathlib import Path
from exp_d455_camera_cost import combine_results

archive = json.loads(Path("build/d455-nuc.json").read_text())
replay = json.loads(Path("build/d455-local.json").read_text())
report = combine_results(archive, replay, os.environ["D455_GPU"])
Path("build/d455-report.json").write_text(json.dumps(report, indent=2) + "\n")
PY
```

Each `run_env` sweep lists launches in the same order as its `runs`.

### Local WSL2 video evidence

Run this separate one-pair launch from the repository root with the Jazzy
stream image built from Gazebo `182dadc6d` in `PHYSICS_IMAGE`. Set
`PERF_LOCK` to the workspace’s shared `locks/perf-measure.lock`. Choose an unused nonzero domain for each
run. The container needs about 1 GiB of temporary storage
for the raw desktop. The stream image needs Xvfb, Tk, Pillow with ImageTk
and XCB, NumPy, FFmpeg and FFprobe. The example installs the extra packages
in the disposable container.

```bash
export D455_IMAGE_DIGEST=$(docker image inspect "$PHYSICS_IMAGE" --format '{{.Id}}')
out=$(mktemp -d)
export out PHYSICS_IMAGE
flock "${PERF_LOCK:?set the shared performance lock path}" bash -e <<'LOCKED'
cut -d' ' -f1 /proc/loadavg > "$out/before"
trap 'cut -d" " -f1 /proc/loadavg > "$out/after"' EXIT
docker run --rm -i --label ws=gazebo_ws --label owner=gazebo_physics_test-125 --device /dev/dxg \
  -v /usr/lib/wsl:/usr/lib/wsl:ro -e GALLIUM_DRIVER=d3d12 -e D455_IMAGE_DIGEST \
  -e ROS_DOMAIN_ID=177 -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
  -e GZ_PARTITION="d455-launch-$(cat /proc/sys/kernel/random/uuid)" -e GZ_IP=127.0.0.1 \
  -e HOME=/tmp -e LP_NUM_THREADS=8 --user 0:0 -v "$PWD:/work:ro" -w /work \
  -v "$out:/out" --entrypoint bash "$PHYSICS_IMAGE" -e <<'CAPTURE'
source /opt/ros/jazzy/setup.bash
export LD_LIBRARY_PATH=/usr/lib/wsl/lib:$LD_LIBRARY_PATH
apt-get update
apt-get install -y --no-install-recommends xvfb python3-pil.imagetk python3-tk python3-numpy ffmpeg
cmake -S src/plugin/d455_capture -B /tmp/d455
cmake --build /tmp/d455 --parallel 1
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
  -i "$run/desktop.rgb" -c:v libx264 -threads 3 -crf 14 -pix_fmt yuv420p \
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
cat "$out/before" "$out/after" "$out/proof.json"
```

Only `--record` requests pose updates for the red box through
`/world/d455/set_pose` on each simulation clock message. The position is
(1.1 sin(1.8 t), −2, 0.5) m at simulation time t in seconds. A background
worker reads timestamped depth and RGB files from the subscriber. Each
panel keeps its latest image until a new one is ready. The wall and
simulation clocks refresh before each timed X11 desktop grab.

The [manifest](../../test/results/artifacts/d455-proof/workstation-frames.jsonl)
indexes grabs from zero. Each row records elapsed monotonic nanoseconds at
grab start, the SHA-256 of the unencoded RGB24 screen, and both displayed
topic timestamps and payload hashes. The runner checks these pairs against
the subscriber log. The proof requires 360 different screen hashes, each
grab within half a frame of its scheduled time, 60 fps from FFprobe and
all 360 frames retained by mpdecimate. The 30 Hz simulation sensors can
repeat between grabs. Live timing and hashes vary between runs.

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
In this wrapper replace `-e PHYSICS_IMAGE` with
`-e PHYSICS_IMAGE="$(docker image inspect --format '{{.Id}}' "$PHYSICS_IMAGE")"`
to record the immutable image ID while launching by tag.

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
