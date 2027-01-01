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
