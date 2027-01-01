import xml.etree.ElementTree as ET

from exp_d455_camera_cost import camera_rig, summarize_stream


def test_rig_sweep_uses_native_sensor_types_and_resolution():
    rig = ET.fromstring(camera_rig("depth-rgb", 4))
    sensors = rig.findall("link/sensor")
    assert len(sensors) == 8
    assert {sensor.attrib["type"] for sensor in sensors} == {"depth_camera", "camera"}
    assert {sensor.findtext("update_rate") for sensor in sensors} == {"30"}
    assert {sensor.findtext("camera/image/height") for sensor in sensors} == {"720", "800"}
    assert len({sensor.findtext("topic") for sensor in sensors}) == 8
    assert not ET.fromstring(camera_rig("depth", 0)).findall(".//sensor")
    assert len(ET.fromstring(camera_rig("depth", 2)).findall(".//sensor")) == 2


def test_static_pixels_can_have_distinct_capture_stamps():
    frames = [(0, "before"), (1, "same"), (1, "same"), (2, "same"), (3, "after")]
    result = summarize_stream(frames, 1, 3, 0.1)
    assert result["distinct_captures"] == 2
    assert result["distinct_payloads"] == 1
    assert result["wall_capture_hz"] == 20


def test_capture_prediction_uses_truncated_sensor_period():
    result = summarize_stream([], 0, 1_000_000_000, 2)
    assert result["expected_wall_hz_at_measured_rtf"] == 0.5 / 0.033


def test_case_summary_preserves_per_stream_spread_and_missing_baseline():
    from exp_d455_camera_cost import summarize_cases

    baseline = {"mode": "depth", "pairs": 0, "rtf": 1, "physics_wall_hz": 60,
                "gazebo_mean_cpu_cores": 0.05, "render_vram_peak_sample_mib": None, "streams": {}}
    measured = []
    for factor in (0.9, 0.7, 0.8):
        measured.append({
            **baseline, "pairs": 1, "rtf": factor, "render_vram_peak_sample_mib": 300,
            "streams": {"/d455/depth_0": summarize_stream([(0, "same")], 0, 1_000_000_000, 1 / factor)},
        })
    zero, one = summarize_cases([baseline, *measured], [("depth", 0), ("depth", 1)])
    assert zero["slowest_stream_wall_hz"] is None
    assert zero["render_vram_peak_sample_mib"] is None
    assert one["repetitions"] == 3
    assert one["rtf"] == {"median": 0.8, "min": 0.7, "max": 0.9}
    assert one["streams"]["/d455/depth_0"]["wall_capture_hz"] == one["slowest_stream_wall_hz"]


def test_capture_log_waits_for_newline_across_polls(tmp_path):
    from exp_d455_camera_cost import read_captures

    log = tmp_path / "capture.log"
    frames = {"/depth": []}
    log.write_text("clock 1\nclock 2")
    with log.open() as records, log.open("a") as writer:
        clock = read_captures(records, frames, 0)
        assert clock == 1
        for fragment in ("3\n/depth 4", "5 abc", "def"):
            writer.write(fragment)
            writer.flush()
            clock = read_captures(records, frames, clock)
            assert clock == 23
            assert frames["/depth"] == []
        writer.write("\nclock 67\n")
        writer.flush()
        assert read_captures(records, frames, clock) == 67
        assert frames["/depth"] == [(45, "abcdef")]


