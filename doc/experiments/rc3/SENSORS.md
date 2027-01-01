# D455 and VLP-16 on cyc-nuc-001

The [rc3 sensor results](../../../test/results/rc3-sensors) use Ogre2 EGL
with llvmpipe. The lab account could not open the AMD Radeon RX Vega M GH
render node. The radeonsi launch failed during EGL initialization.
The measurements include software rendering on the CPU. There is no GPU
allocation measurement for these runs.

The [D455 history](../../../test/results/d455-camera-cost.json) retains the
8.11.0 Radeon run in the top-level cases and the 8.16.0 workstation run
under `workstation_replay`. The [VLP-16 history](../../../test/results/vlp16-lidar-cost.json)
retains the workstation sweep. Both workstation sweeps used a discrete
GPU through D3D12. Changing renderers prevents attributing rate differences
to the release alone.

## Reproduce the software runs

Use a fresh job directory containing the checkout in `repo`, an empty
`out`, and the single staged VLP-16 profile under `models` at the relative
path specified by [the driver](../../../src/script/exp_vlp16_lidar_cost.py).
The D455 scene needs no external model. Set `PERF_LOCK` to the shared
host performance lock. Reserve separate domains for the camera sweep
(170–193) and recording (154). LiDAR draws 28 different domains from
1–102 excluding 73. The driver generates a unique partition per launch.

Build the headless measurement layer on the lab host. The release comes
from the first line of the [experiment Dockerfile](../../../script/ci/experiments.Dockerfile)
at this revision. These experiments use the image's gz wrapper directly.

```bash
set -e
owner=gazebo_physics_test-149
image="gzws/$owner:probes"
base=$(awk 'NR == 1 {print $2}' repo/script/ci/experiments.Dockerfile)
docker build --label ws=gazebo_ws --label owner="$owner" -t "$image" - <<BUILD
FROM $base
USER root
RUN rm /etc/apt/sources.list.d/gazebo-stable.list && apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    cmake make libboost-dev ffmpeg python3-pil python3-pil.imagetk python3-tk \
    python3-numpy python3-matplotlib python3-pytest fonts-dejavu-core mesa-utils xvfb xauth
RUN apt-get install -y --no-install-recommends cppzmq-dev
BUILD
digest=$(docker image inspect "$image" --format '{{.Id}}')
lab_run() {
  flock "${PERF_LOCK:?}" docker run --rm -i --user 0:0 --cgroupns=private \
    --label ws=gazebo_ws --label owner="$owner" -e HOME=/tmp \
    -e ROS_DOMAIN_ID="$1" -e ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
    -e GZ_PARTITION="lab-$(cat /proc/sys/kernel/random/uuid)" \
    -e GALLIUM_DRIVER=llvmpipe -e LIBGL_ALWAYS_SOFTWARE=1 -e LP_NUM_THREADS=8 \
    -e ISAAC_TEST_MODELS=/models -e IMAGE_DIGEST="$digest" -e BASE_IMAGE="$base" \
    -v "$PWD/models:/models:ro" -v "$PWD/repo:/work:ro" -v "$PWD/out:/out" \
    -w /work --entrypoint bash "$image" -es
}
lab_run 155 <<'BUILD'
for probe in d455_capture vlp16_observer; do
  cmake -S src/plugin/$probe -B /out/$probe
  cmake --build /out/$probe --parallel 2
done
BUILD
lab_run 170 <<'SWEEP'
cat /proc/loadavg >/out/before
python3 src/script/exp_d455_camera_cost.py --collector /out/d455_capture/d455_capture \
  --measurement-host cyc-nuc-001 --image-digest "$IMAGE_DIGEST" --domain-start "$ROS_DOMAIN_ID" \
  --timeout 1200 --warmup 120 --steps 600 --repeats 3 --out /out/camera.json --work-dir /out/runs
cat /proc/loadavg >/out/after
grep -h 'GL_RENDERER =' /out/runs/*/render-home/.gz/rendering/ogre2.log
SWEEP
lab_run 153 <<'LIDAR'
python3 src/script/exp_vlp16_lidar_cost.py --host cyc-nuc-001 --software \
  --host-gpu 'AMD Radeon RX Vega M GH (device inaccessible)' --repeats 7 \
  --observer /out/vlp16_observer/vlp16_observer --out /out/lidar.json
LIDAR
```

## Recording and proof

The live preview waits for matching RGB and depth timestamps at 30 Hz
of simulation time. It holds each pair for two consecutive 16,666,667 ns
physics ticks. Each step reads the Xvfb screen. The manifest identifies
the actual panels by pixel markers and checks their hashes against the
subscriber log. Raw frames and timestamped sensor files need several GiB.
No encoder runs during capture.

Use the same shell and lock as above. The X server runs inside the container.

```bash
lab_run 154 <<'VIDEO'
export DISPLAY=:85
Xvfb :85 -screen 0 1280x720x24 -nolisten tcp &
mkdir /out/video
cat /proc/loadavg >/out/video/before
python3 src/script/exp_d455_camera_cost.py --collector /out/d455_capture/d455_capture \
  --measurement-host cyc-nuc-001 --image-digest "$IMAGE_DIGEST" --domain-start "$ROS_DOMAIN_ID" \
  --warmup 60 --steps 480 --stepped --out /out/video/video.json --work-dir /out/video/live
cd /out/video
cat /proc/loadavg >after
cat /proc/loadavg >encode-before
mkdir -p artifacts/d455-proof
cp live/run-01/workstation-frames.jsonl artifacts/d455-proof/rc3-frames.jsonl
ffmpeg -nostdin -v error -f rawvideo -pixel_format rgb24 -video_size 1280x720 -framerate 60 \
  -i live/run-01/desktop.rgb -c:v libx264 -threads 3 -crf 0 -pix_fmt yuv420p -movflags +faststart d455.mp4
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=avg_frame_rate,r_frame_rate,nb_read_frames,duration,width,height \
  -of json d455.mp4 >probe.json
ffmpeg -nostdin -i d455.mp4 -vf mpdecimate=hi=0:lo=0:frac=0 -fps_mode vfr -f null - 2>decimate.log
ffmpeg -nostdin -v error -i d455.mp4 -f framehash -hash sha256 decoded.txt
cat /proc/loadavg >encode-after
VIDEO
lab_run 156 <<'REPORT'
out=/out/rc3-sensors
python3 src/script/sensor_cost_report.py --sweep /out --video /out/video \
  --lidar /out/lidar.json --image "$BASE_IMAGE" --out "$out"
python3 tools/plot_results.py "$out/d455-camera-cost.png" \
  --title 'D455 camera cost on cyc-nuc-001 | rc3 · llvmpipe · 3 launches per case' \
  d455 "$out/d455-camera-cost.json"
python3 tools/plot_vlp16_lidar_cost.py "$out/vlp16-lidar-cost.json" "$out/vlp16-lidar-cost.png"
REPORT
```

Keep only the generated `rc3-sensors` directory under `test/results`.
The video report measures 359 intervals between 360 grabs. The callback
timestamps and screen reads use the same monotonic clock on Linux. Their
separate spans distinguish the simulation rate from the grab rate. The
launch CPU averages cover the whole measurement. The driver requests 480 steps and stops at the first poll that reaches the target. This run covered 481 steps, including
121 steps after recording. Playback duration is six seconds at 60 fps.
