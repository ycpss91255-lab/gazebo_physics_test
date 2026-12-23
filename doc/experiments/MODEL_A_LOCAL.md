# Model A stability with the staged geometry

On a local workstation, place the throwaway SDF conversion at `tmp/gazebo_physics_test-83/model-a.sdf` under `ISAAC_TEST_MODELS`, which defaults to `~/isaac_test_models`. Convert the staged `forklift_blocky.usda` with its Z-up, meter-scale rest transforms. The SDF world supplies three models.

- `forklift` contains six box links at the source rest poses. Name the chassis link `chassis`. The experiment attaches those links to its planar DART servo chain. Use contact bit 2 on these links.
- `ground` is static and contains the checkerboard tile boxes at the source poses. Use contact bit 1 on the tiles.
- `pallet` has a single `body` link with the source mass, compound inertia and six box shapes. Use the default contact mask so it can touch both forks and ground.

Use friction coefficient 0.5 and zero restitution. Run at the archived Isaac rate with the compiled Gazebo probe.

```sh
env -u MALLOC_ARENA_MAX ROS_DOMAIN_ID=1 python3 src/script/exp_modela_stability.py --local-model --isaac-matched \
  --trials 50 --cli-trials 50 --direct-control-trials 10 \
  --out test/results/issue-83/94-local-default.json

MALLOC_ARENA_MAX=1 ROS_DOMAIN_ID=121 python3 src/script/exp_modela_stability.py --local-model --isaac-matched \
  --trials 30 --cli-trials 30 --direct-control-trials 10 \
  --out test/results/issue-83/94-local.json
```

The experiment measures the six cube poses, the planar chassis lock, body speeds, displacement and stability. The mean settling speed uses consecutive position readbacks divided by the step duration over the last 30% of driven steps (12 s at 60 Hz). It applies linear damping of 0.2 s⁻¹ to the loose clutter. The Gazebo velocity-servo chain carries the same commanded rigid assembly as the six kinematic Isaac targets. Hosted runs without the SDF print `needs local models`.

Set `PHYSICS_IMAGE`, `PHYSICS_PLATFORM`, `PHYSICS_GPU` and `PHYSICS_RENDERER` to record the run environment. Query the OpenGL renderer inside the container. The headless physics probe itself needs no GPU.

The local comparison reads `test/isaac_ref/94-modela-stability.json` and reports Gazebo minus Isaac for each body. The `settled` flag means only that the mean speed falls below 0.05 m/s. Check `drop_b_contact` separately. For this upright 0.30 m cube the expected center height on the tile is 0.15 m. A lower center indicates penetration even if the speed test passes. The two primitive lanes retain their original mean probe velocity magnitude over the final eight seconds.

## Repeatability

The converted lane uses principal moments for all eight uniform clutter boxes. For side lengths a, b, c and mass m, the diagonal is m/12 times (b²+c², a²+c², a²+b²). The primitive lanes keep their historical scalar inertia.

Rebuild the probe directory with CMake to produce both the plugin and `physics_server`. The batch starts a fresh simulator process for every trial. It runs the blocking server first, then stock `gz sim`, then a separate batch of blocking processes to check for changes over time. Both launchers use the same SDF generation and synchronous probe. Each process gets a new partition and localhost discovery. Reserve consecutive nonzero ROS domains starting at `ROS_DOMAIN_ID`. These commands use 1 through 110 and 121 through 190. The JSON records the actual identifiers in `run_env`.

The first command leaves the glibc arena limit unset. The second limits the allocator to one arena for both launchers. This can change how allocations from different threads interleave. Compare the distributions separately. In the default batch all blocking processes happened to match. Independent verification found three traces in 19 blocking processes at the same fixture hash. The single-arena control also produced multiple blocking traces locally. The replay and time chart show the first default blocking trial. The endpoint chart shows the single-arena comparison.

Omit all three counts for one blocking run. Add `--stock-cli` to that single run to launch the converted fixture with the CLI. Primitive lanes continue to use the CLI.

The scalar measurements come from the first blocking trial. `measurements.repeatability` and `measurements.cli_repeatability` report each launcher's sample. The final entry in `expected_engine_differences` includes the additional blocking control. Each SHA-256 covers every parsed probe row in step order, encoded with Python's default `json.dumps(rows).encode()`. Observed ranges are sample extrema. Future trials can fall outside them.

Gazebo measures displacement from step 1. The archived Isaac drop starts are approximately 13.5 mm lower, inferred from displacement and final height. For drops compare final height against the archive. For other bodies compare displacement. Subtract the archived value from each endpoint for the signed difference range.

## Why the trajectories split

Gazebo is not deterministic in this scene. Both launchers produced multiple full traces across fresh processes. A blocking call fixes the step count and waits for completion. It leaves DART's contact registration order unconstrained.

In DART 6.13.2 the first collision group update traverses a map keyed by skeleton pointers. Heap layout affects traversal order. ODE prepends geometries and enumerates collision pairs in an order that depends on their registration. At step 450 eight diagnostic processes had the same 21 colliding pairs and matching sorted contact records. Their sequence varied. The coupled Dantzig solve received different inputs and returned different impulses.

In a separate diagnostic, changing only the first skeleton traversal reproduced three different step-450 prefixes in three runs each. Registering pallet, light_b, light_a and forklift first gave `3472303b`. Swapping forklift and light_a gave `d6a8c3b7`. Swapping the light boxes instead gave `5677ba9b`. These interventions were confined to diagnostics. The published trials use native contact ordering.
