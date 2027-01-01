import json
import math
from pathlib import Path

import pytest


def test_jetbot_sweep():
    path = Path("test/results/jetbot-240hz.json")
    assert path.is_file()
    from exp_jetbot_240hz import summarize
    data = json.loads(path.read_text())
    rows = data["measurements"]
    assert len(rows) == 8
    assert {(r["engine"], r["substeps"], r["kp"], r["ki"]) for r in rows} == {
        (engine, n, kp, ki) for engine in ("dart", "bullet-featherstone")
        for n in (1, 10) for kp, ki in ((.005, .02), (.5, 2.))}
    for row in rows:
        assert len(row["trace"]) == 19200
        assert row["physics_hz"] == 240 * row["substeps"]
        expected = summarize(row["trace"], row["ki"])
        actual = row["metrics"]
        for window, fields in expected.pop("windows").items():
            for field, values in fields.items():
                assert actual["windows"][window][field] == pytest.approx(values, abs=1e-10)
        for key, value in expected.items():
            assert actual[key] == pytest.approx(value, abs=1e-10)
        assert actual["oscillation"] is (actual["band_amplitude_rad_s"] >= .01)
        assert row["metrics"]["prediction_s"] == pytest.approx(2 * math.pi * math.sqrt(.1 / row["ki"]))


def test_model_skip(tmp_path, monkeypatch, capsys):
    from exp_jetbot_240hz import main
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    args = ["--out", str(tmp_path / "result.json")]
    assert main(args) == 0
    assert "needs local models" in capsys.readouterr().out
    assert main(args + ["--require-models"]) == 1
    assert not (tmp_path / "result.json").exists()


@pytest.mark.parametrize("amplitude,period", [(.008, None), (.012, 20), (2, 16)])
def test_hann_band(amplitude, period):
    from exp_jetbot_240hz import summarize
    trace = [[10 + amplitude * math.sin(math.tau * i / (240 * (period or 20)))] * 2
             for i in range(19200)]
    metrics = summarize(trace, .02)
    assert metrics["band_period_s"] == period
    assert metrics["oscillation"] == (period is not None)
    assert metrics["band_amplitude_rad_s"] == pytest.approx(amplitude, rel=.001)
    if amplitude == 2:
        assert metrics["spacing_s"] == period


def test_evidence_cadence_and_isolation():
    data = json.loads(Path("test/results/jetbot-240hz.json").read_text())
    cases = data["run_env"]["cases"]
    assert len({c["gz_partition"] for c in cases}) == len(cases) == 8
    assert len({c["ros_domain_id"] for c in cases} - {0, 73}) == 8
    assert data["run_env"]["ros_automatic_discovery_range"] == "LOCALHOST"
    video = data["video"]
    assert video["stride"] * video["fps"] == 240
    assert video["ffprobe"]["avg_frame_rate"] == "60/1"
    assert int(video["ffprobe"]["nb_read_frames"]) == video["mpdecimate_frames"] == 1200
    assert len(set(video["rgb_sha256"])) == len(video["rgb_sha256"]) == 1200


def test_wheel_balance():
    data = json.loads(Path("test/results/jetbot-240hz.json").read_text())
    for row in data["measurements"]:
        gaps = [abs(left - right) for left, right in row["trace"]]
        assert max(gaps) < .1
        loads = row["mean_normal_force_N_by_second"]
        assert len(loads) == 80
        assert all(left > 0 and right > 0 for left, right in loads)
        if row["engine"] == "dart":
            speed = [(left + right) / 2 for left, right in row["trace"]]
            assert max(a - b for a, b in zip(speed, speed[1:])) < .01
