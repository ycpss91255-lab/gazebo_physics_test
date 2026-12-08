"""Common command line for one result per experiment."""

import argparse
from pathlib import Path
import sys

from . import laws
from .schema import gazebo_result, write


def execute(item, driver, measure, out):
    params, measurements, verdicts, differences = measure()
    checks = []
    if item == "B-220":
        checks = [v for v in verdicts if v["id"] in {"plate_lock_error", "plate_angle_error"}]
    result = gazebo_result(item, driver, params, measurements, laws.grade(item, params, measurements, "gazebo"),
                           checks=checks, differences=differences)
    write(out, result)
    print(f"{item}: {'PASS' if result['pass'] else 'FAIL'} ({out})")
    return result["pass"]


def main(item, measure):
    parser = argparse.ArgumentParser(description=f"Run Gazebo physics experiment {item}")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    return 0 if execute(item, Path(sys.argv[0]).stem, measure, args.out) else 1
