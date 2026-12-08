#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."

case "${1:-carry}" in
  carry) item=B-218 ;;
  d1) item=D1 ;;
  *) printf 'usage: %s [carry|d1]\n' "$0" >&2; exit 2 ;;
esac

image=${PHYSICS_VIDEO_IMAGE:-${PHYSICS_IMAGE:-}}
: "${image:?Set PHYSICS_VIDEO_IMAGE to a Gazebo image with the video dependencies}"
output=.demo-artifacts
mkdir -p "$output"
rm -f -- "$output/demo.mp4"

mounts=()
if [[ -n ${PHYSICS_FFMPEG:-} ]]; then
  mounts=(-v "$(realpath "$PHYSICS_FFMPEG"):/usr/local/bin/ffmpeg:ro")
fi

docker run --rm --label "owner=${PHYSICS_VIDEO_OWNER:-gazebo-physics-video}" \
  --user "${PHYSICS_DOCKER_USER:-$(id -u):$(id -g)}" \
  "${mounts[@]}" -v "$PWD:/work" -w /work --entrypoint bash "$image" -ec '
    source /opt/ros/jazzy/setup.bash
    export LIBGL_ALWAYS_SOFTWARE=1
    cmake -S src/plugin/physics_probe -B build
    cmake --build build --parallel 2
    python3 src/script/record_law_videos.py --out .demo-artifacts/law-videos --item "$1"
  ' bash "$item"

cp -- "$output/law-videos/$item.mp4" "$output/demo.mp4"
