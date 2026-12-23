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


def test_x11_manifest_reads_each_panels_visible_frame(tmp_path):
    import hashlib
    from exp_d455_camera_cost import desktop_manifest

    raw = bytearray(1280 * 720 * 3)
    raw[(160 * 1280 + 25) * 3 + 2] = 1
    raw[(160 * 1280 + 655) * 3 + 2] = 2
    (tmp_path / "desktop.rgb").write_bytes(raw)
    (tmp_path / "grab.log").write_text("n: 0 pts: 0 pts_time:0 ")
    trace = [{"topic": topic, "sim_ns": i, "sha256": "c" * 64}
             for i, topic in enumerate(("/d455/depth_0", "/d455/rgb_0"), 1)]
    (tmp_path / "preview-sources.jsonl").write_text("".join(json.dumps(x) + "\n" for x in trace))
    desktop_manifest(tmp_path)
    row = json.loads((tmp_path / "workstation-frames.jsonl").read_text())
    assert row["rgb24_sha256"] == hashlib.sha256(raw).hexdigest()
    assert row["/d455/depth_0"]["sim_ns"] == 1
    assert row["/d455/rgb_0"]["sim_ns"] == 2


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
