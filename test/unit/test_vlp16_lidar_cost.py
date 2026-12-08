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


@pytest.mark.parametrize("host", ["core.cyc-nuc-003", "core.cyc-nuc-005", "cyc-nuc-003", None])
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
    if host is not None:
        command.extend(("--host", host))
    monkeypatch.setattr(sys, "argv", command)
    monkeypatch.setattr(benchmark, "read_profile", lambda path: {})
    monkeypatch.setattr(benchmark.subprocess, "check_output", lambda *args, **kwargs: "8.11.0")
    monkeypatch.setattr(benchmark, "run_arm", lambda *args: {})
    monkeypatch.setattr(benchmark, "aggregate", lambda runs: [{"count": 0}])

    if host == "core.cyc-nuc-003":
        benchmark.main()
        assert json.loads(output.read_text())["host"] == host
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
