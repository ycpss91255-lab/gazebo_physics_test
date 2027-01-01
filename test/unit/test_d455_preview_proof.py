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


def test_rebuild_workstation_report(tmp_path):
    from d455_report import main

    sweep, video = tmp_path / "sweep", tmp_path / "video"
    for directory, load in ((sweep, "2.5"), (video, "4.5")):
        directory.mkdir()
        (directory / "before").write_text(load)
        (directory / "after").write_text("1.5")
    archive = tmp_path / "archive.json"
    archive.write_text(json.dumps({"run_env": {"nuc_archive": {}}, "preview": {}, "cases": ["historic"]}))
    env = dict(gazebo_sim="8", gz_physics="7", gl_renderer="D3D12 (GPU)", image_digest="image")
    run = dict(ros_domain_id=101, gz_partition="sweep", image_digest="image", host_load_average={}, rtf=0.5)
    data = dict(environment=env, renderer="EGL", warmup_steps=120, measurement_steps=600, runs=[run], cases=[])
    (sweep / "local.json").write_text(json.dumps(data))
    run.update(ros_domain_id=180, gz_partition="video", rtf=1.002)
    data["target_sim_capture_hz"] = 30
    (video / "video.json").write_text(json.dumps(data))
    manifest = video / "artifacts/d455-proof/workstation-frames.jsonl"
    manifest.parent.mkdir(parents=True)
    with manifest.open("w") as output:
        for i in range(360):
            panels = {topic: dict(sim_ns=i // 2, sha256="c" * 64) for topic in ("/d455/depth_0", "/d455/rgb_0")}
            print(json.dumps(dict(frame=i, display_ns=i * 10**9 // 60, rgb24_sha256=f"{i:064x}", **panels)), file=output)
    (video / "d455.mp4").write_bytes(b"clip")
    (video / "probe.json").write_text(json.dumps({"streams": [
        dict(avg_frame_rate="60/1", r_frame_rate="60/1", nb_read_frames="360")]}))
    (video / "decimate.log").write_text("frame= 360")
    proof = preview_proof(video / "d455.mp4", video / "video.json", video / "probe.json",
                          video / "decimate.log", manifest, None, video)
    (video / "proof.json").write_text(json.dumps(proof))
    result = tmp_path / "result.json"
    args = ["--archive", str(archive), "--sweep", str(sweep), "--video", str(video),
            "--host-gpu", "GPU", "--out", str(result)]
    main(args)
    report = json.loads(result.read_text())
    assert report["cases"] == ["historic"]
    assert report["run_env"]["workstation_replay"]["load_avg_1m_before"] == 2.5
    assert report["run_env"]["workstation_video"]["load_avg_1m_before"] == 4.5
    clip = report["workstation_video"]
    assert clip["launch_rtf"] == 1.002
    assert clip["displayed"]["/d455/depth_0"] == dict(distinct_captures=180, distinct_payloads=1)
    assert (tmp_path / clip["manifest"]).read_bytes() == manifest.read_bytes()
    proof["ros_domain_id"] = 101
    (video / "proof.json").write_text(json.dumps(proof))
    with pytest.raises(ValueError, match="proof"):
        main(args)


def stepped_rows():
    return [dict(frame=i, sim_ns=i * 16666667, clock_arrival_ns=i * 21000000 - 400000000,
                 display_ns=i * 20000000, rgb24_sha256=f"{i:064x}",
                 **{topic: dict(sim_ns=(i // 2) * 33333334, sha256=f"{i // 2:064x}")
                    for topic in ("/d455/depth_0", "/d455/rgb_0")}) for i in range(360)]


def test_simulation_grabs_measure_window_instead_of_playback(tmp_path):
    from d455_preview_proof import stepped_sources

    manifest = tmp_path / "frames.jsonl"
    rows = stepped_rows()
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    hashes, counts, timing = stepped_sources(manifest)
    assert len(hashes) == 360
    assert len(counts["/d455/depth_0"]) == 180
    assert timing["window_rtf"] == pytest.approx(5 / 6)
    assert timing["wall_grab_hz"] == pytest.approx(50)
    assert timing["distinct_screen_frames_per_wall_second"] == [50] * 7 + [10]
    assert timing["clock_rtf"] == pytest.approx(16666667 / 21000000)
    rows[3]["sim_ns"] += 16666667
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    with pytest.raises(ValueError, match="consecutive"):
        stepped_sources(manifest)


@pytest.mark.parametrize("field", ["missing_pair", "future_clock", "changed_payload"])
def test_stepped_proof_rejects_inconsistent_frames(tmp_path, field):
    from d455_preview_proof import stepped_sources

    manifest = tmp_path / "frames.jsonl"
    rows = stepped_rows()
    if field == "missing_pair":
        rows[2]["/d455/rgb_0"] = rows[1]["/d455/rgb_0"]
    if field == "future_clock":
        rows[2]["clock_arrival_ns"] = rows[2]["display_ns"] + 1
    if field == "changed_payload":
        rows[3]["/d455/rgb_0"]["sha256"] = "f" * 64
    manifest.write_text("".join(json.dumps(row) + "\n" for row in rows))
    with pytest.raises(ValueError):
        stepped_sources(manifest)
