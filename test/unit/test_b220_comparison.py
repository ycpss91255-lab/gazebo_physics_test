import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import pytest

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
            {"configuration": "dart-1ms", "dt_s": .001, "lanes": [
                {"carrier": "static", "cube_displacement_m": 2.97e-6, "within_5_percent": False},
                {"carrier": "dynamic", "cube_displacement_m": 2.59e-6, "within_5_percent": False},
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
    assert agreement == ("Gazebo Bullet Featherstone static pose-only teleport matches Isaac displacement "
                         "within 5% at 1 ms. The default DART pose-only lane moves the cube ~3 µm (engine/solver dependent). The 60 Hz trials do not agree.")


def test_b220_comparison_preserves_existing_agreement_without_a_match():
    assert push_teleport_report(None) == ([], None)
    evidence = {"isaac_displacement_m": 1.193331, "trials": []}
    assert push_teleport_report(evidence)[1] is None


def test_render_rejects_missing_b220_teleport(tmp_path, monkeypatch):
    import compare
    import shutil

    directory = tmp_path / "test/results"
    directory.mkdir(parents=True)
    (directory.parent / "isaac_ref").symlink_to(compare.ROOT / "test/isaac_ref")
    shutil.copy(compare.ROOT / "test/results/B-220.json", directory)
    monkeypatch.setattr(compare, "matched_rows", lambda *args: [])
    monkeypatch.setattr(compare, "ROOT", tmp_path)
    with pytest.raises(FileNotFoundError, match="B-220-teleport.json"):
        compare.render()


@pytest.mark.parametrize("options,expected", [
    ([], True), (["--item", "B-220"], True),
    (["--item", "B-220", "--isaac-matched"], False), (["--item", "P0"], False),
])
def test_run_all_writes_b220_teleport_evidence(tmp_path, monkeypatch, options, expected):
    import json

    import run_all
    from common.b220_teleport import TeleportWorld, CONFIGURATIONS

    monkeypatch.setattr(sys, "argv", ["run_all.py", "--out-dir", str(tmp_path), *options])
    monkeypatch.setattr(run_all, "execute", lambda *args, **kwargs: True)
    monkeypatch.setattr(TeleportWorld, "run", lambda world: [])
    monkeypatch.setattr("common.b220_teleport.gazebo_version", lambda: {"gz_sim": "8.11.0", "gz_physics": "7.6.0", "physics_plugin": "dartsim"})
    monkeypatch.setattr("common.b220_teleport.summarize", lambda *args, **kwargs: [])
    assert run_all.main() == 0
    artifact = tmp_path / "B-220-teleport.json"
    assert artifact.is_file() == expected
    if expected:
        assert {trial["configuration"] for trial in json.loads(artifact.read_text())["trials"]} == set(CONFIGURATIONS)
