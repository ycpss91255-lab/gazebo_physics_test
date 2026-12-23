"""Common command line for one result per experiment."""

import argparse
from functools import partial
from pathlib import Path
import sys

from . import laws
from .probe import MATCHED_DRIVES, UnstableDrive
from .schema import gazebo_result, write


DRIVE_ITEMS = frozenset(("A-212", "A-227", "A-216", "A-219", "C-229", "D1", "D2"))


def matched_variant(item, matched, requested):
    return (requested or "native-spring") if matched and item in DRIVE_ITEMS else None


def record_case_health(data):
    """Record health for repeated solver cases and retain explicit diagnostics."""
    if isinstance(data, dict):
        for key, child in data.items():
            if key != "trace":
                record_case_health(child)
    elif isinstance(data, list):
        for row in data:
            record_case_health(row)
            if isinstance(row, dict):
                row.setdefault("solver_health", laws.solver_health(row))


def execute(item, driver, measure, out, *, matched_drive=None, run_env=None):
    try:
        params, measurements, checks, differences = measure()
    except UnstableDrive as failure:
        if matched_drive is None:
            raise
        params = dict(isaac_matched=True)
        measurements, checks, differences = {"solver_failure": str(failure), "solver_health": "unstable"}, [], []
    if matched_drive:
        params.update(matched_drive=matched_drive, dt_s=1/60)
    matched = params.get("isaac_matched", False)
    if matched:
        params["lane"] = "isaac-matched"
        record_case_health(measurements)
        verdicts = [laws.unavailable("acceptance", "Informational Isaac-matched lane")]
    else:
        verdicts = laws.grade(item, params, measurements, "gazebo")
    result = gazebo_result(item, driver, params, measurements, verdicts,
                           checks=checks, differences=differences)
    if "artifacts" in measurements:
        result["artifacts"].update(measurements["artifacts"])
    if run_env is not None:
        result["run_env"].update(run_env)
    write(out, result)
    print(f"{item}: {'recorded' if matched else 'PASS' if result['pass'] else 'FAIL'} ({out})")
    return result["error"] is None if matched else result["pass"]


def main(item, measure, *, isaac_matched=False):
    parser = argparse.ArgumentParser(description=f"Run Gazebo physics experiment {item}")
    parser.add_argument("--out", required=True, type=Path)
    if isaac_matched:
        parser.add_argument("--isaac-matched", action="store_true")
        if item in DRIVE_ITEMS:
            parser.add_argument("--matched-drive", choices=MATCHED_DRIVES)
    args = parser.parse_args()
    matched = getattr(args, "isaac_matched", False)
    requested = getattr(args, "matched_drive", None)
    if requested and not matched:
        parser.error("--matched-drive requires --isaac-matched")
    variant = matched_variant(item, matched, requested)
    if matched:
        measure = partial(measure, isaac_matched=True, **({"matched_drive": variant} if variant else {}))
    return 0 if execute(item, Path(sys.argv[0]).stem, measure, args.out, matched_drive=variant) else 1
