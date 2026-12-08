import math
import subprocess
import sys

import pytest


def test_tb3_route_law():
    import exp_tb3_open_loop as sweep

    straight = sweep.ideal_trace("straight", 0.288)
    square = sweep.ideal_trace("square", 0.288)
    assert len(straight) == 365
    assert len(square) == 5497
    assert straight[-1] == pytest.approx((1, 0, 0))
    assert square[458] == pytest.approx((1, 0, math.pi / 2))
    assert square[-1] == pytest.approx((0, 0, 6 * math.pi))


def test_tb3_missing_model(monkeypatch, tmp_path):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    output = tmp_path / "result.json"
    completed = subprocess.run([sys.executable, "-m", "exp_tb3_open_loop", "--out", str(output)],
                               capture_output=True, text=True, check=False)
    assert completed.returncode == 2
    assert "needs local models" in completed.stderr
    assert not output.exists()
