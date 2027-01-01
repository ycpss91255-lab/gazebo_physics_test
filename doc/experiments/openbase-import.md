# OpenBase URDF import

The [Isaac acceptance test](https://github.com/ycpss91255-lab/isaac/blob/a90c5ee0e79e27a701b766a02e15392855c1ee5e/test/integration/pytest/test_model_import.py)
checks a single nonempty model rooted at `open_base` and a successful reimport.
The staged production minimal URDF uses the package name `open_base` in place
of the fixture's `openbase_minimal`. Its visual and collision share the same
base STL as the fixture. The fixed-twist reduction lacks the collision.

Use the rc3 experiment container and build the probe as in [Reproduce](REPRODUCE.md).
Include cppzmq-dev if the base lacks the CPPZMQ CMake target. Mount the store
read-only at `ISAAC_TEST_MODELS` (default `~/isaac_test_models`). Required paths
relative to the store are

- `local/isaac_physics_test_ws/data/forklift-perf-benchmarks/src/model/urdf/robot/openbase/openbase_minimal.urdf`
- `upstream/OpenBase/ROS/open_base/{urdf/description.urdf,mesh/*.stl}` at 05dfe70f

Reserve two consecutive unused ROS domains starting at `ROS_DOMAIN_ID` in
1–101 excluding 73, set localhost discovery and a fresh Gazebo partition.
Use a Git checkout so the shared result writer can read HEAD.
Set the host and image variables as in Reproduce. Use software GL and
headless rendering. Record the renderer from Ogre2's GL_RENDERER log entry
in PHYSICS_RENDERER. The driver samples one-minute load before and after
the run in run_env.
The camera option requires a fresh output directory.

```bash
python3 src/script/exp_openbase_import.py --out test/results/openbase-import.json --frames /out/frames
PYTHONPATH=src/script MPLBACKEND=Agg python3 tools/plot_openbase_import.py test/results/openbase-import.json doc/experiments/charts/openbase-import.png --frames /out/frames
ffmpeg -framerate 60 -i /out/frames/%03d.png -c:v libx264 -preset veryfast -crf 12 -pix_fmt yuv420p -movflags +faststart /out/openbase.mp4
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,duration,nb_frames /out/openbase.mp4
ffmpeg -i /out/openbase.mp4 -vf mpdecimate=hi=0:lo=0:frac=0 -fps_mode vfr -f null -
```

The plot tool uses Matplotlib and Pillow. Without either `--frames` argument
the physics and plot steps can run without recording or encoding video.
For each engine the [result](../../test/results/openbase-import.json)
maps simulation timestamps in ns to SHA-256 hashes of 120 original PPMs
in the half-open interval [0, 2) s. The tool checks these before labeling.

## Interpretation

Each `gz sdf -p` import is repeated in memory. The full model's massless
origin and fixed joint cause sdformat to express the base inertia at
+19.05 mm in origin_link. Both named frames must survive. Compare the
mass and six independent inertia entries in their inertial frames with
absolute tolerances of 1e-12 kg and 1e-15 kg m². Each package URI must
match its imported model URI. Gazebo Common loads each distinct mesh.
For simulation only, omit the Classic ROS control plugin and give the two
instances distinct names. The full model's 27 unbounded joints stay passive.

Both root frames start 50 mm above the floor. At 50 ms the free-fall
prediction is 37.7375 mm. A 0.5 mm tolerance covers the 0.24525 mm
semi-implicit integration offset. All link poses and twists must be finite
at each millisecond. Require less than 0.5 mm excursion, 5 mm/s RMS speed and 0.2 rad/s RMS angular
speed over the last 250 ms.

For the upright zero-joint pose, resolve each collision into the model frame
with sdformat. Apply mesh scale, rotation and translation to every vertex.
The negative of the lowest z over all collisions predicts the root height
on a flat floor. This gives 5.000 mm for minimal base_link and approximately
0 mm for full origin_link, where the lowest vertices belong to rollers.

Each rest law reports final height minus geometric height. The
`matches_geometry` flag uses a 0.5 mm tolerance for both engines.
DART agrees with the geometry. Bullet Featherstone has a positive collision
offset of about 10 mm on both models. The regression verdict checks that
offset within 0.5 mm and will also flag a change that removes it. A passing
regression therefore does not imply geometric agreement.

![Mass and inertia deviation and settling](charts/openbase-import.png)
