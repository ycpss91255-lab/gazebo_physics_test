from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "script/ci"))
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
