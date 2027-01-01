import math

import pytest


def test_driver_motion_rejects_stalled_readback():
    from exp_driver_motion import velocity_metrics

    samples = [[n / 60, n / 60, 0, 0, 0, 0] for n in range(181)]
    result = velocity_metrics(samples)
    assert not result["delivered"]
    assert result["clock_ok"]
    for n, row in enumerate(samples):
        row[2:] = [math.remainder(n / 6, math.tau), 10] * 2
    result = velocity_metrics(samples)
    assert result["delivered"]
    assert result["travel_rad"] == pytest.approx([30, 30])
    samples[90][0] = 0
    assert not velocity_metrics(samples)["clock_ok"]


def test_tracking_checks_steps_between_trace_samples():
    from exp_driver_motion import targets, tracking_metrics, verdicts

    commands = targets()
    samples = [[x, 0] for x in commands]
    samples[28002] = [4, 0]
    point = tracking_metrics(samples, commands)
    assert point["diverged"]
    assert point["settle_s"] == pytest.approx(2.8004)
    velocity = dict(finite=True, delivered=True, clock_ok=True, speed_ok=True)
    lanes = {"dart": dict(velocity=velocity, tracking=[dict(k=500, **point)])}
    laws, checks = verdicts(lanes, [31])
    assert not laws[0]["pass"]
    assert not checks[-2]["pass"]
    assert not checks[-1]["pass"]
    samples[28002] = [0, math.inf]
    assert not tracking_metrics(samples, commands)["finite"]


def test_velocity_requires_both_joints_and_wall_cap():
    from exp_driver_motion import velocity_metrics

    samples = [[n / 60, n / 70, n / 6, 10, 0, 0] for n in range(181)]
    result = velocity_metrics(samples)
    assert not result["clock_ok"]
    assert not result["delivered"]
    assert not result["speed_ok"]


def test_recorded_verdicts():
    import json
    from pathlib import Path

    from common.schema import validate
    from exp_driver_motion import targets, velocity_metrics

    data = json.loads(Path("test/results/driver-motion.json").read_text())
    baseline = json.loads(Path("test/results/A-216.json").read_text())
    validate(data)
    assert data["pass"]
    lanes = data["measurements"]["lanes"]
    assert set(lanes) == {"dart", "bullet-featherstone"}
    commands = targets()
    checks = {}
    laws = {row["id"]: row for row in data["laws"]}
    assert len(laws) == 6
    for engine, lane in lanes.items():
        velocity = lane["velocity"].copy()
        trace = velocity.pop("trace")
        assert velocity_metrics(trace) == velocity
        for key in ("delivered", "speed_ok", "finite", "clock_ok"):
            checks[f"{engine}_velocity_{key}"] = velocity[key]
        for point, ref in zip(lane["tracking"], baseline["measurements"]["stiffness_sweep"], strict=True):
            assert point["k"] == ref["K_Nm_per_rad"]
            label = f"{engine}_{point['k']}"
            law = laws[f"{label}_ode_rms_mrad"]
            assert law["predicted"] == pytest.approx(ref["ref"]["rms_mrad"])
            assert law["observed"] == point["sine_rms_mrad"]
            assert law["pass"] == (abs(law["observed"]/law["predicted"] - 1) <= .1)
            trace = point["trace"]
            assert [row[0] for row in trace] == [*range(1, 1001), *range(1100, 75001, 100)]
            for tick, target, speed, q, v in trace:
                assert target == pytest.approx(commands[tick-1])
                assert speed == 0
                assert math.isfinite(q) and math.isfinite(v)
            assert point["peak_rad"] >= max(abs(row[3]) for row in trace)
            assert point["peak_radps"] >= max(abs(row[4]) for row in trace)
            checks[f"{label}_bounded_finite"] = point["finite"] and point["peak_rad"] <= math.pi + .01
            assert point["diverged"] != checks[f"{label}_bounded_finite"]
            last = max(t for t, _, _, q, _ in trace if t <= 30000 and abs(q-.5) > .01)
            assert point["settle_s"] == pytest.approx((last+1)*.0001)
            reseat = next(row[3] for row in trace if row[0] == 35000)
            checks[f"{label}_settled"] = last < 25000 and abs(reseat) <= .01
    assert {row["id"]: row["pass"] for row in data["checks"]} == checks
    frames = data["artifacts"]["dart_5000_sine"]
    assert len(frames) == 240
    for i, frame in enumerate(frames):
        assert abs(frame["stamp_ns"] / 1e9 - 3.5 - i/60) <= .0001
        assert len(bytes.fromhex(frame["sha256"])) == 32
        if i:
            assert frame["sha256"] != frames[i-1]["sha256"]
