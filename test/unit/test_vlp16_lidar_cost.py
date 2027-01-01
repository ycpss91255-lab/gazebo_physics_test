import math
from xml.etree import ElementTree

import pytest

from exp_vlp16_lidar_cost import ScanWindow, summarize_run, world_sdf


def test_cadence_counts_hit_bearing_sweeps_and_retains_equal_geometry():
    scans = ScanWindow()
    scans.add(0, 100_000_000, "abc")
    scans.add(0, 100_000_000, "abc")
    scans.add(0, 200_000_000, "abc")
    scans.add(0, 300_000_000, "-")
    scans.add(1, 200_000_000, "def")
    result = summarize_run(scans, 2, 0, 400_000_000, 0.8, 1.2, 10)
    assert result["rtf"] == pytest.approx(0.5)
    assert result["cpu_cores"] == pytest.approx(1.5)
    assert result["wall_target_scans_hz"] == pytest.approx(5)
    assert result["sensors"][0]["distinct_wall_scans_hz"] == pytest.approx(2.5)
    assert result["sensors"][0]["distinct_range_hashes"] == 1
    assert result["sensors"][0]["distinct_sim_scans_hz"] == pytest.approx(5)
    assert result["sensors"][1]["distinct_sweeps"] == 1


def test_window_excludes_start_and_includes_end():
    scans = ScanWindow()
    for stamp in (9, 10, 11, 20, 21):
        scans.add(0, stamp, "abc")
    result = summarize_run(scans, 1, 10, 20, 1, 0, 10)
    assert result["sensors"][0]["distinct_sweeps"] == 2
    assert math.isclose(result["rtf"], 1e-8)


def test_world_uses_single_return_snapshot_profile():
    profile = {"azimuth_deg": [0, 360], "columns": 1810, "elevations_deg": list(range(-15, 16, 2)),
               "range_m": [1, 100], "range_resolution_m": 0.002, "scan_hz": 10}
    world = ElementTree.fromstring(world_sdf(profile, 4))
    sensors = world.findall(".//sensor")
    assert [sensor.findtext("topic") for sensor in sensors] == [f"/vlp16/{i}" for i in range(4)]
    for sensor in sensors:
        assert sensor.attrib["type"] == "gpu_lidar"
        assert sensor.findtext("update_rate") == "10"
        assert sensor.findtext("lidar/scan/vertical/samples") == "16"
        horizontal = sensor.find("lidar/scan/horizontal")
        span = float(horizontal.findtext("max_angle")) - float(horizontal.findtext("min_angle"))
        assert span / 1809 == pytest.approx(2 * math.pi / 1810)


@pytest.mark.parametrize("host", ["cyc-nuc-001", "core.cyc-nuc-003", "local-workstation", "invalid-host", None])
def test_benchmark_records_validated_host(tmp_path, monkeypatch, host):
    import json
    import sys

    import exp_vlp16_lidar_cost as benchmark

    profile = tmp_path / benchmark.PROFILE
    profile.parent.mkdir(parents=True)
    profile.touch()
    output = tmp_path / "result.json"
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    command = ["benchmark", "--observer", str(profile), "--out", str(output),
               "--counts", "0", "--repeats", "1"]
    if host == "local-workstation":
        command.extend(("--host-gpu", "Example GPU"))
    if host is not None:
        command.extend(("--host", host))
    monkeypatch.setattr(sys, "argv", command)
    monkeypatch.setattr(benchmark, "read_profile", lambda path: {})
    monkeypatch.setattr(benchmark.subprocess, "check_output", lambda *args, **kwargs: "8.11.0")
    monkeypatch.setattr(benchmark, "gazebo_version", lambda: {"gz_sim": "8.11.0", "gz_physics": "7.6.0"})
    loads = iter([(4., 5., 6.), (3., 4., 5.)])
    monkeypatch.setattr(benchmark, "host_loadavg", lambda: next(loads))
    monkeypatch.setattr(benchmark, "run_arm", lambda *args: {"launch": {"exit_code": 0}})
    monkeypatch.setattr(benchmark, "aggregate", lambda runs: [{"count": 0}])

    if host in ("cyc-nuc-001", "core.cyc-nuc-003", "local-workstation"):
        benchmark.main()
        result = json.loads(output.read_text())
        env = result["run_env"]
        assert env["host"] == host
        assert env["gz_sim"] == "8.11.0"
        assert env["gz_physics"] == "7.6.0"
        assert env["load_avg_1m_before"] == 4
        assert env["load_avg_1m_after"] == 3
        assert env["launches"] == [{
            "count": 0, "trial": 1, "exit_code": 0,
            "load_avg_1m_before": 4, "load_avg_1m_after": 3,
            "host_loadavg_before": [4, 5, 6], "host_loadavg_after": [3, 4, 5],
        }]
        assert result["runs"] == [{"trial": 1}]
        if host == "local-workstation":
            assert env["host_gpu"] == "Example GPU"
    else:
        with pytest.raises(SystemExit) as error:
            benchmark.main()
        assert error.value.code == 2
        assert not output.exists()


