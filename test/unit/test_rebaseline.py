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
