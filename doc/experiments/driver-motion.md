# Driver motion under both engines

Run the [experiment image and probe build](REPRODUCE.md) headlessly with
CPU rendering. Omit the WSL device, library mounts and D3D12 variables.
Pass `LIBGL_ALWAYS_SOFTWARE=1` and `GALLIUM_DRIVER=llvmpipe` into the
container. Reserve four consecutive unused ROS domains starting at
`ROS_DOMAIN_ID` (skipping 73), use LOCALHOST discovery and a unique
Gazebo partition. Hold the host performance lock through the measurement.

Inside the container, use a fresh directory for the camera frames.

```bash
python3 src/script/exp_driver_motion.py --out test/results/driver-motion.json --frames /work/build/frames
python3 tools/plot_driver_motion.py test/results/driver-motion.json doc/experiments/charts/driver-motion.png
```

The plot needs Matplotlib. CI omits `--frames` and replays both engines
without a renderer. No external models are involved.

## Interpreting the measurements

The [A-216](../../test/results/A-216.json) fixture holds 0.5 rad for 3 s,
returns to zero for 0.5 s, then follows two 0.5 Hz cycles. The damping
target stays at zero velocity. Each trace pairs a command with the
post-step state. The first 100 ms retain every tick to resolve the step,
then every hundredth tick is shown. The metrics use all 75,000 ticks.
A-216 supplies the ±0.01 rad settling band, joint limit allowance and
10% relative RMS tolerance against its RK4 prediction. The arm must
stay in band for at least the final 0.5 s used for steady state and
return within the same band of zero before the sine begins.

The [Isaac test](https://github.com/ycpss91255-lab/isaac/blob/eeec3513403f864017542796c411fe2e8f9213d7/test/integration/pytest/test_driver_joint_motion.py)
commands two Jetbot wheels. To check its >1 rad per joint threshold,
a separate world widens the stops on two copies of the arm to ±100 rad
for the requested 30 rad of travel. After five warm-up ticks the probe
sends 10 rad/s for 180 ticks. The first trace row is the pre-command
reference. Sum signed angle increments modulo one turn. Require monotonic
simulation time at 60 Hz ±15% and a wall rate below 69 Hz. Gazebo uses
a fixed step, real-time factor 1 and a finite iteration count. Apply
the step's 2% tolerance to velocity readback too, so displacement alone
cannot mask a stale velocity channel.

![Position and velocity traces](charts/driver-motion.png)

## Video

The DART camera records the 5,000 Nm/rad arm. Use the 240 stamps in
`artifacts.dart_5000_sine` in order. Each SHA-256 covers the entire PPM.
The 4 s clip represents simulation time at 1× playback.

```bash
python3 - <<'PY'
import hashlib, json, pathlib
frames = json.load(open("test/results/driver-motion.json"))["artifacts"]["dart_5000_sine"]
for i, frame in enumerate(frames):
    source = pathlib.Path("build/frames") / (str(frame["stamp_ns"]) + ".ppm")
    assert hashlib.sha256(source.read_bytes()).hexdigest() == frame["sha256"]
    pathlib.Path(f"build/sine{i:03}.ppm").symlink_to(source.resolve())
PY
ffmpeg -framerate 60 -i build/sine%03d.ppm -pix_fmt yuv420p -c:v libx264 -crf 12 -movflags +faststart driver-motion.mp4
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,duration,nb_read_frames driver-motion.mp4
ffmpeg -i driver-motion.mp4 -vf mpdecimate=hi=0:lo=0:frac=0 -fps_mode vfr -f null -
```
