set -euo pipefail

image=gazebo-issue-115:ci
out=.ci-experiments
mkdir -p "$out"
docker run --rm --label owner=gazebo_physics_test-115 \
  --user "$(id -u):$(id -g)" --volume "$PWD:/work" --workdir /work \
  --env HOME=/tmp --env PHYSICS_IMAGE="$image" --env PYTHONPATH=src/script \
  --env ROS_DOMAIN_ID="$((1 + RANDOM % 101))" --env ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
  --env GZ_PARTITION="experiments-$(cat /proc/sys/kernel/random/uuid)" \
  --env LIBGL_ALWAYS_SOFTWARE=1 --env LP_NUM_THREADS=2 \
  --env PHYSICS_ARTIFACT_DIR="$out/artifacts" --entrypoint bash "$image" -ec '
    source /opt/ros/jazzy/setup.bash
    export PHYSICS_PROBE_BUILD="$(mktemp -d)"
    cmake -S src/plugin/physics_probe -B "$PHYSICS_PROBE_BUILD"
    cmake --build "$PHYSICS_PROBE_BUILD" --parallel 2
    python3 script/ci/run_experiments.py "$@"
  ' bash --out-dir "$out" "$@"
