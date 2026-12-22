import json

import pytest

from d455_preview_proof import preview_proof


def test_preview_proof_checks_cadence_and_counts_desktop_hashes(tmp_path):
    recording, run, probe, decimate, hashes, trace = (
        tmp_path / name for name in ("clip.mp4", "run.json", "probe.json", "decimate.log", "frames.txt", "trace.jsonl")
    )
    recording.write_bytes(b"a recording")
    run.write_text(json.dumps({"runs": [{"ros_domain_id": 190, "gz_partition": "d455-preview"}]}))
    probe.write_text(json.dumps({
        "streams": [{"avg_frame_rate": "60/1", "r_frame_rate": "60/1", "nb_read_frames": "2"}],
    }))
    decimate.write_text("frame= 1\nframe= 2\n")
    hashes.write_text(f"#hash: SHA256\n0, {'a' * 64}\n1, {'b' * 64}\n")
    trace.write_text("".join(
        json.dumps({"topic": topic, "sim_ns": 1, "sha256": "c" * 64}) + "\n"
        for topic in ("/d455/depth_0", "/d455/rgb_0")
    ))
    args = (recording, run, probe, decimate, hashes, trace, tmp_path)
    proof = preview_proof(*args)
    assert proof["mpdecimate_retained_frames"] == proof["unique_desktop_source_sha256"] == 2
    assert proof["desktop_source_hashes"] == "frames.txt"
    assert proof["displayed_sensor_captures"] == {"/d455/depth_0": 1, "/d455/rgb_0": 1}
    hashes.write_text(f"0, {'a' * 64}\n1, {'a' * 64}\n")
    with pytest.raises(ValueError, match="unique desktop hashes"):
        preview_proof(*args)


def test_record_desktop_grabs_each_tick_even_with_unchanged_panels(tmp_path, monkeypatch):
    import hashlib
    import time
    from exp_d455_camera_cost import record_desktop

    now = [1000]
    monkeypatch.setattr(time, "monotonic_ns", lambda: now[0])
    monkeypatch.setattr(time, "sleep", lambda seconds: now.__setitem__(0, now[0] + round(seconds * 1e9)))
    panels = {topic: (123, "c" * 64) for topic in ("/d455/depth_0", "/d455/rgb_0")}
    times = []

    def refresh(elapsed):
        times.append(elapsed)
        return panels

    record_desktop(tmp_path, refresh, lambda: memoryview(bytes([len(times)])), count=3)
    rows = [json.loads(line) for line in (tmp_path / "workstation-frames.jsonl").read_text().splitlines()]
    assert [row["display_ns"] for row in rows] == [0, 16666666, 33333333]
    assert (tmp_path / "desktop.rgb").read_bytes() == bytes([1, 2, 3])
    for i, row in enumerate(rows):
        assert row["frame"] == i
        assert row["rgb24_sha256"] == hashlib.sha256(bytes([i + 1])).hexdigest()
        for topic in panels:
            assert row[topic] == {"sim_ns": 123, "sha256": "c" * 64}


def test_workstation_proof_rejects_held_grabs(tmp_path):
    from d455_preview_proof import workstation_sources

    manifest = tmp_path / "frames.jsonl"
    panels = {topic: {"sim_ns": 1, "sha256": "c" * 64} for topic in ("/d455/depth_0", "/d455/rgb_0")}
    rows = [dict(frame=i, display_ns=i * 10**9 // 60, rgb24_sha256=f"{i:064x}", **panels)
            for i in range(360)]
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    hashes, counts, _ = workstation_sources(manifest)
    assert len(hashes) == 360
    assert len(counts["/d455/rgb_0"]) == 1
    rows[1]["display_ns"] = 0
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    with pytest.raises(ValueError, match="60 Hz"):
        workstation_sources(manifest)


def test_workstation_proof_reports_grab_jitter_and_rejects_duplicate_pixels(tmp_path):
    recording, run, probe, decimate, manifest = (
        tmp_path / name for name in ("clip.mp4", "run.json", "probe.json", "decimate.log", "frames.jsonl")
    )
    recording.write_bytes(b"a recording")
    run.write_text(json.dumps({"runs": [{"ros_domain_id": 177, "gz_partition": "preview"}]}))
    probe.write_text(json.dumps({
        "streams": [{"avg_frame_rate": "60/1", "r_frame_rate": "60/1", "nb_read_frames": "360"}],
    }))
    decimate.write_text("frame= 360\n")
    panels = {topic: {"sim_ns": 1, "sha256": "c" * 64} for topic in ("/d455/depth_0", "/d455/rgb_0")}
    rows = [dict(frame=i, display_ns=i * 10**9 // 60, rgb24_sha256=f"{i:064x}", **panels)
            for i in range(360)]
    rows[3]["display_ns"] += 2_000_000
    args = (recording, run, probe, decimate, manifest, None, tmp_path)
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    proof = preview_proof(*args)
    assert proof["maximum_absolute_schedule_error_ms"] == 2
    assert proof["desktop_grab_interval_ms"]["median"] == pytest.approx(1000 / 60)
    rows[1]["rgb24_sha256"] = rows[0]["rgb24_sha256"]
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    with pytest.raises(ValueError, match="unique desktop hashes"):
        preview_proof(*args)