def test_world_matches_isaac_s4_room():
    profile = {"azimuth_deg": [0, 360], "columns": 1810, "elevations_deg": list(range(-15, 16, 2)),
               "range_m": [1, 100], "range_resolution_m": 0.002, "scan_hz": 10}
    world = ElementTree.fromstring(world_sdf(profile, 4))
    fixtures = {}
    sensors = []
    for model in world.findall("./world/model"):
        pose = tuple(map(float, model.findtext("pose").split()))
        size = model.findtext("link/visual/geometry/box/size")
        if size is None:
            sensors.append(pose)
        else:
            fixtures[model.attrib["name"]] = (pose[:3], tuple(map(float, size.split())))
    assert fixtures == {
        "ground": ((0, 0, -0.25), (180, 180, 0.5)),
        "east_wall": ((10, 0, 2), (0.5, 22, 4)),
        "west_wall": ((-10, 0, 2), (0.5, 22, 4)),
        "north_wall": ((0, 11, 2), (20, 0.5, 4)),
        "south_wall": ((0, -11, 2), (20, 0.5, 4)),
        "box": ((4, 3, 1), (2, 2, 2)),
    }
    for pose, y in zip(sensors, (0, 0.4, 0.8, 1.2), strict=True):
        assert pose == pytest.approx((0, y, 1.5, 0, 0, 0))


def test_missing_profile_reports_skip_without_result(tmp_path, monkeypatch, capsys):
    import sys

    import exp_vlp16_lidar_cost as benchmark

    output = tmp_path / "result.json"
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    monkeypatch.setattr(sys, "argv", ["benchmark", "--out", str(output)])
    benchmark.main()
    assert capsys.readouterr().out.startswith("vlp16-lidar-cost: needs local models")
    assert not output.exists()


def test_unreadable_profile_reports_skip(tmp_path, monkeypatch, capsys):
    import sys

    import exp_vlp16_lidar_cost as benchmark

    def denied(path):
        raise PermissionError(path)

    output = tmp_path / "result.json"
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    monkeypatch.setattr(sys, "argv", ["benchmark", "--out", str(output)])
    monkeypatch.setattr(benchmark.Path, "is_file", denied)
    benchmark.main()
    assert capsys.readouterr().out.startswith("vlp16-lidar-cost: needs local models")
    assert not output.exists()


@pytest.mark.parametrize("renderer", ["llvmpipe", "softpipe", "Intel", None])
def test_d3d12_rejects_unverified_renderers(tmp_path, renderer):
    import exp_vlp16_lidar_cost as benchmark

    if renderer:
        (tmp_path / "ogre2.log").write_text(f"GL_RENDERER = {renderer}\n")
    with pytest.raises(RuntimeError, match="renderer"):
        benchmark.renderers(tmp_path, 1, {"GALLIUM_DRIVER": "d3d12"}, False)


def test_launch_ranges_include_slow_trials():
    from exp_vlp16_lidar_cost import aggregate

    runs = [dict(count=4, sensors=[], rtf=r, physics_hz=60*r, cpu_cores=1,
                 wall_target_scans_hz=10*r, sampled_peak_drm_memory_mib=None,
                 device_peak_mib=None) for r in (1, .9, 1)]
    row, = aggregate(runs)
    assert row["rtf"] == 1
    assert row["rtf_range"] == [.9, 1]
    assert row["physics_hz_range"] == [54, 60]


def test_video_requires_consecutive_camera_stamps(monkeypatch):
    from queue import Queue

    import record_vlp16_scan as video

    monkeypatch.setattr(video, "FRAMES", 3)
    events = Queue()
    events.put(["scan", "0", "0", "abc", "1810", "16", "1", "2", "3"])
    for step in (1, 2, 4, 5, 6):
        events.put(["camera", str(step * video.STEP_NS)])
    frames = video.collect(events)
    assert [stamp for stamp, _ in frames] == [step * video.STEP_NS for step in (4, 5, 6)]


def test_camera_and_screen_manifest():
    import csv
    from pathlib import Path

    from record_vlp16_scan import FRAMES, STEP_NS

    with Path("test/results/artifacts/vlp16-scan-source.tsv").open() as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    assert [int(row["frame"]) for row in rows] == list(range(FRAMES))
    for key in ("camera_sha256", "screen_sha256"):
        assert len({row[key] for row in rows}) == FRAMES
    start = int(rows[0]["sim_ns"])
    for index, row in enumerate(rows):
        stamp = int(row["sim_ns"])
        assert stamp == start + index * STEP_NS
        assert 0 <= stamp - int(row["scan_ns"]) <= 7 * STEP_NS
