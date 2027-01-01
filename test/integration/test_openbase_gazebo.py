import json
import os
import subprocess
import sys

import pytest

import exp_openbase_fixed_twist as experiment
import exp_openbase_wheel_speed as wheel


@pytest.fixture(scope="module")
def cases(tmp_path_factory):
    minimal, wheeled = experiment.model_paths()
    if not (minimal.is_file() and wheeled.is_file()):
        pytest.skip("needs local models: converted minimal and wheeled OpenBase under ISAAC_TEST_MODELS")

    output = tmp_path_factory.mktemp("openbase") / "result.json"
    subprocess.run([sys.executable, experiment.__file__, "--out", str(output)], check=True)
    return json.loads(output.read_text())["cases"]


def test_openbase_isaac_matched_tracks_planar_law(cases):
    matched = cases["isaac_matched"]
    trace = matched["trace"]
    assert len(trace) == experiment.DURATION * experiment.FPS
    assert trace[-1]["ideal_xy_m"] == [1.5, 0.0]
    assert matched["max_horizontal_error_m"] < 1e-6
    assert matched["max_vertical_drift_m"] < 1e-6
    assert matched["max_yaw_error_rad"] < 1e-6
    for row in trace:
        assert row["linear_velocity_mps"] == pytest.approx([0.5, 0, 0], abs=1e-6)
        assert row["angular_velocity_radps"] == pytest.approx([0, 0, 0], abs=1e-6)


def test_openbase_velocity_overwrite_with_passive_wheels(cases):
    gravity_off = cases["gravity_off"]
    gravity_on = cases["gravity_on"]
    for case in (gravity_off, gravity_on):
        trace = case["trace"]
        assert len(trace) == experiment.DURATION * experiment.FPS
        assert trace[0]["linear_velocity_mps"][0] == pytest.approx(0.5)
        assert trace[-1]["ideal_xy_m"] == [1.5, 0.0]

    assert gravity_off["max_horizontal_error_m"] < 0.08
    assert gravity_off["max_vertical_drift_m"] < 0.005
    assert gravity_off["max_yaw_error_rad"] < 0.5
    assert gravity_on["trace"][0]["linear_velocity_mps"][2] == pytest.approx(-9.81 / experiment.FPS)
    assert gravity_off["max_abs_vertical_velocity_mps"] < gravity_on["max_abs_vertical_velocity_mps"]


def test_openbase_wheel_readback():
    if not wheel.model_path().is_file():
        pytest.skip("needs local models: converted wheeled OpenBase under ISAAC_TEST_MODELS")

    domain = int(os.environ["ROS_DOMAIN_ID"])
    rows, _ = wheel.simulate("dart", "fixed_combined", 20, domain)
    assert [j[1] for j in rows[0][1]] == pytest.approx([5]*3, abs=wheel.BAND)
