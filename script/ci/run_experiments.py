import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic
from uuid import uuid4

from common.cli import DRIVE_ITEMS
from common.probe import MATCHED_DRIVES
from common.schema import validate
from run_all import EXPERIMENTS

STANDALONE = {
    "driver-motion": "exp_driver_motion",
    "analytic-collision-import": "exp_collision_import",
    "A-212-load": "exp_drive_precision_load",
    "B-220": "exp_l2_push_dynamic",
    "B-220-teleport": "common.b220_teleport",
    "C-221-artic": "exp_l2_loop_joint_artic",
    "planar-drive": "exp_planar_drive",
    "planar-cmd-vel": "exp_planar_cmd_vel",
    "D2-fine-dt": "exp_d2_fine_timestep",
    "convex-pocket": "exp_convex_pocket",
    "convex-pocket-fine": "exp_convex_pocket",
    "sag-import-modes": "exp_sag_import_modes",
    "urdf-inertial-fidelity": "exp_import_fidelity",
}
MODEL_DRIVERS = {
    "issue-83/94-local": "exp_modela_stability",
    "132": "exp_tb3_open_loop",
    "tb3-wheel-colliders": "exp_tb3_wheel_colliders",
    "jetbot-240hz": "exp_jetbot_240hz",
    "cartpole-engine-pair": "exp_cartpole_engine_pair",
    "proto-sag": "exp_proto_sag",
    "openbase-fixed-twist": "exp_openbase_fixed_twist",
    "openbase-import": "exp_openbase_import",
    "openbase-wheel-speed": "exp_openbase_wheel_speed",
    "urdf-mesh-collision": "exp_urdf_mesh_collision",
    "pallet-entry-map": "exp_pallet_entry_map",
    "pallet-insertion": "exp_pallet_insertion",
    "vendor-collision-inventory": "exp_vendor_collision",
    "vlp16-lidar-cost": "exp_vlp16_lidar_cost",
}
HOST_SKIPS = {"d455-camera-cost": "needs a dedicated render host for camera performance measurements"}
BASELINES = Path("test/results")
MATCHED = {
    f"isaac-matched/{item}": ("run_all", Path(f"isaac-matched/{item}.json"), ("--isaac-matched",))
    for item in ("209", "94", "A-189", "B-215", "B-218", "B-220", "C-221", "D1-viz")
} | {
    f"isaac-matched/{drive}/{item}": (
        "run_all", Path(f"isaac-matched/{drive}/{item}.json"), ("--isaac-matched", "--matched-drive", drive)
    )
    for drive in MATCHED_DRIVES for item in sorted(DRIVE_ITEMS)
} | {
    "isaac-matched/B-218-standalone": (
        "exp_l2_carry_speed_limit", Path("isaac-matched/B-218.json"), ("--isaac-matched",)
    )
}
ARTIFACT_FIELDS = {"artifacts", "png", "gif", "mp4"}


def compare(observed, expected, label, scale=0, floor=1e-8):
    if isinstance(expected, list):
        if not isinstance(observed, list) or len(observed) != len(expected):
            raise ValueError(f"{label}: committed observation has a different shape")
        scales = scale if isinstance(scale, list) and len(scale) == len(expected) else [scale] * len(expected)
        for index, (actual, original, limit) in enumerate(zip(observed, expected, scales)):
            compare(actual, original, f"{label}[{index}]", limit, floor)
        return
    if type(expected) in (int, float):
        limits = scale if isinstance(scale, list) else [scale]
        tolerance = max(floor, abs(expected) * .05, *(abs(v) * .1 for v in limits if type(v) in (int, float)))
        matches = type(observed) in (int, float) and math.isclose(observed, expected, abs_tol=tolerance, rel_tol=0)
    else:
        matches = type(observed) is type(expected) and observed == expected
    if not matches:
        raise ValueError(f"{label}: {observed!r} differs from committed observation {expected!r}")


def verify_identity(fresh, committed):
    if fresh["engine"] != "gazebo" or fresh["item"] != committed["item"] or fresh["params"] != committed["params"]:
        raise ValueError("result identity or prescribed parameters differ from the committed result")
    if fresh["error"] is not None:
        raise ValueError(f"driver reported an error: {fresh['error']}")


