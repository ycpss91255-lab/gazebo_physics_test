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
            proof = report["preview"]
            hashes, captures, timing = stepped_sources(ROOT / proof["desktop_source_hashes"])
            assert len(set(hashes)) == proof["mpdecimate_retained_frames"] == 360
            assert proof["ffprobe"]["avg_frame_rate"] == proof["ffprobe"]["r_frame_rate"] == "60/1"
            assert int(proof["ffprobe"]["nb_read_frames"]) == 360
            assert float(proof["ffprobe"]["duration"]) == 6
            assert {topic: len(values) for topic, values in captures.items()} == proof["displayed_sensor_captures"]
            for key, value in timing.items():
                assert proof[key] == pytest.approx(value)
