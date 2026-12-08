import pytest

from common.cli import matched_variant


def test_matched_drive_defaults_to_native_spring():
    assert matched_variant("A-212", True, None) == "native-spring"


def test_effort_uses_free_motion_and_excludes_stop_reaction():
    from common.drive import infer_drive_effort

    rows = [(0, 0, 250000, 49.05), (-.01, -.04905, 250000, 49.05),
            (-.02, -.0981, 250000, 49.05), (-2, 0, 250000, 49.05)]
    effort, count = infer_drive_effort(rows, .01, 10)
    assert effort == pytest.approx(49.05)
    assert count == 2


@pytest.mark.parametrize("dt, start_step", [(0.001, 1000), (1 / 60, 60)])
def test_tipping_detector_retains_inversion_and_records_edge_events(dt, start_step):
    from common.kinematic import carry_trace

    plate = [0, 0, .6, 1, 0, 0, 0, 0, 1, 0, 0]
    cube = [0, 0, .8, 1, 0, 0, 0, 0, 0, 0, 0]
    later_plate = [1, *plate[1:8], 0, 0, 0]
    later_cube = [0, 0, .6, 0, 0, 1, 0, 0, 0, 0, -1]
    trace = carry_trace([(start_step, [], [plate, cube]),
                         (start_step + 1, [], [later_plate, later_cube])], 0, dt)
    assert trace["max_abs_payload_pitch_deg"] == pytest.approx(180)
    for event in ("full_footprint_loss", "top_contact_loss", "first_fall", "final_excursion"):
        assert trace[event]["time_s"] == pytest.approx(dt)
    assert trace["last_top_contact"]["time_s"] == 0


def test_push_includes_damping_pairs_and_one_nonstatic_teleport(monkeypatch):
    from common import kinematic
    from common.l2 import target

    def run(world):
        bodies = []
        for body in world.bodies:
            if "motion" in body:
                x, y, z, _ = (target(command, 8) for command in body["motion"])
            else:
                x, y, z = 1, 0, .15
            bodies.append([x, y, z, 1, 0, 0, 0, 0, 0, 0, 0, 0])
        return [(8000, [], bodies)]

    monkeypatch.setattr(kinematic.World, "run", run)
    _, data, _, _ = kinematic.b220()
    assert {(row["recipe"], row["payload_damping_per_s"]) for row in data["damping_control"]} == {
        ("velocity", .2), ("teleport", .2)
    }
    assert data["nonstatic_teleport"]["recipe"] == "nonstatic_teleport"
    assert "normal_contact_impulse_Ns" in data["nonstatic_teleport"]
    assert "max_geometric_overlap_m" in data["nonstatic_teleport"]
    assert data["servo_control"]["recipe"] == "servo"


def test_viz_encoder_preserves_existing_movie_when_encoder_is_missing(tmp_path, monkeypatch):
    from common.visual import encode_video

    output = tmp_path / "old.mp4"
    output.touch()
    monkeypatch.delenv("PHYSICS_FFMPEG", raising=False)
    monkeypatch.setattr("common.visual.shutil.which", lambda _: None)
    with pytest.raises(RuntimeError, match="FFmpeg is required"):
        encode_video([], output)
    assert output.exists()


def test_camera_samples_use_sensor_timestamps_and_segment_both_edges(tmp_path):
    from common.visual import camera_samples, segment_edges

    for stamp in (1000000000, 3490000000, 5980000000):
        (tmp_path / f"{stamp}.ppm").touch()
    paths = camera_samples(tmp_path, .001, 3)
    assert [step for step, _ in paths] == [1000, 3490, 5980]
    class SegmentationFixture:
        width, height = 120, 80

        def load(self):
            pixels = {(x, y): (110, 110, 110) for x in range(self.width) for y in range(self.height)}
            pixels.update({(x, y): (0, 20, 200) for x in range(20, 61) for y in range(25, 56)})
            pixels.update({(x, y): (0, 220, 0) for x in range(71, 77) for y in range(30, 51)})
            return pixels

    assert segment_edges(SegmentationFixture()) == (61, 71)


def test_matched_health_keeps_unstable_values_out_of_deviations():
    from tools.matched_report import _matched_measurements

    result = {"item": "A-212", "engine": "gazebo", "measurements": {"points": [
        {"stiffness_N_per_m": 5000, "solver_health": "ok", "droop_mm": 19.62},
        {"stiffness_N_per_m": 100000, "solver_health": "unstable", "droop_mm": -33},
    ]}}
    assert _matched_measurements(result)["points[5000].droop_mm"] == 19.62
    assert "points[100000].droop_mm" not in _matched_measurements(result)


def test_matched_keys_distinguish_damping_and_reject_duplicates():
    from tools.matched_report import _matched_measurements

    point = {"stiffness_N_per_m": 1e6, "damping_factor": .25, "droop_mm": .1}
    result = {"item": "A-212", "engine": "gazebo", "measurements": {"points": [point, point]}}
    assert len(_matched_measurements({**result, "measurements": {"points": [point, dict(point, damping_factor=.5)]}})) == 2
    with pytest.raises(ValueError, match="duplicate"):
        _matched_measurements(result)


def test_readback_floor_does_not_claim_exact_zero():
    from common.probe import readback_m

    assert readback_m(0) == "< 1e-6 m (readback floor)"
    assert readback_m(1.2e-6) == 1.2e-6


def test_d1_recording_exposes_encoder_to_the_simulator(tmp_path, monkeypatch):
    import os
    import subprocess
    from pathlib import Path

    script = Path("script/ci/record_demo.sh")
    fake_repo = tmp_path / "repo"
    target = fake_repo / script
    target.parent.mkdir(parents=True)
    target.write_text(script.read_text())
    encoder = tmp_path / "my-encoder"
    encoder.touch()
    mock_docker = tmp_path / "docker"
    mock_docker.write_text("""#!/bin/bash
set -eu
case "$*" in
    *my-encoder:/usr/local/bin/ffmpeg:ro*)
        mkdir -p .demo-artifacts/law-videos
        printf 'video' > .demo-artifacts/law-videos/D1.mp4
        ;;
    *) exit 42 ;;
esac
""")
    mock_docker.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path}:{os.environ['PATH']}")
    monkeypatch.setenv("PHYSICS_FFMPEG", str(encoder))
    monkeypatch.setenv("PHYSICS_VIDEO_IMAGE", "fixture")
    subprocess.run(["bash", str(target), "d1"], check=True)
    assert (fake_repo / ".demo-artifacts/demo.mp4").read_text() == "video"


def test_video_preserves_camera_pixel_scale():
    from common.visual import panel_size

    assert panel_size((960, 540)) == (1920, 540)


def test_diagnostic_column_keeps_raw_unstable_value_without_percent(monkeypatch, tmp_path):
    from tools import compare

    reference = {"item": "A-212", "engine": "isaac", "params": {"dt_s": 1/60},
                 "measurements": {"points": [{"stiffness_N_per_m": 1e5, "droop_mm": .981}]}}
    unstable = {"item": "A-212", "engine": "gazebo", "measurements": {"points": [
        {"stiffness_N_per_m": 1e5, "droop_mm": -33, "solver_health": "unstable"}]}}
    monkeypatch.setattr(compare, "recording",
                        lambda directory, item: unstable if directory.name == "explicit-pd" else None)
    lines = compare.matched_rows("A-212", tmp_path, None, reference)
    row = next(line for line in lines if line.startswith("| points[100000].droop_mm "))
    assert "unstable (raw -33)" in row
    assert "%" not in row
