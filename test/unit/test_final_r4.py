import json
from pathlib import Path

from common import laws
from common.kinematic import carry_trace
from tools.compare import status
from tools.isaac_adapter import adapt


def recorded(item, folder=""):
    return json.loads((Path("test/results") / folder / f"{item}.json").read_text())


def test_isaac_viz_law_cannot_pass_on_nonblack_frames():
    result = adapt("D1-viz")
    assert status(result) in {"FAIL", "N/A"}
    assert all(not row["id"].startswith("nonblack") for row in result["laws"])


def test_carry_regime_excludes_rotation_after_footprint_loss():
    plate = [0, 0, .6, 1, 0, 0, 0, 0, 1]
    cube = [0, 0, .8, 1, 0, 0, 0, 0, 0]
    trace = carry_trace([
        (1, [], [plate, cube]),
        (2, [], [[.91, *plate[1:]], cube]),
        (3, [], [[1.0, *plate[1:]], [*cube[:3], .924, 0, .383, *cube[7:]]]),
        (4, [], [[1.1, *plate[1:8], 0], [0, 0, .7, 0, 0, 1, 0, 0, 0]]),
    ], 0, .001)
    assert laws.payload_regime(trace["regime_pitch_deg"]) == "slide"
    assert trace["top_contact_loss"]["time_s"] == .004


def test_matched_viz_uses_reference_physics_steps():
    reference = adapt("D1-viz")["measurements"]["frames"]
    actual = recorded("D1-viz", "isaac-matched")["measurements"]["frames"]
    assert {(p["k"], p["sample_id"], p["t_s"]) for p in actual} == {
        (p["k"], p["step"], p["t_s"]) for p in reference
    }


def test_d1_backoff_rejects_producer_prediction_as_ground_truth():
    record = recorded("D1")
    cube = record["measurements"]["points"][0]["cube"]
    cube["contact_backoff_mm"] = cube["predicted_backoff_mm"] = 99
    assert any(row["id"] == "backoff_0" and row["pass"] is False
               for row in laws.grade("D1", record["params"], record["measurements"], "gazebo"))


def test_regenerated_solver_cases_include_health():
    for item, cases in (("A-219", ("effort_clamp", "points")),
                        ("A-227", ("chain", "per_joint")), ("D2", ("points",))):
        rows = recorded(item)["measurements"]
        for key in cases:
            rows = rows[key]
        assert all(row.get("solver_health") == "ok" for row in rows), item


def test_matched_tables_key_viz_readings_by_reference_physics_step():
    from tools.compare import matched_rows

    lines = matched_rows("D1-viz", Path("test/results"), None, adapt("D1-viz"))
    assert any(line.startswith("| frames[10000,step 60].t_s | 1 | 1 (0.0%) |") for line in lines)