def verify_result(fresh, committed):
    verify_identity(fresh, committed)
    actual = fresh["laws"] + fresh["checks"]
    baseline_verdicts = committed["laws"] + committed["checks"]
    failed = [row for row in actual if row["pass"] is False]
    if failed:
        raise ValueError(f"failed law: {failed[0]}")
    if not fresh["pass"] or not actual or not any(row["pass"] is True for row in actual):
        raise ValueError("result has no passing law evidence")
    if [row["id"] for row in actual] != [row["id"] for row in baseline_verdicts]:
        raise ValueError("verdict inventory differs from the committed result")
    for row, baseline in zip(actual, baseline_verdicts):
        label = row["id"]
        if row["pass"] is not baseline["pass"]:
            raise ValueError(f"{label}: verdict status differs from the committed result")
        observed = row.get("observed", row.get("value"))
        expected = baseline.get("observed", baseline.get("value"))
        compare(observed, expected, label, baseline.get("predicted", baseline.get("expected")))


def compare_measurements(actual, expected, label):
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() - ARTIFACT_FIELDS != expected.keys() - ARTIFACT_FIELDS:
            raise ValueError(f"{label}: committed observation has different fields")
        for key, value in expected.items():
            if key not in ARTIFACT_FIELDS:
                compare_measurements(actual[key], value, f"{label}.{key}")
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            raise ValueError(f"{label}: committed observation has a different shape")
        for index, (value, reference) in enumerate(zip(actual, expected)):
            compare_measurements(value, reference, f"{label}[{index}]")
    elif type(expected) is int and type(actual) is int and actual != expected:
        raise ValueError(f"{label}: {actual!r} differs from committed observation {expected!r}")
    else:
        compare(actual, expected, label)


def verify_matched(fresh, committed):
    verify_identity(fresh, committed)
    if any(fresh[key] != committed[key] for key in ("pass", "laws", "checks")):
        raise ValueError("Replay verdicts differ from the committed result")
    compare_measurements(fresh["measurements"], committed["measurements"], "measurements")


def verify_diagnostic(item, fresh, committed):
    if item == "B-220-teleport":
        configurations = [row["configuration"] for row in committed["trials"]]
        if [row["configuration"] for row in fresh["trials"]] != configurations:
            raise ValueError("teleport trial inventory differs from the committed result")
        for trial, reference in zip(fresh["trials"], committed["trials"]):
            if [row["carrier"] for row in trial["lanes"]] != [row["carrier"] for row in reference["lanes"]]:
                raise ValueError("teleport carrier inventory differs from the committed result")
            for lane, baseline in zip(trial["lanes"], reference["lanes"]):
                label = f"{trial['configuration']} {lane['carrier']}"
                compare(lane["cube_displacement_m"], baseline["cube_displacement_m"], label, floor=1e-4)
                if label == "bullet-featherstone-1ms static" and not lane["within_5_percent"]:
                    raise ValueError("pose-only Bullet lane exceeds 5% of the Isaac displacement")
        return
    if fresh["params"] != committed["params"] or fresh["error"] is not None:
        raise ValueError("articulation diagnostic failed or changed parameters")
    keys = ("mechanism", "lane", "mass_kg")
    actual = fresh["measurements"]["lanes"]
    expected = committed["measurements"]["lanes"]
    compare([[row[key] for key in keys] for row in actual],
            [[row[key] for key in keys] for row in expected], "articulation lanes")
    for row, baseline in zip(actual, expected):
        compare([step["seam_give_m"] for step in row["trace"]],
                [step["seam_give_m"] for step in baseline["trace"]], "articulation seam", floor=1e-6)


def verify_fine_timestep(fresh, committed):
    verify_identity(fresh, committed)
    actual = fresh["measurements"]
    expected = committed["measurements"]
    compare([point["stiffness"] for point in actual["points"]],
            [point["stiffness"] for point in expected["points"]], "stiffness sweep")
    for key, value in expected["prediction"].items():
        compare(actual["prediction"][key], value, key)
    for point, baseline in zip(actual["points"], expected["points"], strict=True):
        label = f"stiffness {baseline['stiffness']}"
        for key in ("dt_s", "damping", "drive_lane", "solver_health"):
            compare(point[key], baseline[key], f"{label} {key}")
        for key in ("travel_m", "err_max_mm", "err_plateau_mean_mm", "err_settle_mm"):
            compare(point["carrier"][key], baseline["carrier"][key], f"{label} carrier {key}", floor=1e-4)
        for key in ("travel_m", "lag_mm", "final_z_m", "riding", "delivery_ok", "within_isaac_delivery_tolerance"):
            compare(point["payload"][key], baseline["payload"][key], f"{label} payload {key}", floor=1e-3)