def test_report_separates_launch_identifiers_from_workstation_measurements():
    from exp_d455_camera_cost import combine_results

    def sweep(host, domain):
        return {"environment": {"host": host, "gazebo_sim": "8.16.0", "gz_physics": "7.6.0"}, "runs": [
            {"ros_domain_id": domain, "gz_partition": host, "image_digest": host,
             "host_load_average": {}, "rtf": 0.5}], "cases": [], "warmup_steps": 120,
            "measurement_steps": 600, "renderer": "ogre2 EGL"}

    archive = sweep("archive", 191)
    archive["preview"] = {"ros_domain_id": 190, "gz_partition": "preview"}
    report = combine_results(archive, sweep("local", 146), "GPU")
    assert report["run_env"]["gz_sim"] == "8.16.0"
    assert report["run_env"]["gz_physics"] == "7.6.0"
    assert report["run_env"]["workstation_replay"]["host_gpu"] == "GPU"
    assert report["run_env"]["workstation_replay"]["launches"][0]["ros_domain_id"] == 146
    assert report["run_env"]["nuc_archive"]["launches"][0]["ros_domain_id"] == 191
    assert report["workstation_replay"]["runs"] == report["runs"] == [{"rtf": 0.5}]


def test_server_leaves_preload_to_image_wrapper(monkeypatch):
    from exp_d455_camera_cost import server_environment

    monkeypatch.setenv("LD_PRELOAD", "existing.so")
    monkeypatch.setenv("GALLIUM_DRIVER", "radeonsi")
    assert server_environment(".")["LD_PRELOAD"] == "existing.so"
    monkeypatch.setenv("GALLIUM_DRIVER", "d3d12")
    assert server_environment(".")["LD_PRELOAD"] == "existing.so"


def test_current_sensor_cadence():
    from exp_d455_camera_cost import sensor_period

    assert sensor_period("8.2.2") == 0.033
    period = sensor_period("8.4.0")
    assert summarize_stream([], 0, 1_000_000_000, 2, period)["expected_wall_hz_at_measured_rtf"] == 15


def test_native_library_version(monkeypatch, tmp_path):
    import exp_d455_camera_cost as camera

    library = tmp_path / "libgz-sensors8.so.8.2.3"
    library.touch()
    (tmp_path / "libgz-sensors8.so.8").symlink_to(library)
    monkeypatch.setenv("LD_LIBRARY_PATH", str(tmp_path))
    assert camera.library_version("sensors", 8) == "8.2.3"


def test_radeonsi_requires_ogre_hardware_log(tmp_path, monkeypatch):
    import pytest

    from exp_d455_camera_cost import verify_render_device

    monkeypatch.setenv("GALLIUM_DRIVER", "radeonsi")
    log = tmp_path / "ogre2.log"
    for text in ("", "GL_RENDERER = llvmpipe (LLVM 20)"):
        log.write_text(text)
        with pytest.raises(RuntimeError, match="radeonsi"):
            verify_render_device(log)
    log.write_text("GL_RENDERER = AMD Radeon RX Vega M GH Graphics (radeonsi, vegam)")
    verify_render_device(log)


def test_requested_software_renderer_is_verified(tmp_path, monkeypatch):
    import pytest

    from exp_d455_camera_cost import verify_render_device

    monkeypatch.setenv("GALLIUM_DRIVER", "llvmpipe")
    log = tmp_path / "ogre2.log"
    log.write_text("GL_RENDERER = AMD Radeon")
    with pytest.raises(RuntimeError, match="llvmpipe"):
        verify_render_device(log)
    log.write_text("GL_RENDERER = llvmpipe (LLVM 20)")
    verify_render_device(log)


def test_next_step_stops_at_each_clock_and_rejects_gaps():
    import io
    import time

    import pytest

    from exp_d455_camera_cost import next_step, SIM_STEP_NS

    frames = {"sensor": []}
    records = io.StringIO(f"clock {SIM_STEP_NS} 10\nsensor 42 abc\nclock {3 * SIM_STEP_NS} 30\n")
    deadline = time.monotonic() + 1
    assert next_step(records, frames, 0, deadline) == SIM_STEP_NS
    assert not frames["sensor"]
    with pytest.raises(RuntimeError, match="Missing simulation"):
        next_step(records, frames, SIM_STEP_NS, deadline)
    assert frames["sensor"] == [(42, "abc")]
