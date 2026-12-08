import json
import xml.etree.ElementTree as ET

from common.drive import fixture
from common.probe import World, profile


def test_native_spring_authors_passive_terms_and_target_only_command(tmp_path):
    world = World(1/60, 1, matched_drive="native-spring")
    fixture(world, "lift", 5000, 40, profile(.3, start=.5, step=.2), implicit_mass=10)
    sdf = ET.parse(world.write(tmp_path))
    dynamics = sdf.find(".//joint[@name='drive']/axis/dynamics")
    assert {element.tag: float(element.text) for element in dynamics} == {
        "spring_reference": .3, "spring_stiffness": 5000, "damping": 40,
    }
    drive = json.loads((tmp_path / "spec.json").read_text())["joints"][0]
    assert drive["mode"] == "spring_target"
    assert drive["spring_reference"] == .3
    assert drive["implicit_mass"] == 0
    assert world.joints[0]["mode"] == "force"


def test_explicit_control_disables_previous_backward_euler_approximation(tmp_path):
    world = World(1/60, 1, matched_drive="explicit-pd")
    fixture(world, "lift", 5000, 40, profile(.3), implicit_mass=10)
    sdf = ET.parse(world.write(tmp_path))
    assert sdf.find(".//joint[@name='drive']/axis/dynamics") is None
    drive = json.loads((tmp_path / "spec.json").read_text())["joints"][0]
    assert drive["mode"] == "force"
    assert drive["implicit_mass"] == 0


def test_native_drive_is_only_selected_for_supported_matched_items():
    from common.cli import matched_variant

    assert matched_variant("D1", True, "native-spring") == "native-spring"
    assert matched_variant("B-218", True, "native-spring") is None
    assert matched_variant("A-212", False, "native-spring") is None


def test_explicit_solver_failure_is_recorded_informationally(tmp_path, monkeypatch):
    from common import cli
    from common.probe import UnstableDrive

    def measure():
        raise UnstableDrive("Non-finite solver sample at step 17/600")

    monkeypatch.setattr(cli, "gazebo_result", lambda *args, **kwargs: {
        "params": args[2], "measurements": args[3], "error": None, "laws": args[4]})
    path = tmp_path / "results.json"
    monkeypatch.setattr(cli, "write", lambda path, result: path.write_text(json.dumps(result)))
    assert cli.execute("A-212", "driver", measure, path, matched_drive="explicit-pd")
    result = json.loads(path.read_text())
    assert result["params"]["matched_drive"] == "explicit-pd"
    assert "step 17/600" in result["measurements"]["solver_failure"]


def test_comparison_labels_both_drive_forms(tmp_path, monkeypatch):
    from tools import compare

    isaac = {"item": "A-212", "engine": "isaac", "params": {"dt_s": 1/60},
             "measurements": {"droop_mm": 2}}
    def recording(directory, item):
        value = {"native-spring": 2.1, "explicit-pd": 12}.get(directory.name)
        return {"item": item, "engine": "gazebo", "measurements": {"droop_mm": value}} if value else None

    monkeypatch.setattr(compare, "recording", recording)
    report = "\n".join(compare.matched_rows("A-212", tmp_path, None, isaac))
    assert "Gazebo native spring" in report
    assert "Gazebo explicit PD" in report
    assert "| droop_mm | 2 | 2.1 (+5.0%) | 12 (+500.0%) |" in report


def test_explicit_collision_overflow_is_recorded_as_solver_divergence(monkeypatch):
    import subprocess
    import pytest
    from common.probe import UnstableDrive

    def abort(*args, **kwargs):
        return subprocess.CompletedProcess(args, -6, stderr=(
            'ODE INTERNAL ERROR 1: assertion "aabbBound >= dMinIntExact" failed in collide()'))

    monkeypatch.setattr(subprocess, "run", abort)
    with pytest.raises(UnstableDrive, match="collision AABB"):
        World(1/60, 1, matched_drive="explicit-pd").run()


def test_divergent_sag_does_not_claim_the_largest_gain_is_stable(monkeypatch):
    from common.drive import a212

    def samples(world):
        position = 1.1 if world.joints[0]["k"] >= 100000 else .3 - 98.1 / world.joints[0]["k"]
        return [(i, [[position, 0, 0, 0] for _ in world.joints], []) for i in range(600)]

    monkeypatch.setattr(World, "run", samples)
    params, _, _, _ = a212(isaac_matched=True, matched_drive="explicit-pd")
    assert params["largest_stable_stiffness_N_per_m"] == 10000


def test_sag_pairs_align_isaac_and_gazebo_stiffness_fields():
    from tools.matched_report import _matched_measurements

    def quantities(**gain):
        return _matched_measurements({"item": "A-212", "engine": "gazebo", "measurements": {
            "points": [{"stiffness_N_per_m": 1e6, "droop_mm": .1, **gain}]
        }})

    assert quantities(stiffness=1e6) == quantities() == {"points[1e+06].droop_mm": .1}


def test_sag_records_every_probe_step_in_every_case(monkeypatch):
    from common.drive import a212

    def samples(world):
        world.steps = 3
        return [(step, [[0.1 * step + 0.01 * index] for index in range(len(world.joints))], [])
                for step in range(1, 4)]

    monkeypatch.setattr(World, "run", samples)
    _, measurements, _, _ = a212()
    points = measurements["points"]
    controls = measurements["damping_control"]["points"]
    for point in points:
        assert len(point["trace"]) == point["steps"]
        assert [sample["time_s"] for sample in point["trace"]] == [
            step * point["dt_s"] for step in range(1, 4)]
        assert point["trace"][-1]["position_m"] == point["settled_position_m"]
    for index, control in enumerate(controls):
        assert control["trace"] == [
            {"time_s": step * points[-1]["dt_s"], "position_m": 0.1 * step + 0.01 * index}
            for step in range(1, 4)]
    assert points[-1]["trace"] == controls[2]["trace"]
