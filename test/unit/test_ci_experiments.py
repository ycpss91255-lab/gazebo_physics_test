from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "script/ci"))
import run_experiments
from run_experiments import verify_result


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


@pytest.mark.parametrize("item, section", [
    ("A-212-load", "params"),
])
def test_ci_checks_current_run_metadata(item, section, monkeypatch, tmp_path):
    result = json.loads(Path(f"test/results/{item}.json").read_text())
    result[section]["ros_domain_id"] = "17"

    def replay(command):
        (tmp_path / f"{item}.json").write_text(json.dumps(result))
        return run_experiments.subprocess.CompletedProcess(command, 0)

    monkeypatch.setenv("ROS_DOMAIN_ID", "17")
    monkeypatch.setattr(run_experiments.subprocess, "run", replay)
    run_experiments.run(item, "run_all", tmp_path)
    result[section]["ros_domain_id"] = "0"
    with pytest.raises(ValueError, match="parameters|ros_domain_id"):
        run_experiments.run(item, "run_all", tmp_path)
