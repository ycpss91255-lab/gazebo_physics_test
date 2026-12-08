#!/usr/bin/env bash
# Record D1 or B-218 using the Gazebo probe and ogre2 cameras.
set -euo pipefail
cd "$(dirname "$0")/../.."

mode=${1:-carry}
case "$mode" in
  carry|d1) ;;
  *) printf 'usage: %s [carry|d1]\n' "$0" >&2; exit 2 ;;
esac

output=.demo-artifacts
sim_image=${PHYSICS_IMAGE:-cyc/gazebo:test}
encoder=${PHYSICS_FFMPEG_IMAGE:-jrottenberg/ffmpeg:7.1-ubuntu}
mkdir -p "$output"

if [[ "$mode" == d1 ]]; then
  chmod a+rwx "$output"
  probe=${PHYSICS_PROBE_BUILD:-$PWD/build}
  docker_args=()
  if [[ -n ${PHYSICS_DOCKER_USER:-} ]]; then
    docker_args+=(--user "$PHYSICS_DOCKER_USER")
  fi
  if [[ -n ${PHYSICS_FFMPEG:-} ]]; then
    docker_args+=(-v "$(realpath "$PHYSICS_FFMPEG"):/physics-ffmpeg:ro" -e PHYSICS_FFMPEG=/physics-ffmpeg)
  fi
  docker run --rm --label owner=gazebo-physics-r3 "${docker_args[@]}" \
    -e "PHYSICS_IMAGE=$sim_image" -v "$PWD:/work" -v "$probe:/probe:ro" -w /work --entrypoint bash "$sim_image" -ec '
      source /opt/ros/jazzy/setup.bash
      umask 000
      PHYSICS_PROBE_BUILD=/probe LIBGL_ALWAYS_SOFTWARE=1 python3 src/script/exp_l25_dynamic_interaction.py \
        --mode viz --out .demo-artifacts/d1.json
    '
  cp test/results/artifacts/D1-side-by-side.mp4 "$output/demo.mp4"
  test "$(stat -c %s "$output/demo.mp4")" -lt 9500000
  exit
fi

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
