from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]


def test_openbase_import_missing_store(tmp_path, monkeypatch):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    out = tmp_path / "result.json"
    run = subprocess.run([sys.executable, ROOT / "src/script/exp_openbase_import.py", "--out", out],
                         capture_output=True, text=True, check=True)
    assert "needs local models" in run.stdout
    assert not out.exists()


def test_openbase_collision_offset():
    import exp_openbase_import as experiment
    assert hasattr(experiment, "laws"), "missing geometric rest-height law"
    bounds = {"base": [-.005, .005], "wheel": [-.01, .01]}
    measured = {"imports": {label: {"collision_z_bounds_m": bounds} for label in ("minimal", "full")},
                "settle": {engine: {label: {"z_50ms_m": .0377375, "final_z_m": .015}
                                    for label in ("minimal", "full")} for engine in experiment.ENGINES}}
    rows = {row["id"]: row for row in experiment.laws(measured)}
    assert rows["dart.full.rest"]["predicted_m"] == .01
    assert not rows["dart.full.rest"]["pass"]
    assert not rows["bullet-featherstone.full.rest"]["pass"]
