# Model A stability with the staged geometry

On a local workstation, place the throwaway SDF conversion at `tmp/gazebo_physics_test-83/model-a.sdf` under `ISAAC_TEST_MODELS`, which defaults to `~/isaac_test_models`. Convert the staged `forklift_blocky.usda` with its Z-up, meter-scale rest transforms. The SDF world supplies three models.

- `forklift` contains six box links at the source rest poses. Name the chassis link `chassis`. The experiment attaches those links to its planar DART servo chain. Use contact bit 2 on these links.
- `ground` is static and contains the checkerboard tile boxes at the source poses. Use contact bit 1 on the tiles.
- `pallet` has a single `body` link with the source mass, compound inertia and six box shapes. Use the default contact mask so it can touch both forks and ground.

Use friction coefficient 0.5 and zero restitution. Run at the archived Isaac rate with the compiled Gazebo probe.

```sh
env -u MALLOC_ARENA_MAX ROS_DOMAIN_ID=1 python3 src/script/exp_modela_stability.py --local-model --isaac-matched \
  --trials 40 --cli-trials 40 --direct-control-trials 10 \
  --out test/results/issue-83/94-local-default.json

MALLOC_ARENA_MAX=1 ROS_DOMAIN_ID=112 python3 src/script/exp_modela_stability.py --local-model --isaac-matched \
  --trials 30 --cli-trials 30 --direct-control-trials 10 \
  --out test/results/issue-83/94-local.json
```

The experiment measures the six cube poses, the planar chassis lock, body speeds, displacement and stability. The mean settling speed uses consecutive position readbacks divided by the step duration over the last 30% of driven steps (12 s at 60 Hz). It applies linear damping of 0.2 s⁻¹ to the loose clutter. The Gazebo velocity-servo chain carries the same commanded rigid assembly as the six kinematic Isaac targets. Hosted runs without the SDF print `needs local models`.

Set `PHYSICS_IMAGE`, `PHYSICS_PLATFORM`, `PHYSICS_GPU` and `PHYSICS_RENDERER` to record the run environment. Query the OpenGL renderer inside the container. The headless physics probe itself needs no GPU.

The local comparison reads `test/isaac_ref/94-modela-stability.json` and reports Gazebo minus Isaac for each body. The `settled` flag means only that the mean speed falls below 0.05 m/s. Check `drop_b_contact` separately. For this upright 0.30 m cube the expected center height on the tile is 0.15 m. A lower center indicates penetration even if the speed test passes. The two primitive lanes retain their original mean probe velocity magnitude over the final eight seconds.

## Repeatability

The converted lane uses principal moments for all eight uniform clutter boxes. For side lengths a, b, c and mass m, the diagonal is m/12 times (b²+c², a²+c², a²+b²). The primitive lanes keep their historical scalar inertia.

Rebuild the probe directory with CMake to produce both the plugin and `physics_server`. The batch starts a fresh simulator process for every trial. It runs the blocking server first, then stock `gz sim`, then a separate batch of blocking processes to check for changes over time. Both launchers use the same SDF generation and synchronous probe. Each process gets a new partition and localhost discovery. Allocate nonzero ROS domains starting at `ROS_DOMAIN_ID`, skipping 73. These commands use 1 through 91 excluding 73, then 112 through 181. The JSON records the actual identifiers in `run_env`.

The first command leaves the glibc arena limit unset. The second limits the allocator to one arena for both launchers. This can change how allocations from different threads interleave. Compare the distributions separately. The time chart shows the first default blocking trial. The endpoint chart shows the single-arena comparison. The video is a separate live Gazebo run with a moving Ogre2 camera. Its manifest records the simulation clock after every step. Gazebo stores the step duration in integer nanoseconds.

Omit all three counts for one blocking run. Add `--stock-cli` to that single run to launch the converted fixture with the CLI. Primitive lanes continue to use the CLI.

The scalar measurements come from the first blocking trial. `measurements.repeatability` and `measurements.cli_repeatability` report each launcher's sample. The final entry in `expected_engine_differences` includes the additional blocking control. Each SHA-256 covers every parsed probe row in step order, encoded with Python's default `json.dumps(rows).encode()`. Observed ranges are sample extrema. Future trials can fall outside them.

Gazebo measures displacement from step 1. The archived Isaac drop starts are approximately 13.5 mm lower, inferred from displacement and final height. For drops compare final height against the archive. For other bodies compare displacement. Subtract the archived value from each endpoint for the signed difference range.

### Default blocking samples

**Default blocking is non-deterministic even within one launch layout.** With the allocator limit unset, ten fresh blocking processes in the same writable checkout produced two full traces. Nine followed `50862ab0e8d4` (9/10). Trial 9 followed `a8a9eaab5455` (1/10). All ten completed 2,520 steps and met the stability checks. Counts describe these samples only.

