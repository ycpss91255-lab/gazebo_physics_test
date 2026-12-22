# Reproduce Gazebo physics experiments

Run from the repository root with the Jazzy Gazebo test image. The results were recorded with Gazebo Sim 8.11.0, gz-physics 7.6.0, and DART using `local/gazebo:941f33fc7cb2`. The CPU was an AMD Ryzen 9 5950X. The Python drivers use the standard library for physics and Pillow for camera evidence. The test image used for the recordings provides Pillow. D1 visual acceptance requires FFmpeg in the container. The driver uses `PHYSICS_FFMPEG` or searches `PATH`. For PR clips, set `PHYSICS_VIDEO_IMAGE` to an image containing FFmpeg and ffprobe.

```bash
export PHYSICS_IMAGE=local/gazebo:test
in_gazebo() {
  docker run --rm --label owner=gazebo-physics-r3 \
    -e PHYSICS_IMAGE -e PHYSICS_FFMPEG -v "$PWD:/work" -w /work --entrypoint bash "$PHYSICS_IMAGE" \
    -ec 'source /opt/ros/jazzy/setup.bash; exec "$@"' bash "$@"
}
in_gazebo cmake -S src/plugin/physics_probe -B build
in_gazebo cmake --build build --parallel 2
```

The mount must allow the image user to write the build and output directories. Gazebo Sim 8.11.0 publishes link-pose changes above a 1 µm translation threshold. Physical pose residuals below that threshold appear as `< 1e-6 m (readback floor)` in the result. Numeric readbacks remain available for grading and diagnosis. Joint coordinates resolve the constrained motion independently of ECM pose publication. The runner allocates a new `GZ_PARTITION` for each world. Each driver writes its result even when a physical check fails and returns exit status 1 for a failed check.

```bash
in_gazebo python3 src/script/run_all.py --out-dir test/results
```

Run an individual experiment with the command in its section using the same `in_gazebo` function.

## P0

```bash
in_gazebo python3 src/script/probe_velocity_semantics.py --out test/results/P0.json
```

The 2 s motion phase samples while the plate is moving. The velocity-bearing lanes in P0, B-215, B-218 and B-220 overwrite a free gravity-disabled link's pose and velocity before every step. The link has 10⁶ kg mass and 10⁵ kg·m² diagonal inertia. The probe transforms world velocity to the current link frame. The static teleport control commands pose alone. The P0 teleport bound uses full-travel displacement below 5%. The four G1 prismatic servo cross-checks also satisfy the velocity-travel band. B-220 measures a 0.202 mm G1 contact tracking error, so the contact items use G2 for acceptance. [Result](../../test/results/P0.json)

## A-212

```bash
in_gazebo python3 src/script/exp_l25_sag_sweep.py --out test/results/A-212.json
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

Use `--mode viz --no-video` to run D1 visual acceptance without encoding the MP4. The JSON records `measurements.video_requested: false` and a null MP4 path. The sampled PNGs, GIF, and visual checks are still produced. The default MP4 plays the 32 sampled panels at 8 fps.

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

## TurtleBot3 Waffle Pi wheel colliders (#126)

The fixed ten-second endpoints come from [Isaac experiment 16](https://github.com/ycpss91255-lab/isaac_physics_test/issues/16). The staged converter script runs beyond the drive window. Use its model and drive settings only. The six Gazebo runs measure planar displacement from step 600 through step 6600. The nominal prediction is 1.650 m for a 33 mm radius at 5 rad/s. The effective radius divides the last two seconds of planar displacement by elapsed time and then by the mean of both wheel speeds over that interval. Slip can affect this estimate. Ride height is the mean world z of base_footprint over the same interval. The JSON also gives the full drive z range.

### Local conversion

Set `ISAAC_TEST_MODELS` to the staged root. Work outside the checkout in `$ISAAC_TEST_MODELS/tmp/gazebo_physics_test-126`. Use a disposable converter in that directory. Keep the inputs, converter and outputs local. For matching SHA-256 digests use Python 3.12 ElementTree, default `ElementTree.write` serialization without reindentation, and Jazzy's `gz sdf -p`.

1. Read `local/isaac_physics_test_ws/data/tb3-converter-engines/asset/turtlebot3_waffle_pi.urdf` under the root (SHA-256 `f0635106e8c8876b04b163de5959c924e410bcb3d8f0477e9a3be8b31e073c0f`). Remove all direct visual children from each link. Append a gazebo element to the robot for each of `caster_back_left_joint` and `caster_back_right_joint`, in that order, with the joint as its reference attribute and a preserveFixedJoint child containing true. Leave all other joints at default reduction. Write stripped.urdf.
2. Parse stdout from `gz sdf -p stripped.urdf`. Take the model element alone, set its name to waffle_pi and write cylinder.sdf. Keep the poses, inertia, joint axes and collision order unchanged. For wheel_left_link and wheel_right_link clear each collision's geometry element with `clear()`, append a parsed `<sphere><radius>0.033</radius></sphere>` and write sphere.sdf. Clear the same elements again and append a parsed `<mesh optimization="convex_hull"><uri>wheel_hull.obj</uri></mesh>` for hull.sdf.
3. Write wheel_hull.obj using Python print with single spaces, default float strings and LF endings. Write two rings of 64 vertex records, first z = −0.009 then +0.009. For i from 0 through 63 use `a = math.tau*i/64`, x = 0.033 cos(a), y = 0.033 sin(a). Using one-based indices, for i from 1 through 64 set j = i mod 64 + 1 and emit triangles (i,j,j+64), (i,j+64,i+64). For i from 2 through 63 emit (1,i+1,i), (65,i+64,i+65). Use only v and f records.
4. Compare `sha256sum cylinder.sdf hull.sdf sphere.sdf wheel_hull.obj` with model_sha256. The runner sets the model pose to (0,0,0.03,0,0,0), replaces collision surfaces with zero restitution and sets ODE mu/mu2 and Bullet friction/friction2 to 0.01 on the separate caster links and 1 elsewhere. It resolves the OBJ URI at runtime.

### Run and record

Build the probe as above. In the stream image mount the staged root at /models and a fresh capture directory at /frames. Pass the host GPU description as HOST_GPU and set RUN_LOCATION to the current machine type. Source Jazzy and run from the repository root. Each driver assigns its own nonzero ROS domains, localhost discovery and unique Gazebo partitions.

```bash
export ISAAC_TEST_MODELS=/models PYTHONPATH=src/script
export GALLIUM_DRIVER=llvmpipe LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=4
python3 tools/record_tb3.py /frames
export GL_RENDERER="$(sed -n 's/^.*GL_RENDERER = //p' "$HOME/.gz/rendering/ogre2.log" | head -1)"
python3 src/script/exp_tb3_wheel_colliders.py --require-models --out test/results/tb3-wheel-colliders.json
```

On the host with Matplotlib, Pillow, DejaVu Sans, ffmpeg and ffprobe installed, point FRAMES at the host capture directory. Keep the MP4 outside the checkout.

```bash
export PYTHONPATH=src/script
python3 tools/plot_tb3.py
python3 tools/record_tb3.py "$FRAMES" --compose "$FRAMES/tb3.mp4"
```

The camera reruns add primitive visuals with cylindrical tires. Each panel uses the closest stamped frame within half a 60 Hz period. The composer checks the decoded frame count, duration, average rate, mpdecimate output and unique source counts. Each SHA-256 covers row-major RGB24 bytes before encoding, without PPM headers. The camera_rgb and time_ns arrays follow the panel order in tb3-video-fps.json. Repeat composition on the same capture to verify hashes. New camera runs can vary in timestamp and rendering.
