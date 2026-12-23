import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "script/ci"))


def test_rebaseline_inventory_and_zero():
    from rebaseline import compare

    old = dict(laws=[dict(id="a", observed=0, **{"pass": True})], measurements=dict(frame=2))
    new = dict(laws=[dict(id="a", observed=-1, **{"pass": False}), dict(id="b", **{"pass": True})],
               measurements=dict(frame=3))
    rows = {path: values for path, *values in compare(old, new)}
    assert rows["laws.a.observed"] == [0, -1, 1, None, "integer"]
    assert rows["measurements.frame"] == [2, 3, 1, .5, "integer"]
    assert rows["laws.a.pass"][-1] == "verdict"
    assert rows["laws.b.pass"][-1] == "added"


def test_laws_only_excludes_replays_and_na(tmp_path, monkeypatch):
    import csv
    import json
    import rebaseline

    data = dict(measurements={}, laws=[{"id": "a", "pass": True}, {"id": "b", "pass": None}],
                checks=[{"id": "c", "pass": True}], run_env=dict(gz_sim="8.16.0"),
                engine_version=dict(gz_sim="8.16.0"))
    for directory in ("old", "new"):
        for name in ("P0", "issue-122/replay"):
            path = tmp_path / directory / (name + ".json")
            path.parent.mkdir(parents=True, exist_ok=True)
            data["laws"][0]["pass"] = directory == "old"
            path.write_text(json.dumps(data))
    monkeypatch.setattr(sys, "argv", ["rebaseline", *(str(tmp_path / d) for d in ("old", "new", "out"))])
    rebaseline.main()
    with (tmp_path / "out/summary.csv").open() as table:
        total = list(csv.DictReader(table))[-1]
    assert total["verdicts"] == "4"
    assert total["flips"] == "2"
    assert total["laws_excluding_issue_122"] == "1"
    assert total["law_flips_excluding_issue_122"] == "1"
    assert total["run_all_law_rows"] == "2"
    assert total["run_all_pass_changes"] == "1"


def test_cartpole_trace_and_law():
    from rebaseline import compare

    old = dict(gazebo=[dict(cm_pass=False, trace=[[0, 1.]])])
    new = dict(gazebo=[dict(cm_pass=True, trace=[[0, 2.]])])
    rows = {path: values for path, *values in compare(old, new)}
    assert rows["gazebo[0].cm_pass"][-1] == "verdict"
    assert rows["gazebo[0].trace[0][1]"][2] == 1
