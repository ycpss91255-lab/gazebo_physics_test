import pytest

from common.cli import matched_variant


def test_matched_drive_defaults_to_native_spring():
    assert matched_variant("A-212", True, None) == "native-spring"


def test_effort_uses_free_motion_and_excludes_stop_reaction():
    from common.drive import infer_drive_effort

    rows = [(0, 0, 250000, 49.05), (-.01, -.04905, 250000, 49.05),
            (-.02, -.0981, 250000, 49.05), (-2, 0, 250000, 49.05)]
    effort, count = infer_drive_effort(rows, .01, 10)
    assert effort == pytest.approx(49.05)
    assert count == 2


def test_tipping_detector_retains_inversion_and_records_edge_events():
    from common.kinematic import carry_trace

    plate = [0, 0, .6, 1, 0, 0, 0, 0, 1, 0, 0]
    cube = [0, 0, .8, 1, 0, 0, 0, 0, 0, 0, 0]
    later_plate = [1, *plate[1:8], 0, 0, 0]
    later_cube = [0, 0, .6, 0, 0, 1, 0, 0, 0, 0, -1]
    trace = carry_trace([(1000, [], [plate, cube]),
                         (1001, [], [later_plate, later_cube])], 0, .001)
    assert trace["max_abs_payload_pitch_deg"] == pytest.approx(180)
    assert trace["trailing_edge_overhang"]["time_s"] == pytest.approx(1.001)
    assert trace["last_top_contact"]["time_s"] == pytest.approx(1)
