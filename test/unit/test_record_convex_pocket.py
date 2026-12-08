import json

import pytest


def test_record_rejects_missing_final_camera_frame(tmp_path, monkeypatch):
    import record_convex_pocket as recorder

    probes = [(0, 0, 1.1)] * 3
    rows = [(step, 0, probes) for step in range(1, recorder.STEPS + 1)]
    images = [tmp_path / f"{round(step * recorder.DT * 1e9)}.ppm" for step in range(2, recorder.STEPS)]
    monkeypatch.setattr(recorder, "capture", lambda _: (rows, images))
    result = tmp_path / "result.json"
    result.write_text(json.dumps({"measurements": {"lanes": [{"trace_z_m": [1.1] * recorder.STEPS}] * 3}}))
    output = tmp_path / "recording"

    with pytest.raises(ValueError, match="Expected consecutive 60 Hz camera frames"):
        recorder.record(result, output)

    assert not output.exists()
