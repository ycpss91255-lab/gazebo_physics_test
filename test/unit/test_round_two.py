"""Round-two measurement and report regressions."""
import pytest


def test_teleport_trace_distinguishes_supported_and_falling_motion():
    from common.kinematic import teleport_history

    def row(step, plate_x, cube_x, cube_z, contact):
        return [step, [], [[plate_x, 0, .6, 1, 0, 0, 0, 0, contact],
                            [cube_x, 0, cube_z, 1, 0, 0, 0, 0, False]]]

    trace = teleport_history([row(1, 0, 0, .8, True), row(2, .7, 0, .8, True),
                              row(3, 1, -.02, .78, True), row(4, 1.5, -.25, .1, False)], 0, .001)
    assert trace["max_abs_supported_payload_travel_m"] == 0
    assert trace["end"]["payload_travel_m"] == -.25


def test_triangular_carry_command():
    from common.interaction import triangular

    assert triangular(0) == (0, 0)
    assert triangular(2.5) == pytest.approx((2.34375, 1.875))
    assert triangular(5) == pytest.approx((4.6875, 0))
    assert triangular(7) == triangular(5)


def test_report_keeps_peer_sha_and_missing_peer_items(tmp_path):
    from tools.compare import render

    report = render(tmp_path, "12345678")
    assert "12345678" in report
    assert "| Isaac | Gazebo | MuJoCo | Agreement |" in report
    assert "N/A (no recording)" in report
