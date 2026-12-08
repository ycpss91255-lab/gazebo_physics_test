"""Common command line for one result per experiment."""

import argparse
from pathlib import Path
import sys

from . import laws
from .schema import gazebo_result, write


def execute(item, driver, measure, out):
    params, measurements, checks, differences = measure()
    matched = params.get("isaac_matched", False)
    if matched:
        params["lane"] = "isaac-matched"
        verdicts = [laws.unavailable("acceptance", "Informational Isaac-matched lane")]
    else:
        verdicts = laws.grade(item, params, measurements, "gazebo")
    result = gazebo_result(item, driver, params, measurements, verdicts,
                           checks=checks, differences=differences)
    if "artifacts" in measurements:
        result["artifacts"].update(measurements["artifacts"])
    write(out, result)
    print(f"{item}: {'recorded' if matched else 'PASS' if result['pass'] else 'FAIL'} ({out})")
    return result["error"] is None if matched else result["pass"]


def main(item, measure, *, isaac_matched=False):
    parser = argparse.ArgumentParser(description=f"Run Gazebo physics experiment {item}")
    parser.add_argument("--out", required=True, type=Path)
    if isaac_matched:
        parser.add_argument("--isaac-matched", action="store_true")
    args = parser.parse_args()
    if getattr(args, "isaac_matched", False):
        original = measure
        measure = lambda: original(isaac_matched=True)
    return 0 if execute(item, Path(sys.argv[0]).stem, measure, args.out) else 1
