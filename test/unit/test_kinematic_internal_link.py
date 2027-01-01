from itertools import product
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

import pytest

from common.schema import validate
from exp_kinematic_internal_link import evaluate, scene, verdicts


def test_internal_link_verdicts():
    path = Path("test/results/kinematic-internal-link.json")
    assert path.is_file(), "missing dynamic-root and re-rooted measurements"
    data = json.loads(path.read_text())
    validate(data)
    lanes = data["measurements"]["lanes"]
    assert [(l["accel_m_s2"], l["engine"], l["topology"]) for l in lanes] == list(product(
        (2, 5), ("dartsim", "bullet-featherstone"), ("internal", "rerooted")))
    runs = data["run_env"]["runs"]
    assert len(runs) == len({run["gz_partition"] for run in runs}) == len(lanes)
    domains = {run["ros_domain_id"] for run in runs}
    assert len(domains) == len(lanes) and not domains.intersection({0, 73})
    for lane in lanes:
        assert len(set(lane["ppm_sha256"])) == 150
        m = evaluate(lane["trace"], lane["accel_m_s2"])
        assert m == lane["metrics"]
        assert m["tracks"] == (lane["topology"] == "rerooted")
        if m["tracks"]:
            for name in ("base", "child"):
                assert m[name]["peak_accel_rad"] > .1
                assert m[name]["peak_brake_rad"] < -.1
                assert m[name]["final_energy_J"] < m[name]["stop_energy_J"]
        else:
            assert m["max_error_m"] == pytest.approx(210 * 9.81 / 60**2, abs=2e-6)
    assert verdicts(lanes) == (data["laws"], data["checks"])
    assert data["pass"]


def test_topology_reverses_only_base_pin():
    for reroot in (False, True):
        model = ET.fromstring(scene("dartsim", 5, reroot).models[0])
        edges = {(j.findtext("parent"), j.findtext("child")) for j in model.findall("joint")}
        assert ("middle", "child") in edges
        if reroot:
            assert edges == {("world", "rail"), ("rail", "middle"), ("middle", "base"), ("middle", "child")}
        else:
            assert model.findtext("link[@name='middle']/kinematic") == "true"
            assert edges == {("base", "middle"), ("middle", "child")}


def test_rejects_detachment_energy_gain_and_nonfinite_velocity():
    lane = json.loads(Path("test/results/kinematic-internal-link.json").read_text())["measurements"]["lanes"][1]
    trace = lane["trace"]
    trace[100][2][1][0] += .01
    trace[-1][1][2][1] = 10
    lane["metrics"] = evaluate(trace, 2)
    failed = [c["id"] for c in verdicts([lane])[1] if not c["pass"]]
    assert any(key.endswith("base_pin") for key in failed)
    assert any(key.endswith("child_hold_gain") for key in failed)
    trace[-1][2][0][9] = math.nan
    with pytest.raises(ValueError, match="Nonfinite"):
        evaluate(trace, 2)
