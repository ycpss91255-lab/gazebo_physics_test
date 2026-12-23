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


def test_missing_models_skip_without_result(tmp_path, monkeypatch, capsys):
    output = tmp_path / "result.json"
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    monkeypatch.setattr("sys.argv", ["cartpole", "--out", str(output)])
    assert cartpole.main() == 0
    assert capsys.readouterr().out.startswith("cartpole-engine-pair: needs local models")
    assert not output.exists()


def test_staged_source_is_verified(tmp_path, monkeypatch):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    source = tmp_path / "upstream/newton/cartpole_mjc.usda"
    converted = tmp_path / "tmp/gazebo_physics_test-127/world.sdf"
    for path in (source, converted):
        path.parent.mkdir(parents=True)
        path.touch()
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        cartpole.load_model()


@pytest.mark.parametrize("cart,speed,cm_ok,energy_ok", [
    (0, 0, True, True),
    (0.1, 0, False, True),
    (0, 1, True, False),
])
def test_passive_bounds(cart, speed, cm_ok, energy_ok):
    rows = [(1, ((cart, speed), (0, 0)), [])]
    result = cartpole.summarize(rows, 0.01, (8, 1, 0.3, 0.05))
    assert result["cm_pass"] is cm_ok
    assert result["energy_pass"] is energy_ok
    assert result["max_cm_drift_m"] == pytest.approx(cart)
    assert result["cm_drift_bound_m"] == pytest.approx(0.05 * 0.01 * cart / 9)
