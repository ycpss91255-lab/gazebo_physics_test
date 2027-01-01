import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
RESULT = ROOT / "test/results/openbase-import.json"


def test_openbase_import_integrity():
    assert RESULT.is_file(), "missing OpenBase import measurements"
    result = json.loads(RESULT.read_text())
    from common.schema import validate
    from exp_openbase_import import checks, laws
    validate(result)
    assert result["item"] == "openbase-import"
    assert result["driver"] == "src/script/exp_openbase_import.py"
    assert len(result["git_sha"]) == 40
    assert result["laws"] == list(laws(result["measurements"]))
    rests = [row for row in result["laws"] if row["id"].endswith(".rest")]
    assert len(rests) == 4
    for row in rests:
        engine, label, _ = row["id"].split(".")
        expected = .005 if label == "minimal" else 0
        assert abs(row["predicted_m"] - expected) < 1e-6
        assert row["matches_geometry"] == (engine == "dart")
        assert abs(row["deviation_m"] - (0 if engine == "dart" else .01)) < .0005
    assert result["checks"] == checks(result["measurements"])
    assert result["pass"] and all(row["pass"] for row in result["checks"])


def test_openbase_import_missing_store(tmp_path, monkeypatch):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    out = tmp_path / "result.json"
    run = subprocess.run([sys.executable, ROOT / "src/script/exp_openbase_import.py", "--out", out],
                         capture_output=True, text=True, check=True)
    assert "needs local models" in run.stdout
    assert not out.exists()


def test_openbase_rejects_corrupt_import_and_unsettled_motion():
    from exp_openbase_import import checks
    measured = json.loads(RESULT.read_text())["measurements"]
    case = measured["imports"]["full"]
    case["sdf"]["links"]["origin_link"]["inertia_kg_m2"][1] += 1e-10
    case["sdf"]["joints"]["left_rim_joint"]["limits"]["upper"] = "1"
    case["sdf"]["joints"]["back_rim_joint"]["axis"] = [1, 0, 0]
    case["meshes"]["model://open_base/mesh/base.stl"]["indices"] = 0
    measured["imports"]["minimal"]["sdf"]["links"]["base_link"]["collision"] = []
    measured["settle"]["dart"]["minimal"]["tail_rms_mps"] = .1
    failed = {row["id"] for row in checks(measured) if not row["pass"]}
    assert failed == {"full.inertials", "full.joints", "full.geometry", "minimal.geometry",
                      "dart.minimal.settled"}


def test_openbase_capture_matches_simulation():
    data = json.loads(RESULT.read_text())
    hashes = []
    for case in data["measurements"]["settle"].values():
        assert len(case["frames"]) == 120
        for i, stamp in enumerate(case["frames"]):
            assert abs(int(stamp) / 1e9 - i / 60) <= .004
        hashes.extend(case["frames"].values())
        for label in ("minimal", "full"):
            trace = case[label]["z_m_60hz"]
            assert len(trace) == 120
            assert trace[2] == case[label]["z_50ms_m"]
            assert trace[-1] == case[label]["final_z_m"]
    assert len(set(hashes)) == 240


def test_openbase_rejects_renamed_link():
    from exp_openbase_import import checks
    measured = json.loads(RESULT.read_text())["measurements"]
    links = measured["imports"]["full"]["sdf"]["links"]
    links["other"] = links.pop("left_rim_link")
    assert {"id": "full.hierarchy", "pass": False} in checks(measured)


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
