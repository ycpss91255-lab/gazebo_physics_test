# Franka effort PD

Use the rc3 experiment environment and probe build in [REPRODUCE](REPRODUCE.md).
For headless CPU capture, omit the workstation GPU flags, use
`LIBGL_ALWAYS_SOFTWARE=1` and `GALLIUM_DRIVER=llvmpipe`, and give the container
a writable home for Ogre2 logs. Mount the staged models read-only at the
path set by `ISAAC_TEST_MODELS` (default `~/isaac_test_models`).

The [driver](../../src/script/exp_franka_effort_pd.py) expects
`nvidia/4.2/Isaac/Robots/Franka/franka.usd` and
`tmp/gazebo_physics_test-180/franka.sdf` with adjacent meshes. The private
conversion uses the USD joint frames and limits, link masses, centers of mass
and diagonal inertias. Keep the base fixed and both fingers fixed open at
0.04 m. The geometry-free flange retains its mass and uses 10⁻⁹ kg·m² on each
axis. Use convex hulls for collisions and triangle meshes for visuals. Leave
self-collision off as authored. Omit USD drives, passive damping and friction
at the joints. Bake the seven angular drive targets into the starting link
poses and subtract those angles from the limits. The probe reads displacements
from this pose. The driver restores absolute angles for reporting.

In the container, with matplotlib installed for plotting, run

```bash
python3 src/script/exp_franka_effort_pd.py --out result.json --frames frames
python3 src/script/report_franka_effort_pd.py result.json franka.png --frames frames --video franka.mp4
```

Use a new frame directory for each capture. Omit both media options for a
physics-only run. CI checks the explicit skip when the fixture is absent.

## Interpretation

Each fresh world runs up to 10 s. At a control tick the probe computes
τ = Kp (target − q) − Kd v using the last measured state and resends that
effort at every substep until the next tick. The driver checks every command
against this law. The first torques on joints 1 and 4 are 9.76 and 16.20 N·m.

SDF 1.10 and the gz-physics 7 joint interface lack independent reflected rotor
inertia. Adding inertia to a child link would also change upstream dynamics.
The requested 0.1 kg·m² baseline and its three timing variants are N/A on
both engines. Only 60 Hz with ten substeps directly matches the requested
zero-armature case. Other timings probe sensitivity at zero armature. If any
undamped repeat fails, saturates, runs away or spikes, repeat that timing
three times on the same engine with passive damping 1.0. Change only the
damping and keep these controls separate from the Isaac comparison.

### Finite state and runaway motion

`finite` records whether every planned step returned finite values. A solver
abort or nonfinite state takes precedence in `verdict` (`failed`). For complete
runs we compare the peak across all physics steps against 100 rad/s on both
engines. Below that threshold the verdict is `finite`.

Bullet 3.24 clamps generalized velocities to
±`btMultiBody::getMaxCoordinateVelocity()`, measured as 100 rad/s for a new
multibody. All four undamped timings reached that cap (`saturated`). The
unclipped trajectory is unknown, so clipping triggers the divergence control.
`near_cap_samples` counts Bullet trace samples at or above 99.999 rad/s.
This diagnostic can miss between-sample peaks and is zero for DART.

DART has no corresponding clamp. We use the same speed as a diagnostic
threshold and distinguish persistent motion from a transient. At least 30
of the final 60 samples at or above 100 rad/s counts as `sustained_runaway`.
This catches alternating fast motion and stops at the joint limit over the
last second. At 60 × 10 and 60 × 40, respectively, 299 and 298 of 600 samples
crossed that threshold. Joint 7 alternated between approximately −0.761 or
−0.512 rad and the 2.897 rad upper limit through 10 s. Both trajectories
remained observable within 0.000011 rad of the allowed range. At 240 × 10
only two samples crossed the threshold and neither was in the final second
(`speed_spike`). Both verdicts trigger the damping control because a
finite readback can still describe divergent motion.

### Passive damping control

Damping 1.0 restored finite, bounded motion in all 12 DART controls over
10 s. Peak speeds were 39.23 rad/s at 60 × 10, 2.17 at 60 × 1, 34.24 at
60 × 40 and 33.87 at 240 × 10. The largest joint limit excess was
0.000063 rad at 60 × 10. At that timing RMS error fell from 0.928 to
0.551 rad. The [MuJoCo zero-armature control](https://github.com/ycpss91255-lab/mujoco_physics_test/pull/141)
also completed, with a lower peak of 2.237 rad/s and RMS error of 0.445 rad.

[Bullet Featherstone in
gz-physics 7.9](https://github.com/gazebosim/gz-physics/blob/gz-physics7_7.9.0/bullet-featherstone/src/Base.cc#L246-L258)
applies explicit torque −d v each physics step. For joint 7 the isolated
update factor is 1 − d Δt / J. At d = 1, d Δt / J is about 37 at 1/600 s,
9.2 at 1/2400 s and 368 at 1/60 s, all outside the stable interval (0, 2).
The explicit damping lane is itself unstable and cannot test the MuJoCo
remedy. Damped Bullet reached the cap at the first 60 Hz sample except at
60 × 1, where it reached it at the second. Undamped runs first hit at sample
four for all 60 Hz timings and sample 29 at 240 Hz. At 240 × 10 the near-cap
count rose from 1 to 38 with damping.

The [result](../../test/results/180-franka-effort-pd.json) lists trial
environments and measurements in the same order. Each trace row contains
time in seconds, seven angles, peak absolute speed across joints at that
instant and seven commanded torques. Traces sample every 1/60 s. RMS error,
speed extrema, limit excursions and finite checks use every physics step.
An aborted solver leaves a finite prefix. Its first missing step is recorded
separately from observed NaN or Inf. A finite verdict says nothing about
tracking quality. The video uses stamped Ogre2 frames from Bullet Featherstone
attempt 1 at 60 Hz with ten substeps and zero damping. Source hashes cover the
original PPM files in time order.

### Prediction and observation

For a frozen, decoupled joint with only sampled derivative feedback,
v_next = (1 − Kd T / J) v, where T is the control period. Projecting the
distal inertias onto joint 7 and adding each mass times squared distance
to the axis gives J ≈ 4.53 × 10⁻⁵ kg·m². The dimensionless ratio is 7.36
at 60 Hz (outside the 0–2 stability interval) and 1.84 at 240 Hz.
Changing substeps alone leaves this estimate unchanged. Coupling, position
feedback, gravity, limits and contact all fall outside this scalar prediction.

At 60 × 10 without passive damping, both engines recorded peak absolute
joint speeds of 1.126 → 6.282 → 48.938 rad/s at the first three ticks.
The measured factors 5.58× and 7.79× bracket the predicted |1 − Kd T / J|
of 6.36× and the coupled estimate ρ = 6.42 from
[MuJoCo #141](https://github.com/ycpss91255-lab/mujoco_physics_test/pull/141).
Its first three samples agree within 0.001 rad/s. At 240 Hz the prediction
of stable decay (0.84×) is contradicted by a DART peak of 2249.02 rad/s
and Bullet reaching the cap, even though both slowed by the end.

[Isaac follow-up](https://github.com/ycpss91255-lab/isaac/issues/419#issuecomment-7040166100)
reports a zero-armature NaN at 1.07 s and sensitivity to the contact path.
[MuJoCo](https://github.com/ycpss91255-lab/mujoco_physics_test/pull/141)
reported 36/180 failures at its acceleration guard. Gazebo grades observed
joint positions and velocities and distinguishes native solver aborts.
Isaac data pending (paused) for a matched rerun.
