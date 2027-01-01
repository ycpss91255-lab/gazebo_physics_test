# OpenBase rim velocity

[Isaac velocity_test.py](https://github.com/ycpss91255-lab/isaac_physics_test/blob/30e83246d4ae3f4180a3a04cd5131c16c0aa5f4f/src/script/velocity_test.py)
requests 5 rad/s on the left, back and right rims with zero stiffness.
Isaac data pending (paused). The fixed run anchors the chassis at 35 mm.
The [MuJoCo comparison](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/3bb3b2360645a34744800297b6d9762818f9b862/test/results/150.json)
adds a free chassis starting at 25 mm with each rim individually driven
and all three driven. Uncommanded rims and all rollers are passive.

## Local fixture

Use only the staged GuiRitter/OpenBase revision 05dfe70f under
`ISAAC_TEST_MODELS` (default `~/isaac_test_models`). In a scratch copy of
`upstream/OpenBase/ROS/open_base/urdf/description.urdf` outside the checkout,
resolve `package://open_base/mesh/` to the absolute file URI of the adjacent
`mesh` directory as mounted in the container. Remove the massless
`origin_link` and its fixed `origin_joint` before conversion to keep
`base_link` as the root and wheel-center height reference. Convert with
`gz sdf -p`, remove legacy model plugins and save as
`tmp/openbase-wheel-speed.sdf` under the model root. Keep all 27 joints
and the original visual and collision meshes. Mount the model root
read-only at the same path for the experiment.

Build the probe as in [REPRODUCE](REPRODUCE.md). Run headless with
`ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, a unique `GZ_PARTITION` and
`ROS_DOMAIN_ID` set to the start of 10 unused consecutive domains in
1–101 excluding 73. The driver assigns a separate partition and domain
per world. Use a fresh frame directory or omit `--frames` for physics only.

```bash
python3 src/script/exp_openbase_wheel_speed.py --out test/results/openbase-wheel-speed.json --frames media/openbase
PYTHONPATH=src/script python3 -m pytest -q test/unit/test_openbase_wheel_speed.py
```

## Charts and video

Run in the same experiment image with Pillow, DejaVu Sans, FFmpeg and
ffprobe. Use the JSON and the unmodified frame tree from that invocation.

```bash
python3 tools/plot_openbase_wheel_speed.py test/results/openbase-wheel-speed.json --frames media/openbase
```

The tool writes both PNGs beside the JSON, the H.264 composite to
`media/openbase/openbase-wheel-speed.mp4` and the proof to
`test/results/artifacts/openbase-wheel-speed-video.json`. Omit
`--frames` to regenerate just the charts. Lines show 20-step means.
Coincident lines overlap. The dashed line marks the driven target or
nominal yaw, and shading marks the verdict window.

Each video column shows one engine, fixed above grounded. The grounded
Bullet Featherstone camera is farther away and centered at x = −0.15 m
to keep the translating chassis in view. Use command
steps 11 through 3991 every ten steps to exclude warm-up and the irregular
first camera sample. Each panel comes from the PPM stamped at
`(warmup + command_step) × 1666666` ns. The proof binds the result JSON by SHA-256. The encoder hashes each original
PPM and composite RGB frame, then checks decoded frame counts with ffprobe
and FFmpeg `mpdecimate=hi=0:lo=0:frac=0`. Playback follows simulation
time at 60 fps.

## Reading the archive

Both engines use the probe's `implicit_velocity` drive with zero stiffness.
Convert 1000 N·m·s/deg to `d = 1000 × 180/π` N·m·s/rad and approximate
each driven joint's inertia `I` by the URDF rim `izz` of 9.40333 × 10⁻⁷ kg·m².
At each step the probe sends the backward Euler velocity
`ω + (target − ω) × dt × d / (I + dt × d)` through `JointVelocityCmd`.
The correction fraction is nearly one. This scalar approximation omits
roller and chassis coupling in the drive calculation. The engine solves
the articulated motion and contacts, and the trace records joint velocity
after each step. Zero velocity targets hold driven rims during 1,200 grounded
warm-up steps. The fixed run starts immediately.

Trace row n (one-based) is the post-step sample at n/600 seconds of the
command. Gazebo represents the nominal timestep as 1,666,666 ns.
The camera records both all-rim trials at 60 Hz. Filenames give simulation
nanoseconds including warm-up. The frame proof maps timestamps to trace
rows. Wheel speeds and yaw rates are in rad/s, body-frame velocities in
m/s. Settling is the start of the final uninterrupted interval within
±0.25 rad/s, in driven-rim order. Null means outside at the final step.
Attainment requires the whole final 600-step window. Contact counts steps
with at least one rim or roller touching the floor, requiring over 95%
grounded and zero fixed.

For each grounded steady mean, solve
`cos(θ) vx + sin(θ) vy + 0.040 yaw_rate = 0.01905 wheel_rate` for
θ = 240°, 0°, 120° in left, back, right order. The nominal prediction
uses command values with zero for passive rims. The readback prediction
uses all three measured means. Error is measured minus predicted, with
absolute limits 0.006 m/s on each translation and 0.12 rad/s on yaw.
The driver archives negative physical verdicts as measurements.
