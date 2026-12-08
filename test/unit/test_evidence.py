import json
from pathlib import Path

import pytest

from common import laws
from common.schema import write


def result(item):
    return json.loads(Path(f"test/results/{item.lstrip('#')}.json").read_text())


@pytest.mark.parametrize(("item", "path"), [
    ("P0", "pairs"), ("A-212", "damping_control.points"),
    ("A-227", "chain.per_joint"), ("A-189", "cases"),
    ("A-216", "stiffness_sweep"), ("A-219", "effort_clamp.points"),
    ("B-215", "lanes.0.shapes"), ("B-220", "lanes"),
    ("B-218", "pairs"), ("C-221", "lanes"), ("C-229", "revolute"),
    ("D1", "points"), ("D2", "points"), ("D1-viz", "frames"),
    ("#209", "parts"), ("#94", "bodies"),
])
def test_missing_prescribed_case_fails(item, path):
    record = result(item)
    data = record["measurements"]
    original = laws.grade(item, record["params"], data, "gazebo")
    assert all(check["pass"] is not False for check in original)
    rows = data
    for key in path.split("."):
        rows = rows[int(key)] if isinstance(rows, list) else rows[key]
    rows.pop()
    assert any(row["id"] == "incomplete_evidence" and row["pass"] is False
               for row in laws.grade(item, record["params"], data, "gazebo"))


@pytest.mark.parametrize(("item", "path", "field"), [
    ("B-220", ("lanes", 0), "plate_lock_error_m"),
    ("D1", ("points", 0, "cube"), "contact_backoff_mm"),
    ("D2", ("points", 0, "payload"), "final_z_m"),
])
def test_missing_measurement_fails(item, path, field):
    record = result(item)
    data = record["measurements"]
    row = data
    for key in path:
        row = row[key]
    row.pop(field, None)
    assert any(check["pass"] is False for check in laws.grade(item, record["params"], data, "gazebo"))


def test_p0_uses_full_travel():
    record = result("P0")
    data = record["measurements"]
    point = next(p for p in data["pairs"] if p["recipe"] == "teleport")
    point["payload_travel_m"] = 0.06 * point["plate_travel_m"]
    assert any(row["id"].startswith("teleport_") and row["pass"] is False
               for row in laws.grade("P0", record["params"], data, "gazebo"))


def test_explicit_carry_marks_large_finite_excursions_unstable():
    record = json.loads(Path("test/results/isaac-matched/explicit-pd/D2.json").read_text())
    assert all(point["solver_health"] == "unstable" for point in record["measurements"]["points"])


def test_a212_writer_keeps_each_trace_on_one_line(tmp_path):
    record = result("isaac-matched/native-spring/A-212")
    path = tmp_path / "A-212.json"
    write(path, record)
    encoded = path.read_text()
    measurements = record["measurements"]
    rows = measurements["points"] + measurements["damping_control"]["points"]
    traces = [line.strip().removesuffix(",") for line in encoded.splitlines()
              if line.lstrip().startswith('"trace": [')]
    assert traces == ['"trace": ' + json.dumps(row["trace"], separators=(",", ":"))
                      for row in rows]
    assert json.loads(encoded) == record


@pytest.mark.parametrize("drive", ["native-spring", "explicit-pd"])
def test_isaac_matched_sag_result_has_every_step(drive):
    record = result(f"isaac-matched/{drive}/A-212")
    reference = json.loads(Path("test/isaac_ref/A-212-sag.json").read_text())
    dt = reference["physics_dt"]
    steps = reference["settle_steps"]
    assert record["params"]["matched_drive"] == drive
    assert record["params"]["dt_s"] == dt
    measurements = record["measurements"]
    points = measurements["points"]
    controls = measurements["damping_control"]["points"]
    assert [row["stiffness_N_per_m"] for row in points] == [5000, 10000, 100000, 500000, 1000000]
    assert [row["damping_factor"] for row in controls] == [0.25, 0.5, 1, 2]
    for row in points + controls:
        trace = row["trace"]
        assert all(sample.keys() == {"time_s", "position_m"} for sample in trace)
        assert [sample["time_s"] for sample in trace] == [step * dt for step in range(1, steps + 1)]
        assert row["droop_mm"] == pytest.approx(
            1000 * (record["params"]["target_m"] - trace[-1]["position_m"]))
    assert points[-1]["trace"] == controls[2]["trace"]


@pytest.mark.parametrize("item", ["C-229", "#209"])
def test_isaac_adapter_supplies_original_geometry_and_si_gains(item):
    from tools.isaac_adapter import adapt

    assert adapt(item)["pass"]


def test_visual_grade_uses_segment_edges_and_derives_steady_window():
    record = result("D1-viz")
    data = record["measurements"]
    frame = next(row for row in data["frames"] if row["k"] == 1e4 and 0.5 < row["t_s"] < 1.9)
    frame.update(steady=False, plate_edge_px=frame["marker_edge_px"])
    checks = laws.grade("D1-viz", record["params"], data, "gazebo")
    assert any(check["id"].startswith("gap_") and check["pass"] is False for check in checks)
