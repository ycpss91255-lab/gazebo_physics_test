# Reproduce round-one experiments

Run from the repository root with the Jazzy Gazebo test image. The results were recorded with Gazebo Sim 8.11.0, gz-physics 7.6.0, and DART using `cyc/gazebo:test`. The CPU was an AMD Ryzen 9 5950X. The Python drivers use the standard library.

```bash
export PHYSICS_IMAGE=cyc/gazebo:test
in_gazebo() {
  docker run --rm --label owner=gazebo-physics-r1 \
    -e PHYSICS_IMAGE -v "$PWD:/work" -w /work --entrypoint bash "$PHYSICS_IMAGE" \
    -ec 'source /opt/ros/jazzy/setup.bash; exec "$@"' bash "$@"
}
in_gazebo cmake -S src/plugin/physics_probe -B build
in_gazebo cmake --build build --parallel 2
```

The mount must allow the image user to write the build and output directories. The runner allocates a new `GZ_PARTITION` for each world. Each driver writes its result even when a physical check fails and returns exit status 1 for a failed check.

```bash
in_gazebo python3 src/script/run_all.py --out-dir test/results
```

Run an individual experiment with the command in its section using the same `in_gazebo` function.

## P0

```bash
in_gazebo python3 src/script/probe_velocity_semantics.py --out test/results/P0.json
```

The 2 s motion phase samples while the plate is moving. The velocity-bearing lanes in P0, B-215, B-218 and B-220 overwrite a free gravity-disabled link's pose and velocity before every step. The link has 10⁶ kg mass and 10⁵ kg·m² diagonal inertia. The probe transforms world velocity to the current link frame. The static teleport control commands pose alone. [Result](../../test/results/P0.json)

## A-212

```bash
in_gazebo python3 src/script/exp_l25_sag_sweep.py --out test/results/A-212.json
```

The five stiffnesses give approximately 19.62, 9.81, 0.981, 0.1962, and 0.0981 mm of sag. The slope is −1. At 1 MN/m, the numerical spread across four damping factors is far below 0.001 mm. The pinned Isaac recording gives 0.0379 mm at the highest stiffness and about 0.072 mm spread across its damping control. [Gazebo result](../../test/results/A-212.json) · [Isaac recording](../../test/isaac_ref/A-212-sag.json)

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

The two high caps hold with 0.981 mm sag. The 49.05 N cap stalls at −2 m. Applied drive force is inferred by clipping the requested force to the native SDF effort limit. The force-driven speed limit gives 0.30000001 m/s in the low-speed lane. The upper limit settles at 0.5 m. The iteration sweep is N/A for DART's direct Dantzig solver. Isaac's held droop is about 0.856 mm at the same load and its low-speed peak is 0.3267 m/s. [Gazebo result](../../test/results/A-219.json) · [Isaac recording](../../test/isaac_ref/A-219-limits.json)

## A-189

```bash
in_gazebo python3 src/script/exp_revolute_gain_scaling.py --out test/results/A-189.json
```

The per-radian and per-metre gain ratios are 1. Applied loads of 1 N·m and 10 N recover the configured stiffnesses of 800 and 180 from measured deflection. [Result](../../test/results/A-189.json)

## B-215

```bash
in_gazebo python3 src/script/exp_l2_kinematic_substitution.py --out test/results/B-215.json
```

The velocity-bearing free link and static teleport track the six-second translation and yaw under contact for all four shapes. The rotating-link regression checks this trajectory in the test image. [Result](../../test/results/B-215.json)

## B-218

```bash
in_gazebo python3 src/script/exp_l2_carry_speed_limit.py --out test/results/B-218.json
```

The measured state-overwrite thresholds bracket the predicted boundary within 10% at μ = 0.2, 0.5, and 1.0. The carried lag matches the Coulomb prediction. At 0.6 m/s the teleport payload falls after moving about 0.249 m backward at μ = 0.5 and 1.0. The full-window movement is 8.3% of the 3 m plate travel, above the 5% control limit. The payload shows no measurable tangential motion before its footprint reaches the trailing edge. The JSON records plate velocity and the support, descent and landing checkpoints. [Result](../../test/results/B-218.json)

Record the two velocity-bearing lanes from the ogre2 camera after building the probe. The camera runs with EGL and software OpenGL. The side-by-side video shows the 0.9× and 1.1× critical-speed cases at μ = 0.5.

```bash
bash script/ci/record_demo.sh
```

The output is `.demo-artifacts/demo.mp4`. Attach it inline in the pull request.

## B-220

```bash
in_gazebo python3 src/script/exp_l2_push_dynamic.py --out test/results/B-220.json
```

The state-overwrite lane keeps the peak plate error to 4.05 × 10⁻¹⁰ m, moves the cube 1.216 m, and peaks at 0.400 m/s. The teleport tracks exactly and the cube remains on the ground with negligible displacement. The comparison records the native SDF flag, overwrite and heavy-servo trials and explains the original servo speed spike. [Result](../../test/results/B-220.json)

## Verification and comparison

```bash
PYTHONPATH=src/script python3 -m pytest -q test/unit
in_gazebo env PYTHONPATH=src/script python3 -m pytest -q test/integration
sha256sum --check test/laws.sha256
python3 tools/compare.py
python3 tools/isaac_adapter.py A-212 --out /tmp/isaac-A-212.json
```

Review the [comparison report](../COMPARISON.md) for per-law verdicts and the [reference SHA](../../test/isaac_ref/SHA) for the pinned Isaac recordings.
