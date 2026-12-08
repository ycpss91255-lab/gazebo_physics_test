import pytest

import exp_cartpole_engine_pair as cartpole


def test_missing_model_reports_local_requirement(tmp_path, monkeypatch):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    with pytest.raises(FileNotFoundError, match="needs local models"):
        cartpole.load_model()


def test_peak_travel_uses_initial_angle_and_counts_nonfinite_rows():
    rows = [
        [1, [[0.1, 0, 0, 0], [-0.4, 0, 0, 0]], []],
        [2, [[0.2, float("nan"), 0, 0], [3, 0, 0, 0]], []],
        [3, [[0.3, 0, 0, 0], [0.8, 0, 0, 0]], []],
    ]
    result = cartpole.summarize(rows, 0.01, (8, 1, 0.3, 0.05))
    assert result["nonfinite_samples"] == 1
    assert result["max_hinge_travel_rad"] == pytest.approx(0.8)
    assert result["trace"][2][1:] == [None] * 3


def test_coupled_kinetic_energy():
    assert cartpole.energy((8, 1, 0.3, 0.05), 0, 1, 2) == pytest.approx(
        4.5 + 0.6 + 0.28 + 2 * 9.81 * 0.3
    )
