#!/usr/bin/env bash
# Record the B-218 velocity-bearing lanes using the probe and Gazebo Cameras.
set -euo pipefail
cd "$(dirname "$0")/../.."

output=.demo-artifacts
sim_image=${PHYSICS_IMAGE:-cyc/gazebo:test}
encoder=${PHYSICS_FFMPEG_IMAGE:-jrottenberg/ffmpeg:7.1-ubuntu}
mkdir -p "$output"
frames=$(mktemp -d "$output/carry.XXXXXX")
trap 'rm -rf -- "$frames"' EXIT
chmod a+rwx "$frames"
install -d -m 0777 "$frames/subcritical" "$frames/supercritical"

docker run --rm --label owner=gazebo-physics-r1 \
  -v "$PWD:/work" -w /work --entrypoint bash "$sim_image" -ec '
    source /opt/ros/jazzy/setup.bash
    LIBGL_ALWAYS_SOFTWARE=1 python3 tools/render_carry.py --frames "$1"
  ' bash "$frames"

encode() {
  docker run --rm --label owner=gazebo-physics-r1 \
    -v "$PWD:/work" -w /work --entrypoint ffmpeg "$encoder" "$@"
}
encode -hide_banner -loglevel error -y \
  -framerate 24 -pattern_type glob -i "$frames/subcritical/*.png" \
  -framerate 24 -pattern_type glob -i "$frames/supercritical/*.png" \
  -filter_complex '
    [0:v]drawtext=text=0.9 × critical speed · payload rides:fontcolor=white:fontsize=22:x=20:y=20:box=1:boxcolor=black@0.7[left];
    [1:v]drawtext=text=1.1 × critical speed · payload falls:fontcolor=white:fontsize=22:x=20:y=20:box=1:boxcolor=black@0.7[right];
    [left][right]hstack=shortest=1,scale=1280:-2
  ' -an -c:v libx264 -pix_fmt yuv420p -movflags +faststart "$output/demo.mp4"
test "$(stat -c %s "$output/demo.mp4")" -lt 9500000
