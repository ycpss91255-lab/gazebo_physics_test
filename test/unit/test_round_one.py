import math

import pytest

from common import laws
from common.schema import validate


def test_p0_impulsive_start():
    assert 1 - laws.slip(0.5, 0.5) == pytest.approx(0.9745158)
    assert laws.teleport_check(0.01, 1)["pass"]
    assert not laws.teleport_check(0.05, 1)["pass"]


def test_a212_sag_and_slope():
    assert laws.sag_mm(10, 5000) == pytest.approx(19.62)
    assert laws.slope([10, 100], [2, 0.2]) == pytest.approx(-1)


def test_a227_supported_weight():
    assert laws.supported_masses([5, 5, 5]) == [15, 10, 5]
    assert sum(laws.sag_mm(mass, 5000) for mass in [15, 10, 5]) == pytest.approx(58.86)


def test_a189_convert_angular_only():
    assert laws.engine_gain(800 * math.pi / 180, "hinge") == pytest.approx(800)
    assert laws.engine_gain(800, "slide") == 800
    assert laws.effective_gain(1, 0.00125) == 800


def test_a216_critical_step():
    response = laws.ode_response([0.5] * 100, 1, 100, 20, 0.001)
    assert response[-1] == pytest.approx(0.5 * (1 - 2 / math.e), abs=1e-10)


def test_a219_force_cap():
    assert laws.hold_force(10, 49.05) == 49.05
    assert laws.hold_force(10, 117.72) == pytest.approx(98.1)


def test_b215_tracking_requires_contact():
    assert laws.pose_check(1e-8, 1e-5, 5)["pass"]
    assert not laws.pose_check(1e-8, 1e-5, 0)["pass"]
    assert not laws.pose_check(1e-6, 1e-5, 5)["pass"]


def test_b220_geometric_push():
    assert laws.push_distance(2, 1, 0.05, 0.15) == pytest.approx(1.2)


def test_b218_coulomb_boundary():
    prediction = laws.critical_speed(0.5, 1.1)
    assert laws.slip(prediction, 0.5) == pytest.approx(1.1)
    assert laws.bracket_check(3.1, 3.4, prediction)["pass"]
    assert not laws.bracket_check(2.0, 2.5, prediction)["pass"]


def test_schema_rejects_incomplete_result():
    with pytest.raises(ValueError):
        validate({"schema": "physics_test.result.v1"})


def test_teleport_backward_slide_fails_travel_limit_without_carrying():
    from common.kinematic import annotate_teleport

    result = annotate_teleport(dict(payload_carried=False, payload_travel_m=-0.249, plate_travel_m=3))
    assert not result["carried_by_teleport"]
    assert result["payload_travel_fraction"] == pytest.approx(0.083)

def test_teleport_trace_separates_supported_motion_from_fall():
    from common.kinematic import teleport_history

    def sample(step, plate_x, cube_x, cube_z):
        return [step, [], [[plate_x, 0, 0.6, 1, 0, 0, 0, 0, 1],
                           [cube_x, 0, cube_z, 1, 0, 0, 0, 0, 0]]]

    samples = [sample(1, 0, 0, 0.8), sample(2, 0.8, -0.001, 0.8),
               sample(3, 1.1, -0.015, 0.78), sample(4, 1.3, -0.15, 0.1),
               sample(5, 3, -0.249, 0.1)]
    trace = teleport_history(samples, 0, 0.001)
    assert trace["plate_max_reported_speed_mps"] == 0
    assert trace["max_abs_payload_travel_with_full_footprint_m"] == pytest.approx(0.001)
    assert trace["first_below_top_support"]["payload_travel_m"] == pytest.approx(-0.015)
    assert trace["first_near_ground"]["payload_travel_m"] == pytest.approx(-0.15)
    assert trace["end"]["payload_travel_m"] == pytest.approx(-0.249)
