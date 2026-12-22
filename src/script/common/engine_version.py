"""Read engine versions from the ROS vendor package metadata."""

import re
import subprocess
from functools import lru_cache


def vendor_version(metadata):
    match = re.search(r"Vendor package for: gz-[\w-]+ (\d+\.\d+\.\d+)", metadata)
    if not match:
        raise ValueError("Gazebo vendor metadata has no upstream version")
    return match.group(1)


@lru_cache
def package_version(name):
    metadata = subprocess.check_output(
        ["dpkg-query", "-s", f"ros-jazzy-gz-{name}-vendor"], text=True, stderr=subprocess.PIPE
    )
    return vendor_version(metadata)


def gazebo_version():
    return dict(gz_sim=package_version("sim"), gz_physics=package_version("physics"),
                physics_plugin="dartsim")


def messaging_versions():
    versions = {}
    for name in ("transport", "msgs"):
        try:
            versions[f"gz_{name}"] = package_version(name)
        except (FileNotFoundError, subprocess.CalledProcessError, ValueError):
            continue
    return versions
