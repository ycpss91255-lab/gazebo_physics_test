import math

import pytest

import exp_openbase_fixed_twist


def test_world_frame_reference_and_tracking_errors():
    yaw = 0.2
    samples = [[60, [], [[0.49, 0.03, 0.02, math.cos(yaw / 2), 0, 0,
                          math.sin(yaw / 2), 0.5, 0, 0.49, -0.01, 0,
                          0.03, 0, 0, 0.2]]]]
    case = exp_openbase_fixed_twist.measure(samples, initial_z=0.01)
    assert case["trace"][0]["ideal_xy_m"] == [0.5, 0.0]
    assert case["max_horizontal_error_m"] == pytest.approx(math.hypot(0.01, 0.03))
    assert case["max_vertical_drift_m"] == pytest.approx(0.01)
    assert case["max_yaw_error_rad"] == pytest.approx(yaw)
    assert case["trace"][0]["linear_velocity_mps"] == [0.49, 0.03, -0.01]
    assert case["trace"][0]["angular_velocity_radps"] == [0, 0, 0.2]
