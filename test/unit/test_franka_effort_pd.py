import json
import math

import pytest

import exp_franka_effort_pd as franka
from common.probe import ROOT


def test_franka_sweep():
    path = ROOT / "test/results/180-franka-effort-pd.json"
    assert path.is_file(), "missing Franka effort PD sweep"
    result = json.loads(path.read_text())
    params = result["params"]
    assert params["kp"] == [20, 20, 20, 20, 2, 2, 0.5]
    assert params["kd"] == [2, 2, 2, 2, 0.1, 0.1, 0.02]
    assert params["target_rad"] == [0.5, -0.57, 0, -2, 0, 3.037, 0.741]
    assert params["unavailable"]["armature_kg_m2"] == 0.1
    assert params["bullet_speed_cap_rad_s"] == 100
    runs = result["measurements"]["runs"]
    expected = {(engine, hz, substeps, attempt)
                for engine in ("dartsim", "bullet-featherstone")
                for hz, substeps in ((60, 10), (60, 1), (60, 40), (240, 10))
                for attempt in (1, 2, 3)}
    environments = result["run_env"]["runs"]
    domains = {env["ros_domain_id"] for env in environments}
    assert len(domains) == len(runs) == len({env["gz_partition"] for env in environments})
    assert not domains.intersection({0, 73})
    frames = result["measurements"]["recording"]["frames"]
    assert len(frames) == len({frame["sha256"] for frame in frames}) == 600
    for i, frame in enumerate(frames):
        assert frame["stamp_ns"] / 1e9 == pytest.approx(i / 60, abs=0.005)
    controls = expected.copy()
    for run in runs:
        hz, substeps = run["control_hz"], run["substeps"]
        key = run["engine"], hz, substeps, run["attempt"]
        if run["passive_damping"] == 0:
            expected.remove(key)
        else:
            assert run["passive_damping"] == 1
            controls.remove(key)
        planned = 10 * hz * substeps
        assert run["planned_steps"] == planned
        assert run["finite"] is (run["finite_steps"] == planned and run["first_failure"] is None)
        bullet = run["engine"] == "bullet-featherstone"
        hits = sum(row[8] >= 99.999 for row in run["trace"]) if bullet else 0
        if not bullet and run["passive_damping"]:
            assert run["verdict"] == "finite"
            assert run["peak_speed_rad_s"] < 40
            assert run["limit_excess_rad"] < 1e-4
        if bullet and not run["passive_damping"]:
            assert hits > 0
            assert run["peak_speed_rad_s"] == 100
            assert run["verdict"] == "saturated"
        assert run["near_cap_samples"] == hits
        expected_grade = "finite" if run["finite"] else "failed"
        if bullet and run["finite"] and run["peak_speed_rad_s"] == 100:
            expected_grade = "saturated"
        if not bullet and run["finite"] and run["peak_speed_rad_s"] >= 100:
            fast = [row[8] >= 100 for row in run["trace"]]
            expected_grade = "sustained_runaway" if sum(fast[-60:]) >= 30 else "speed_spike"
            if hz == 60:
                assert sum(fast) == {10: 299, 40: 298}[substeps]
                tail = [row[7] for row in run["trace"][-60:]]
                assert all(abs(a - b) > 3 for a, b in zip(tail, tail[1:]))
            else:
                assert sum(fast) == 2 and not any(fast[-60:])
        assert run["verdict"] == expected_grade
        assert franka.grade(run["engine"], run["finite"], run["peak_speed_rad_s"], run["trace"]) == expected_grade
        assert run["armature_kg_m2"] == 0
        assert len(run["trace"]) == run["finite_steps"] * 60 // (hz * substeps)
        if run["first_failure"]:
            assert run["first_failure"]["step"] == run["finite_steps"] + 1 <= planned
        trace = run["trace"]
        if bullet:
            first = next(i for i, row in enumerate(trace, 1) if row[8] >= 99.999)
            if run["passive_damping"]:
                assert first == (2 if substeps == 1 else 1)
            else:
                assert first == (29 if hz == 240 else 4)
            if hz == 240:
                assert hits == (38 if run["passive_damping"] else 1)
        if (hz, substeps, run["passive_damping"]) == (60, 10, 0):
            speeds = [row[8] for row in trace[:3]]
            assert speeds == pytest.approx([1.126, 6.282, 48.938], abs=0.0005)
            growth = [b / a for a, b in zip(speeds, speeds[1:])]
            assert growth == pytest.approx([5.58, 7.79], abs=0.005)
            assert growth[0] < abs(1 - params["kd"][-1] / (hz * 4.53e-5)) < growth[1]
        assert run["final_error_rad"] == pytest.approx(
            [goal - q for goal, q in zip(params["target_rad"], trace[-1][1:8])], abs=1e-8)
        if hz == 60:
            assert trace[0][9:] == pytest.approx([9.76, 0, 0, 16.2, 0, 0, 0], abs=2e-6)
        if substeps == 1:
            rms = [math.hypot(*(row[i] - goal for row in trace)) / math.sqrt(len(trace))
                   for i, goal in enumerate(params["target_rad"], 1)]
            assert run["rms_error_rad"] == pytest.approx(rms, abs=1e-8, rel=1e-12)
            assert run["peak_speed_rad_s"] == pytest.approx(max(row[8] for row in trace))
        for index, row in enumerate(run["trace"], 1):
            assert row[0] == pytest.approx(index / 60)
            assert all(map(math.isfinite, row))
            assert row[8] <= run["peak_speed_rad_s"] + 1e-8
    assert not expected
    assert not controls


