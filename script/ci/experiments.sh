set -euo pipefail

GZ_EXCLUDED_ROS_DOMAINS=(73)

_ros_domain_excluded() {
  local excluded
  for excluded in "${GZ_EXCLUDED_ROS_DOMAINS[@]}"; do
    if [[ "$1" == "$excluded" ]]; then return 0; fi
  done
  return 1
}

if _ros_domain_excluded "${ROS_DOMAIN_ID:-}"; then
  echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID is excluded" >&2
  exit 1
fi
domain=$((1 + RANDOM % 101))
while _ros_domain_excluded "$domain"; do
  domain=$((1 + RANDOM % 101))
done

image=gzws/gazebo_physics_test-145:rc3
read -r _ base < "$(dirname "${BASH_SOURCE[0]}")/experiments.Dockerfile"
echo "Gazebo experiment base $base"
out=.ci-experiments
mkdir -p "$out"
docker run --rm --label ws=gazebo_ws --label owner=gazebo_physics_test-145 \
  --user "$(id -u):$(id -g)" --volume "$PWD:/work" --workdir /work \
  --env HOME=/tmp --env PHYSICS_IMAGE="$base" --env PYTHONPATH=src/script \
  --env ROS_DOMAIN_ID="$domain" --env ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST \
  --env GZ_PARTITION="experiments-$(cat /proc/sys/kernel/random/uuid)" \
  --env LIBGL_ALWAYS_SOFTWARE=1 --env LP_NUM_THREADS=2 \
  --env PHYSICS_ARTIFACT_DIR="$out/artifacts" --entrypoint bash "$image" -ec '
    test "$(command -v gz)" = /usr/bin/gz
    if ! test -x /opt/ros/jazzy/lib/ros_gz_bridge/parameter_bridge; then
      echo "planar-cmd-vel requires Jazzy ros_gz_bridge/parameter_bridge" >&2
      exit 1
    fi
    version=$(gz sim --versions)
    echo "gz-sim $version"
    test "$version" = 8.16.0
    export PHYSICS_PROBE_BUILD="$(mktemp -d)"
    cmake -S src/plugin/physics_probe -B "$PHYSICS_PROBE_BUILD"
    cmake --build "$PHYSICS_PROBE_BUILD" --parallel 2
    python3 script/ci/run_experiments.py "$@"
  ' bash --out-dir "$out" "$@"