The [repository-build sample](../../test/results/issue-83/94-local-repository.json) used rc2 at `e4ad3ea`, a writable checkout at `/work` and a probe built in `/work/build`. Run the first command above with `--trials 10 --cli-trials 8`, omit `--direct-control-trials` and write to a fresh output file. The table covers the blocking phase only. The JSON also includes the subsequent CLI phase.

| Default blocking sample | Trace frequency | SHA-256 prefix | heavy_backstop (m) | baffle_wall (m) | light_a (m) |
|---|---:|---|---:|---:|---:|
| Separate build, initial and post-CLI batches | 50 observed (40 + 10) | `5911414deec0` | 0.7661096899 | 0.09216560583 | 4.187468447 |
| Repository build, trials 1–8 and 10 | 9/10 | `50862ab0e8d4` | 0.7555099486 | 0.08663569689 | 4.186392923 |
| Repository build, trial 9 | 1/10 | `a8a9eaab5455` | 0.8767484196 | 0.2056864369 | 4.187003629 |

To approximate the recorded layout, mount the checkout read-only at `/work`, mount a writable scratch directory at `/run83` and direct `--out` there. In the rc2 container, work from `/work` with `HOME=/tmp`, `PYTHONPATH=/work/src/script` and `PHYSICS_PROBE_BUILD=/run83/build`. Build with `cmake -S src/plugin/physics_probe -B /run83/build` and `cmake --build /run83/build`. The single trace observed in this sample does not guarantee repeatability.

### Comparing the archives

The native batches in the 8.11.0 archive (`f7a7c5c`) and 8.16.0 results share **12 complete SHA-256 hashes** across launchers and allocator settings, excluding preload diagnostics. Examples shown as prefixes include `ba923f1e`, `c9f7f96e`, `cc5ec71a`, `35e846a5`, `94855698` and `d1499592`. The following extrema describe the two archived samples. Differences in launch conditions and sampling prevent attributing the changes to the engine version alone.

| Backstop travel (m) | 8.11.0 archive | 8.16.0 recorded |
|---|---:|---:|
| Default CLI maximum | 0.89701 | 0.96243 |
| One-arena CLI maximum | 0.88154 | 0.86489 |
| One-arena blocking minimum | 0.75556 | 0.72871 |

The compressed CSV in `test/results/issue-83` lists changed measurement and comparison fields against the 8.11.0 archive. Indices start at zero. Empty cells indicate absent trials. The default batches used 50 processes per launcher in the archive and 40 here to reserve domains for the new controls. The one-arena sample sizes match. Differences between independent draws include sampling variation.

## Why the trajectories split

Gazebo is not deterministic in this scene. Both launchers produced multiple full traces across fresh processes. A blocking call fixes the step count and waits for completion. It leaves DART's contact registration order unconstrained.

In DART 6.13.2 the first collision group update traverses a map keyed by skeleton pointers. Heap layout affects traversal order. ODE prepends geometries and enumerates collision pairs in an order that depends on their registration. In the earlier Gazebo 8.11.0 diagnostics at step 450, eight diagnostic processes had the same 21 colliding pairs and matching sorted contact records. Their sequence varied. The coupled Dantzig solve received different inputs and returned different impulses.

In a separate diagnostic, changing only the first skeleton traversal reproduced three different step-450 prefixes in three runs each. Registering pallet, light_b, light_a and forklift first gave `3472303b`. Swapping forklift and light_a gave `d6a8c3b7`. Swapping the light boxes instead gave `5677ba9b`. These interventions were confined to diagnostics. The main batches retain native contact ordering.

## Full-length order controls on rc2

The diagnostic uses DART 6.13.2 with one glibc arena. In this build the library calls `CollisionGroup::update` directly. A preload that only defines that symbol does not intercept the call. The scratch library therefore wraps the first `World::step`, gets the constraint solver’s collision group and explicitly updates it before forwarding to the original step. This changes the initial registration and leaves subsequent DART steps alone.

The diagnostic update removes deleted frames, collects pointers to the 11 skeleton map entries and optionally sorts them by skeleton name. It calls `updateSkeletonSource` on each entry and then updates the body-node sources in their original order. Every intervention starts with zero registered shapes and ends with 56. Compare the logged orders and full trace hashes under `measurements.collision_registration` in `94-local.json`.

- Ascending and descending runs each use 12 blocking and 12 CLI processes. Their starting domains are 182 and 206.
- The unsorted control leaves the map traversal intact and uses 10 processes per launcher starting at 92.
- The normal one-arena batches use no preload. The registration diagnostic is separate from the physics driver.