@pytest.mark.parametrize("verdict", ["finite", "sustained_runaway", "speed_spike"])
def test_dart_control_trigger(monkeypatch, verdict):
    monkeypatch.setattr(franka, "TIMINGS", [(60, 10)])
    grades = iter(["finite", verdict, "finite"])

    def simulate(world, domain):
        return next(grades, "finite"), False

    def summarize(grade, *args):
        return dict(verdict=grade, finite_steps=6000, peak_speed_rad_s=1, first_failure=None)

    monkeypatch.setattr(franka, "simulate", simulate)
    monkeypatch.setattr(franka, "summarize", summarize)
    runs = franka.sweep("<model/>", [], None, {})
    controls = [(run["engine"], run["attempt"]) for run in runs if run["passive_damping"]]
    assert controls == ([] if verdict == "finite" else [("dartsim", i) for i in (1, 2, 3)])


def test_cap_between_trace_samples():
    effort = [k * (goal - q) for k, goal, q in zip(franka.KP, franka.TARGET, franka.INITIAL)]
    rows = [(i, [[0, 100 if i == 1 else 0, u] for u in effort], []) for i in range(1, 1201)]
    for engine, verdict in (("bullet-featherstone", "saturated"), ("dartsim", "speed_spike")):
        run = franka.summarize(rows, 60, 2, [(-3, 3)] * 7, False, engine)
        assert run["verdict"] == verdict
        assert run["finite"]
        assert run["near_cap_samples"] == 0


@pytest.mark.parametrize("flag", ["NaN", "Inf"])
def test_nonfinite_inside_hold(flag):
    initial = [[0, 1, k * (goal - q)] for k, goal, q in zip(franka.KP, franka.TARGET, franka.INITIAL)]
    bad = [row.copy() for row in initial]
    bad[-1][1] = flag
    rows = [[1, initial, []], [2, initial, []], [3, bad, []]]
    run = franka.summarize(rows, 60, 10, [(-3, 3)] * 7, False, "dartsim")
    assert not run["finite"]
    assert run["first_failure"] == {"step": 3, "reason": flag}
    assert run["finite_steps"] == 2
    assert not run["trace"]
    bad[-1][1] = 1
    bad[-1][2] -= franka.KD[-1]
    with pytest.raises(ValueError, match="PD effort mismatch at step 3"):
        franka.summarize(rows, 60, 10, [(-3, 3)] * 7, False, "dartsim")


def test_missing_model(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    out = tmp_path / "result.json"
    monkeypatch.setattr("sys.argv", ["franka", "--out", str(out)])
    assert franka.main() == 0
    assert "needs local models" in capsys.readouterr().out
    assert not out.exists()