def verify_import_fidelity(fresh, committed):
    verify_result(fresh, committed)
    for key, floor in (("mass_kg", 1e-4), ("inertia_diagonal_kg_m2", 1e-5), ("collider_world_xyz_m", 1e-3)):
        compare(fresh["measurements"][key], committed["measurements"][key], key, floor=floor)


def verify_model_skip(item, module):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "result.json"
        options = ["--local-model", "--isaac-matched"] if item == "issue-83/94-local" else []
        label = "#94" if options else item
        completed = subprocess.run([sys.executable, "-m", module, *options, "--out", str(path)],
                                   env=dict(os.environ, ISAAC_TEST_MODELS=directory),
                                   check=True, text=True, stdout=subprocess.PIPE)
        print(completed.stdout, end="", flush=True)
        if path.exists() or not any(line.startswith(f"{label}: needs local models")
                                    for line in completed.stdout.splitlines()):
            raise ValueError("driver did not report the missing local models")


def replay_fields(path, *, diagnostic=False):
    result = json.loads(path.read_text())
    if not diagnostic:
        validate(result)
    result.pop("run_env", None)
    return result


def run(item, module, output):
    baseline = Path(f"{item}.json")
    options = ("--fine-control",) if item == "convex-pocket-fine" else ()
    if item in MATCHED:
        _, baseline, options = MATCHED[item]
    path = output / f"{item}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.unlink(missing_ok=True)
    command = [sys.executable, "-m", module, "--out", str(path)]
    if module == "run_all":
        experiment = baseline.stem
        command = [sys.executable, "-m", module, "--item", f"#{experiment}" if experiment in {"94", "209"} else experiment,
                   "--out-dir", str(path.parent)]
    command.extend(options)
    completed = subprocess.run(command)
    if not path.is_file():
        raise ValueError(f"driver exited {completed.returncode} without writing a result")
    diagnostic = item == "B-220-teleport"
    fresh = replay_fields(path, diagnostic=diagnostic)
    committed = replay_fields(BASELINES / baseline, diagnostic=diagnostic)
    if item == "convex-pocket":
        verify_matched(fresh, committed)
        if completed.returncode != 1 or fresh["pass"] is not False:
            raise ValueError("expected the recorded coarse-step height law failure")
        return
    if item in MATCHED:
        verify_matched(fresh, committed)
    elif item in {"B-220-teleport", "C-221-artic"}:
        verify_diagnostic(item, fresh, committed)
    elif item == "D2-fine-dt":
        verify_fine_timestep(fresh, committed)
    elif item == "urdf-inertial-fidelity":
        verify_import_fidelity(fresh, committed)
    else:
        verify_result(fresh, committed)
    completed.check_returncode()


def main():
    experiments = {item.lstrip("#"): "run_all" for item, _, _ in EXPERIMENTS} | STANDALONE
    experiments.update({item: module for item, (module, _, _) in MATCHED.items()})
    parser = argparse.ArgumentParser(description="Run and validate the Gazebo CI experiments")
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--item", action="append", choices=experiments | MODEL_DRIVERS | HOST_SKIPS)
    args = parser.parse_args()
    if args.out_dir.resolve().is_relative_to(BASELINES.resolve()):
        parser.error("--out-dir must be outside the committed results directory")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    summary = ["| Experiment | Outcome | Duration |", "| --- | --- | ---: |"]
    failed = False
    domain = int(os.environ.get("ROS_DOMAIN_ID", "1"))
    for item in args.item or experiments | MODEL_DRIVERS | HOST_SKIPS:
        if domain == 73:
            domain += 1
        os.environ.update(ROS_DOMAIN_ID=str(domain), GZ_PARTITION=f"experiments-{uuid4().hex}",
                          ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST")
        domain = domain % 101 + 1
        start = monotonic()
        try:
            if item in HOST_SKIPS:
                status = f"Skip — {HOST_SKIPS[item]}"
            elif item in MODEL_DRIVERS:
                verify_model_skip(item, MODEL_DRIVERS[item])
                status = "Skip — needs local models (`ISAAC_TEST_MODELS`)"
            else:
                run(item, experiments[item], args.out_dir)
                status = "Matched recorded height law failure" if item == "convex-pocket" else "Pass"
        except (ValueError, OSError, subprocess.CalledProcessError, KeyError) as error:
            print(f"{item}: {error}", file=sys.stderr, flush=True)
            status = "Fail"
            failed = True
        row = f"| {item} | {status} | {monotonic() - start:.1f} s |"
        print(row, flush=True)
        summary.append(row)
    report = "\n".join(summary) + "\n"
    (args.out_dir / "summary.md").write_text(report)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
