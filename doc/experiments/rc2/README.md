# Gazebo rc2 baseline comparison

The 60 compressed CSVs compare the graded results on main at e6b564e with the rc2 recordings. The D455 host performance report already records Sim 8.16.0 and Physics 7.9.0 and is outside this physics replay. Run `python3 script/ci/rebaseline.py OLD/test/results test/results OUTPUT` to regenerate the CSVs.

Cartpole includes both complete traces and four law verdicts. The 600-step DART and 1,000-step Bullet Featherstone traces match exactly. Energy passes in both. Peak horizontal centre-of-mass drift still exceeds its bound in both, which explains the driver's exit status 1.

## Pallet geometry control

The archived export was unavailable. We converted the staged pallet once and used the same files for both images. The physics probe was compiled separately in each image. The measurements, including misses, were identical between the pinned OSRF 8.11.0 image and rc2 8.16.0. See `run_env.same_asset_control` in both survey results. The 291 mm shift at [5,5], three miss/hit crossings and 0.656 µm URDF shift already occur on 8.11.0 with the new export. They reflect geometry differences from the archive. No open-cell classification changed.

The local conversion root is `$ISAAC_TEST_MODELS/tmp/gazebo_physics_test-137`. The keys of `run_env.converted_asset_sha256` are relative to that root. TurtleBot stores its digest in `model_sha256`. The model files stay local.

## Renderer controls

The independent rc2 llvmpipe control recovered the archived #209 channel standard deviation (26.73141764436805) and mean luminance (161.98555555555555), plus the isaac-matched/D1-viz mean luminance (150.42657214506173). Switching to D3D12 on the NVIDIA GeForce RTX 5070 Ti gave 26.854808360619312, 162.07972764756946 and 150.44313271604938 respectively.

We attribute the #209 channel shift of 0.12339 and D1-viz shading differences to the renderer switch. The maximum mean luminance changes were 0.01656 for isaac-matched/D1-viz and 0.01918 for issue-122/D1-viz-isaac-matched. The ordinary D1-viz and #122 opt-out and encoded runs also sampled different instants, up to 15 ms apart, so their pixel differences include motion.

## Prototype lift conversion

The proto-sag luminance span rose from 87 to 172 because the local conversion omitted the visual materials. The [original video in #94](https://github.com/ycpss91255-lab/gazebo_physics_test/pull/94) shows a blue carriage and a grey base. The retained SDF has no `material`, `ambient` or `diffuse` elements, so both boxes appear black.

With that same SDF, the pinned OSRF 8.11.0 image and rc2 8.16.0 produced identical measurements on D3D12, including all 300 positions and a luminance span of 172. Independent llvmpipe controls also measured 172 on both versions. Neither changing the engine nor switching renderers reproduced the archived span. The trajectory matches the archive and both spans pass the nonblank check (>20). See `run_env.same_asset_control` in `test/results/proto-sag.json` for the D3D12 replay.
