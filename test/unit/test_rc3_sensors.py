import json
from pathlib import Path

import pytest

from d455_preview_proof import stepped_sources
from exp_d455_camera_cost import summarize_cases
from exp_vlp16_lidar_cost import aggregate


ROOT = Path("test/results/rc3-sensors")


def test_rc3_sensor_cost_reports():
    domains = set()
    partitions = set()
    for name, count in (("d455-camera-cost", 24), ("vlp16-lidar-cost", 28), ("d455-video", 1)):
        report = json.loads((ROOT / f"{name}.json").read_text())
        env = report["run_env"]
        assert env["host"] == "cyc-nuc-001"
        assert env["gz_sim"] == "8.16.0"
        assert env["image"].endswith("rc3@sha256:2141c97a6a50c054ae38cdd73dc0445cbd80288840f27332f0e9fa8d47899646")
        assert env["renderer"] and env["host_gpu"]
        assert min(env["load_avg_1m_before"], env["load_avg_1m_after"]) >= 0
        assert len(env["launches"]) == len(report["runs"]) == count
        for launch in env["launches"]:
            domain = launch["ros_domain_id"]
            assert domain not in domains and domain not in (0, 73)
            assert launch["gz_partition"] not in partitions
            domains.add(domain)
            partitions.add(launch["gz_partition"])
        if name == "d455-camera-cost":
            cases = [(mode, n) for mode in ("depth", "depth-rgb") for n in (0, 1, 2, 4)]
            assert report["cases"] == summarize_cases(report["runs"], cases)
            assert all(row["repetitions"] == 3 for row in report["cases"])
        elif name == "vlp16-lidar-cost":
            assert report["summary"] == aggregate(report["runs"])
            assert [(r["count"], r["launches"]) for r in report["summary"]] == [(n, 7) for n in (0, 1, 2, 4)]
            assert all(launch["exit_code"] == 0 for launch in env["launches"])
        else:
            check_stepped_video(ROOT, report["preview"])


def check_stepped_video(directory, proof):
    hashes, captures, timing = stepped_sources(directory / proof["desktop_source_hashes"])
    assert len(set(hashes)) == proof["unique_desktop_source_sha256"] == proof["mpdecimate_retained_frames"] == 360
    assert proof["ffprobe"]["avg_frame_rate"] == proof["ffprobe"]["r_frame_rate"] == "60/1"
    assert int(proof["ffprobe"]["nb_read_frames"]) == 360
    assert float(proof["ffprobe"]["duration"]) == 6
    assert {topic: len(values) for topic, values in captures.items()} == proof["displayed_sensor_captures"]
    if directory == ROOT:
        timing.pop("distinct_screen_frames_per_wall_second")
    for key, value in timing.items():
        assert proof[key] == pytest.approx(value)
    return captures


def test_rc3_lab_d455_recording():
    directory = ROOT / "cr-server-004"
    report = json.loads((directory / "d455-video.json").read_text())
    env = report["run_env"]
    assert env["host"] == directory.name
    assert env["renderer"].startswith("llvmpipe (")
    assert env["image"] == json.loads((ROOT / "d455-video.json").read_text())["run_env"]["image"]
    assert env["exclusive_perf_lock"] and env["load_avg_1m_before"] >= 0
    assert env["load_avg_1m_after"] >= 0
    assert env["nproc"] == 12
    assert env["lp_num_threads"] == 8
    assert env["load_avg_1m_max_during"] == max(sample["load"] for sample in env["load_samples_1s"])
    launch, = env["launches"]
    assert launch["ros_domain_id"] not in (0, 73) and launch["gz_partition"]
    assert env["ros_automatic_discovery_range"] == "LOCALHOST"
    proof = report["preview"]
    captures = check_stepped_video(directory, proof)
    rows = [json.loads(line) for line in (directory / proof["desktop_source_hashes"]).read_text().splitlines()]
    times = [row["display_ns"] for row in rows]
    samples = env["load_samples_1s"]
    assert samples[0]["load"] == env["load_avg_1m_before"]
    stamps = [sample["monotonic_ns"] for sample in samples]
    assert all(0.9e9 < b - a < 1.1e9 for a, b in zip(stamps, stamps[1:]))
    first_read = env["first_screen_read_monotonic_ns"]
    assert stamps[0] <= first_read < first_read + times[-1] <= stamps[-1] <= env["capture_end_monotonic_ns"]
    counts = [len({row["rgb24_sha256"] for row in rows if start <= row["display_ns"] < start + 10**9})
              for start in range(times[0], times[-1] + 1, 10**9)]
    assert proof["distinct_screen_frames_per_wall_second"] == counts
    assert proof["desktop_grab_interval_ms"]["max"] == max(b - a for a, b in zip(times, times[1:])) / 1e6
    assert proof["unique_decoded_sha256"] == 360
    for topic, frames in captures.items():
        assert len(frames) == 180
        assert len({digest for _, digest in frames}) == proof["distinct_payloads"][topic] == 180
    assert proof["predicted_wall_hz_per_stream"] == pytest.approx(30 * proof["clock_rtf"])


