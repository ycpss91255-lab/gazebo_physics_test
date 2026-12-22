import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from common.schema import validate, write
from run_all import EXPERIMENTS

STANDALONE = {
    "analytic-collision-import": "exp_collision_import",
    "A-212-load": "exp_drive_precision_load",
    "B-220": "exp_l2_push_dynamic",
    "B-220-teleport": "common.b220_teleport",
    "C-221-artic": "exp_l2_loop_joint_artic",
    "planar-drive": "exp_planar_drive",
    "planar-cmd-vel": "exp_planar_cmd_vel",
    "D2-fine-dt": "exp_d2_fine_timestep",
    "urdf-inertial-fidelity": "exp_import_fidelity",
}
MODEL_DRIVERS = {
    "pallet-entry-map": "exp_pallet_entry_map",
    "vendor-collision-inventory": "exp_vendor_collision",
}
BASELINES = Path("test/results")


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
    validate(fresh)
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
    validate(fresh)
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
        completed = subprocess.run([sys.executable, "-m", module, "--out", str(path)],
                                   env=dict(os.environ, ISAAC_TEST_MODELS=directory),
                                   check=True, text=True, stdout=subprocess.PIPE)
        print(completed.stdout, end="", flush=True)
        if path.exists() or not any(line.startswith(f"{item}: needs local models")
                                    for line in completed.stdout.splitlines()):
            raise ValueError("driver did not report the missing local models")


def run(item, module, output):
    path = output / f"{item}.json"
    path.unlink(missing_ok=True)
    command = [sys.executable, "-m", module, "--out", str(path)]
    if module == "run_all":
        command = [sys.executable, "-m", module, "--item", f"#{item}" if item in {"94", "209"} else item,
                   "--out-dir", str(output)]
    completed = subprocess.run(command)
    if not path.is_file():
        raise ValueError(f"driver exited {completed.returncode} without writing a result")
    fresh = json.loads(path.read_text())
    fresh["ros_domain_id"] = int(os.environ["ROS_DOMAIN_ID"])
    if item == "B-220-teleport":
        path.write_text(json.dumps(fresh, indent=2, allow_nan=False) + "\n")
    else:
        write(path, fresh)
    committed = json.loads((BASELINES / path.name).read_text())
    if item == "A-212-load":
        committed["params"]["ros_domain_id"] = os.environ["ROS_DOMAIN_ID"]
    if item in {"B-220-teleport", "C-221-artic"}:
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
    parser = argparse.ArgumentParser(description="Run and validate the Gazebo CI experiments")
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--item", action="append", choices=experiments | MODEL_DRIVERS)
    args = parser.parse_args()
    if args.out_dir.resolve().is_relative_to(BASELINES.resolve()):
        parser.error("--out-dir must be outside the committed results directory")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    summary = ["| Experiment | Outcome | Duration |", "| --- | --- | ---: |"]
    failed = False
    for item in args.item or experiments | MODEL_DRIVERS:
        start = monotonic()
        try:
            if item in MODEL_DRIVERS:
                verify_model_skip(item, MODEL_DRIVERS[item])
                status = "Skip — needs local models (`ISAAC_TEST_MODELS`)"
            else:
                run(item, experiments[item], args.out_dir)
                status = "Pass"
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
