# Jetbot wheel velocity at 240 Hz

This covers [Isaac #419, item 1](https://github.com/ycpss91255-lab/isaac/issues/419)
and the frequency context in [isaac_physics_test #26](https://github.com/ycpss91255-lab/isaac_physics_test/issues/26).
The archived ROS observation was about −1.16 rad/s and a visually estimated
20 s period. The later in-process Newton run reported +0.178 rad/s and
2.350 rad/s standard deviation in its final five seconds. These are separate
observations. Isaac data pending (paused) for the raw traces.

## Local input and execution

Use the [experiment image and probe build](REPRODUCE.md) with a read-only
model mount at `ISAAC_TEST_MODELS` (default `~/isaac_test_models`). The local
conversion of NVIDIA Isaac 4.2 Jetbot lives in
`tmp/gazebo_physics_test-182/jetbot.sdf` under that root. It is a single
`jetbot` model with `chassis`, `left_wheel` and `right_wheel` links, Y-axis
`left_wheel_joint` and `right_wheel_joint` revolutes, two fixed caster
spheres and spherical wheel collisions. Mesh URIs are relative to the SDF.
The conversion uses USD transforms and masses, with centers of mass and
principal inertias from the local 4.2 MJCF reference where USD leaves them
unset. The camera uses simplified visual meshes. Never stage the conversion.

Run inside the headless container with a fresh frame directory, llvmpipe,
`PHYSICS_HOST`, a unique nonzero ROS domain other than 73, LOCALHOST
discovery and a fresh Gazebo partition. The plotting step needs Matplotlib,
Pillow, DejaVu Sans, FFmpeg and ffprobe.

```bash
python3 src/script/exp_jetbot_240hz.py --require-models \
  --out test/results/jetbot-240hz.json --frames "$PWD/frames"
python3 src/script/plot_jetbot_240hz.py test/results/jetbot-240hz.json --frames frames
```

Omit both frame options for a physics-only run. Without a conversion,
the default driver prints `needs local models` and writes no result.
The plotter can also regenerate the two charts from the committed traces.
When given frames it adds video proof to the result and writes `jetbot.mp4`.
The 20 s excerpt starts one control tick after 4 s, with one raw Ogre2
image every four ticks. The RGB hashes precede the telemetry overlay.
Playback follows simulation time. No wall-clock throughput is inferred.

## What is measured

After one second at zero torque, each wheel has independent PI feedback
for 80 s. Each 240 Hz update integrates target minus measured speed,
clips to ±0.3 N·m, freezes the integral when saturation would worsen,
and filters torque with a 0.05 s first-order lag. Torque is held for
one or ten physics steps. The solver and integrator are native to each
engine. Every row retains all 19,200 post-update wheel pairs.

A thin rotor adds 0.1 kg·m² on the wheel axis and 0.05 on each transverse
axis to keep the SDF inertia tensor physically valid. This approximation
couples rotor inertia to chassis motion. Free-base DART tipped and aborted
in preliminary testing. A shared straight-line guide allows longitudinal
travel, heave, roll and pitch. It constrains yaw and sideways translation.
Each slide and the intermediate roll link adds 1 g. Locking roll would
overconstrain the four contacts and let the guide react a roll moment
even with one wheel unloaded. Results apply to guided motion only.

The probe records the normal force on each wheel against the ground at
every physics step. Each pair in `mean_normal_force_N_by_second` gives
the left and right means over one command second, including zeroes when
contact is absent. Positive means establish load during each interval
without implying continuous contact. The regression test also limits the
maximum absolute left–right speed difference to 1% of the target.

Errors are measured minus target over (10, 15] and (60, 80] s.
Following the [MuJoCo analysis](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/3bb3b2360645a34744800297b6d9762818f9b862/src/script/exp_jetbot_240hz.py),
use the Hann-weighted, centered wheel mean and one-sided DFT amplitudes.
Bins 3–6 span the available 12–30 s band at 0.0125 Hz resolution.
A peak below 0.01 rad/s is absent. At amplitudes of at least 0.5 rad/s,
measure spacing between above-target maxima within ±6 s neighborhoods.
Compare spacing with the undamped, armature-dominated estimate
2π√(J/Ki), J = 0.1 kg·m². The retuned prediction lies outside the band.
A spectral detection alone does not establish persistent oscillation.

## Results

The unloaded PI estimate 2π√(J/Ki) with J = 0.1 kg·m² gives 14.05 s at
baseline and 1.405 s after retuning. Baseline peaks are 4.37 s farther apart
than predicted in DART and 2.73–2.81 s farther apart in Bullet. The estimate
omits ground reactions, caster drag, chassis motion, saturation and lag. The
loaded test includes all these effects and does not isolate their individual
contributions. DART’s 18.42 s spacing falls between the 16 and 20 s bins of
the 80 s spectrum.

Both wheels carried load in every one-second interval. Across all ticks and
both gain settings the largest left–right difference stayed below 0.000001
rad/s in DART and 0.067 rad/s in Bullet. At 2 s the Bullet 240 Hz baseline
read 1.991 left and 2.019 right. At 0.5 s the 2400 Hz baseline read 0.082 and
0.083 rad/s.

The periodic dips disappeared in DART at 240 Hz. The largest one-tick decrease
in mean speed was 0.00368 rad/s at baseline and 0.00117 rad/s after retuning.
Retuned late σ was 0.000614 rad/s at both rates. Bullet retained brief common
dips. Its largest retuned one-tick decrease fell from 0.511 to 0.053 rad/s
with ten steps per tick. All four retuned spectra clear the 0.01 rad/s floor
with startup included, but none reaches the 0.5 rad/s threshold for measuring
peak spacing.

![Wheel velocity](charts/jetbot-240hz-velocity.png)

![Wheel speed spectrum](charts/jetbot-240hz-spectrum.png)
