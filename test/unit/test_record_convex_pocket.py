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


def test_manifest_identifies_camera_and_annotated_frames(tmp_path, monkeypatch):
    from hashlib import sha256

    from PIL import Image
    import record_convex_pocket as recorder

    monkeypatch.setattr(recorder, "STEPS", 2)
    probes = [(0, 0, 1.1)] * 3
    rows = [(step, 0, probes) for step in (1, 2)]
    raw = Image.new("RGB", recorder.SIZE, "orange")
    image = tmp_path / "33333332.ppm"
    raw.save(image)
    monkeypatch.setattr(recorder, "capture", lambda _: (rows, [image]))
    monkeypatch.setattr(recorder, "annotate", lambda frame, *args: frame.putpixel((0, 0), (0, 0, 0)))
    monkeypatch.setattr("PIL.ImageFont.truetype", lambda *args: None)
    result = tmp_path / "result.json"
    result.write_text(json.dumps({"measurements": {"lanes": [{"trace_z_m": [1.1, 1.1]}] * 3}}))
    recorder.record(result, tmp_path)
    manifest = json.loads((tmp_path / "convex-pocket-source-frame-hashes.json").read_text())
    with Image.open(tmp_path / "frames/0000.png") as annotated:
        assert manifest == [dict(frame=0, step=2, stamp_ns=33333332,
                                 sha256=sha256(raw.tobytes()).hexdigest(),
                                 annotated_sha256=sha256(annotated.tobytes()).hexdigest())]
