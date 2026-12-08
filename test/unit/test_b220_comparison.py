import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from compare import push_teleport_report


def test_b220_comparison_reports_displacement_and_limits_agreement_to_measured_timestep():
    evidence = {
        "isaac_displacement_m": 1.193331,
        "trials": [
            {"configuration": "bullet-featherstone-1ms", "dt_s": .001, "lanes": [
                {"carrier": "static", "cube_displacement_m": 1.1804,
                 "relative_displacement_error": -.0108, "within_5_percent": True},
                {"carrier": "dynamic", "cube_displacement_m": 1.67925,
                 "relative_displacement_error": .4072, "within_5_percent": False},
            ]},
            {"configuration": "bullet-featherstone-60hz", "dt_s": 1 / 60, "lanes": [
                {"carrier": "static", "cube_displacement_m": .0903,
                 "relative_displacement_error": -.9243, "within_5_percent": False},
                {"carrier": "dynamic", "cube_displacement_m": .0219,
                 "relative_displacement_error": -.9816, "within_5_percent": False},
            ]},
        ],
    }
    rows, agreement = push_teleport_report(evidence)
    table = "\n".join(rows)
    assert "| bullet-featherstone-1ms | 1 | 1.1804 | 1.67925 |" in table
    assert "| bullet-featherstone-60hz | 16.6667 | 0.0903 | 0.0219 |" in table
    assert agreement == ("Gazebo Bullet Featherstone static pose teleport matches Isaac displacement "
                         "within 5% at 1 ms. The 60 Hz trials do not agree.")


def test_b220_comparison_preserves_existing_agreement_without_a_match():
    assert push_teleport_report(None) == ([], None)
    evidence = {"isaac_displacement_m": 1.193331, "trials": []}
    assert push_teleport_report(evidence)[1] is None