def test_recording_load_covers_screen_reads(tmp_path):
    import sensor_cost_report

    samples = [{"monotonic_ns": i * 10**9, "load": load}
               for i, load in enumerate([4.5, 7.25, 5.0])]
    (tmp_path / "capture.json").write_text(json.dumps({
        "load_samples_1s": samples, "nproc": 32, "lp_num_threads": 8
    }))
    (tmp_path / "frames.jsonl").write_text(
        '{"sim_ns": 42, "clock_arrival_ns": -50000000, "display_ns": 0}\n'
        '{"sim_ns": 43, "display_ns": 1500000000}\n')
    log = tmp_path / "live/run-01/depth-rgb-1-capture.log"
    log.parent.mkdir(parents=True)
    log.write_text("clock 41 300000000\nclock 42 350000000\n")
    env = sensor_cost_report.capture_environment(tmp_path)
    assert env["first_screen_read_monotonic_ns"] == 400000000
    assert env["load_avg_1m_max_during"] == 7.25
    assert env["load_samples_1s"] == samples
    log.write_text("clock 42 550000000\n")
    with pytest.raises(ValueError, match="coverage"):
        sensor_cost_report.capture_environment(tmp_path)


def test_lab_sampler_separates_post_capture_load(tmp_path, monkeypatch):
    import subprocess
    from unittest.mock import MagicMock

    import d455_lab_capture

    directory = tmp_path / "video"
    monkeypatch.setattr("sys.argv", ["capture", "--host", "lab", "--collector", "probe", "--out", str(directory)])
    for key, value in {"IMAGE_DIGEST": "digest", "BASE_IMAGE": "image", "ROS_DOMAIN_ID": "215",
                       "ROS_AUTOMATIC_DISCOVERY_RANGE": "LOCALHOST", "LP_NUM_THREADS": "8"}.items():
        monkeypatch.setenv(key, value)
    process = MagicMock()
    process.__enter__.return_value.wait.side_effect = [subprocess.TimeoutExpired("probe", 1), 0]
    monkeypatch.setattr(subprocess, "Popen", lambda command: process)
    monkeypatch.setattr(subprocess, "check_output", lambda command: b"12")
    samples = [{"monotonic_ns": i * 10**9, "load": load} for i, load in enumerate([3, 4, 8])]
    monkeypatch.setattr(d455_lab_capture, "sample", iter(samples).__next__)
    d455_lab_capture.main()
    env = json.loads((directory / "capture.json").read_text())
    assert env["load_samples_1s"] == samples[:2]
    assert env["capture_end_monotonic_ns"] == samples[-1]["monotonic_ns"]
    assert env["nproc"] == 12 and env["lp_num_threads"] == 8
    assert (directory / "before").read_text() == "3"
    assert (directory / "after").read_text() == "8"
