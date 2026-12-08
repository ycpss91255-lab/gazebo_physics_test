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
def gazebo_version():
    versions = {}
    for name in ("sim", "physics"):
        metadata = subprocess.check_output(
            ["dpkg-query", "-s", f"ros-jazzy-gz-{name}-vendor"], text=True
        )
        versions[f"gz_{name}"] = vendor_version(metadata)
    return {**versions, "physics_plugin": "dartsim"}
