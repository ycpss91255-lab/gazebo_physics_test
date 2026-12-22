import json
from pathlib import Path

import pytest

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
    assert trace["top_contact_loss"]["time_s"] == .003


def test_matched_viz_uses_reference_physics_steps():
    reference = adapt("D1-viz")["measurements"]["frames"]
    actual = recorded("D1-viz", "isaac-matched")["measurements"]["frames"]
    for observed, expected in zip(actual, reference, strict=True):
        assert observed["k"] == expected["k"]
        assert observed["sample_id"] == observed["physics_step"] == expected["step"]
        assert observed["t_s"] == pytest.approx(expected["t_s"])
        assert observed["cmd_x_m"] == pytest.approx(expected["cmd_x_m"])
        assert round(observed["sensor_stamp_ns"] / (1e9 * observed["sample_dt_s"])) == expected["step"]


def test_d1_backoff_rejects_producer_prediction_as_ground_truth():
    record = recorded("D1")
    cube = record["measurements"]["points"][0]["cube"]
    cube["contact_backoff_mm"] = cube["predicted_backoff_mm"] = 99
    assert any(row["id"] == "backoff_0" and row["pass"] is False
               for row in laws.grade("D1", record["params"], record["measurements"], "gazebo"))


@pytest.mark.parametrize(("item", "cases"), [
    ("A-219", ("effort_clamp", "points")),
    ("A-227", ("coupling",)),
    ("D2", ("points",)),
])
def test_regenerated_solver_cases_include_health(item, cases):
    rows = recorded(item)["measurements"]
    for key in cases:
        rows = rows[key]
    if isinstance(rows, dict):
        rows = [rows]
    assert rows and all(row.get("solver_health") == "ok" for row in rows)


def test_matched_tables_key_viz_readings_by_reference_physics_step():
    from tools.compare import matched_rows

    lines = matched_rows("D1-viz", Path("test/results"), None, adapt("D1-viz"))
    assert any(line.startswith("| frames[10000,step 60].t_s | 1 | 1 (+0.0%) |") for line in lines)


@pytest.mark.parametrize("engine", ["isaac", "gazebo", "mujoco"])
@pytest.mark.parametrize("sign", [-1, 1])
def test_d1_relative_backoff_at_every_gain(engine, sign):
    record = recorded("D1")
    data = record["measurements"]
    if engine == "isaac":
        data["points"] = [p for p in data["points"] if p["drive_lane"] == "FF"]
        data["backoff_loglog_slope"] = {}
    for fraction, expected in [(0.15, True), (0.150001, False)]:
        for point in data["points"]:
            pred = laws.push_backoff_mm(.5, 1, 0, .4, point["stiffness"])
            point["cube"]["contact_backoff_mm"] = pred + sign * fraction * pred
        checks = laws.grade("D1", record["params"], data, engine)
        assert [row["pass"] for row in checks if row["id"].startswith("backoff_")] == [
            expected for point in data["points"]]
