# Model A stability with the staged geometry

On a NUC, place the throwaway SDF conversion at `converted/model-a.sdf` under `ISAAC_TEST_MODELS`, which defaults to `~/isaac_test_models`. Convert the staged `forklift_blocky.usda` with its Z-up, meter-scale rest transforms. The SDF world supplies three models.

- `forklift` contains six box links at the source rest poses. Name the chassis link `chassis`. The experiment attaches those links to its planar DART servo chain. Use contact bit 2 on these links.
- `ground` is static and contains the checkerboard tile boxes at the source poses. Use contact bit 1 on the tiles.
- `pallet` has a single `body` link with the source mass, compound inertia and six box shapes. Use the default contact mask so it can touch both forks and ground.

Use friction coefficient 0.5 and zero restitution. Run at the archived Isaac rate with the compiled Gazebo probe.

```sh
python3 src/script/exp_modela_stability.py --local-model --isaac-matched \
  --out test/results/94-local.json
```

The experiment measures the six cube poses, the planar chassis lock, body speeds, displacement and stability. The mean settling speed uses consecutive position readbacks divided by the step duration over the last 30% of driven steps (12 s at 60 Hz). It applies linear damping of 0.2 s⁻¹ to the loose clutter. The Gazebo velocity-servo chain carries the same commanded rigid assembly as the six kinematic Isaac targets. Hosted runs without the SDF print `needs local models`.
