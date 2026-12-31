from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "script/ci"))
import run_experiments
from run_experiments import MATCHED, verify_matched, verify_result


@pytest.mark.parametrize("change, message", [
    ("law", "failed law"),
    ("drift", "committed observation"),
    ("missing", "verdict inventory"),
])
def test_ci_rejects_regressed_result(change, message):
    reference = json.loads(Path("test/results/A-212.json").read_text())
    fresh = deepcopy(reference)
    row = fresh["laws"][0]
    if change == "law":
        row["pass"] = fresh["pass"] = False
    elif change == "drift":
        row["observed"] *= 2
    else:
        fresh["laws"].pop(0)
    with pytest.raises(ValueError, match=message):
        verify_result(fresh, reference)


def test_ci_schedules_every_matched_baseline(monkeypatch, tmp_path):
    runs = {}
    monkeypatch.setattr(run_experiments, "run", lambda item, module, output: runs.update({item: module}))
    monkeypatch.setattr(run_experiments, "verify_model_skip", lambda item, module: None)
    monkeypatch.setattr(sys, "argv", ["run_experiments", "--out-dir", str(tmp_path)])
    assert run_experiments.main() == 0
    assert {item: runs[item] for item in MATCHED} == {item: spec[0] for item, spec in MATCHED.items()}
    root = Path("test/results")
    assert {baseline for _, baseline, _ in MATCHED.values()} == {
        path.relative_to(root) for path in (root / "isaac-matched").rglob("*.json")
    }
    assert MATCHED["isaac-matched/B-218-standalone"] == (
        "exp_l2_carry_speed_limit", Path("isaac-matched/B-218.json"), ("--isaac-matched",)
    )


def test_ci_rejects_isaac_matched_measurement_drift():
    reference = json.loads(Path("test/results/isaac-matched/native-spring/A-212.json").read_text())
    verify_matched(reference, reference)
    fresh = deepcopy(reference)
    fresh["measurements"]["points"][0]["droop_mm"] *= 2
    with pytest.raises(ValueError, match="droop_mm.*committed observation"):
        verify_matched(fresh, reference)


def test_ci_schedules_every_top_level_baseline(monkeypatch, tmp_path):
    runs = set()
    skips = {}
    monkeypatch.setattr(run_experiments, "run", lambda item, module, output: runs.add(item))
    monkeypatch.setattr(run_experiments, "verify_model_skip", lambda item, module: skips.update({item: module}))
    monkeypatch.setattr(sys, "argv", ["run_experiments", "--out-dir", str(tmp_path)])
    assert run_experiments.main() == 0
    summary = (tmp_path / "summary.md").read_text()
    assert "d455-camera-cost" in run_experiments.HOST_SKIPS
    for item, reason in run_experiments.HOST_SKIPS.items():
        assert item not in runs
        assert f"| {item} | Skip — {reason} |" in summary
        runs.add(item)
    assert skips == run_experiments.MODEL_DRIVERS
    assert skips["issue-83/94-local"] == "exp_modela_stability"
    evidence = {
        "A-212-load-video-proof", "openbase-fixed-twist-video", "planar-cmd-vel-video",
        "sim-differences-pairing",
    }
    baselines = {path.stem for path in Path("test/results").glob("*.json")} - evidence
    assert baselines == {item for item in runs | skips.keys() if "/" not in item}


def test_ci_replays_known_coarse_pocket_failure(monkeypatch, tmp_path):
    baseline = Path("test/results/convex-pocket.json")
    result = json.loads(baseline.read_text())

    def replay(command):
        Path(command[-1]).write_text(json.dumps(result))
        return run_experiments.subprocess.CompletedProcess(command, 1)

    monkeypatch.setenv("ROS_DOMAIN_ID", "17")
    monkeypatch.setattr(run_experiments.subprocess, "run", replay)
    run_experiments.run("convex-pocket", "exp_convex_pocket", tmp_path)
    result["laws"][0]["observed"][1] = 0.3
    with pytest.raises(ValueError, match="verdict"):
        run_experiments.run("convex-pocket", "exp_convex_pocket", tmp_path)


@pytest.mark.parametrize("item", ["A-212-load", "isaac-matched/D1-viz", "planar-cmd-vel"])
def test_ci_ignores_only_run_environment(item, tmp_path):
    reference = json.loads(Path(f"test/results/{item}.json").read_text())
    fresh = deepcopy(reference)
    fresh["run_env"] = dict(image="another", ros_domain_id=17, gz_partition="new")
    path = tmp_path / "fresh.json"
    path.write_text(json.dumps(fresh))
    fresh = run_experiments.replay_fields(path)
    reference = run_experiments.replay_fields(Path(f"test/results/{item}.json"))
    assert "run_env" not in fresh
    assert json.loads(path.read_text())["run_env"]["ros_domain_id"] == 17
    verify_matched(fresh, reference)
    fresh["measurements"]["unexpected"] = True
    with pytest.raises(ValueError, match="different fields"):
        verify_matched(fresh, reference)
    fresh["params"]["unexpected"] = True
    with pytest.raises(ValueError, match="parameters"):
        verify_result(fresh, reference)


def test_isolated_replays(monkeypatch, tmp_path):
    import os

    runs = []
    monkeypatch.setenv("ROS_DOMAIN_ID", "72")
    monkeypatch.setenv("GZ_PARTITION", "batch")
    monkeypatch.setattr(run_experiments, "run", lambda *_: runs.append(
        (os.environ["ROS_DOMAIN_ID"], os.environ["GZ_PARTITION"])))
    monkeypatch.setattr(sys, "argv", ["run_experiments", "--out-dir", str(tmp_path),
                                    "--item", "P0", "--item", "A-212"])
    assert run_experiments.main() == 0
    assert len({domain for domain, _ in runs}) == 2
    assert all(domain not in {"73", "0"} for domain, _ in runs)
    assert len({partition for _, partition in runs}) == 2


def test_rc3_pin():
    image = Path("script/ci/experiments.Dockerfile").read_text().splitlines()[0]
    assert image == ("FROM ghcr.io/ycpss91255-lab/gazebo-sim:v0.1.0-rc3@sha256:"
                     "2141c97a6a50c054ae38cdd73dc0445cbd80288840f27332f0e9fa8d47899646")
