"""Round-two measurement and report regressions."""
import pytest


def test_teleport_trace_distinguishes_supported_and_falling_motion():
    from common.kinematic import teleport_history

    def row(step, plate_x, cube_x, cube_z, contact):
        return [step, [], [[plate_x, 0, .6, 1, 0, 0, 0, 0, contact],
                            [cube_x, 0, cube_z, 1, 0, 0, 0, 0, False]]]

    trace = teleport_history([row(1, 0, 0, .8, True), row(2, .7, 0, .8, True),
                              row(3, 1, -.02, .78, True), row(4, 1.5, -.25, .1, False)], 0, .001)
    assert trace["max_abs_supported_payload_travel_m"] == 0
    assert trace["final_excursion"]["payload_travel_m"] == -.25


def test_triangular_carry_command():
    from common.interaction import triangular

    assert triangular(0) == (0, 0)
    assert triangular(2.5) == pytest.approx((2.34375, 1.875))
    assert triangular(5) == pytest.approx((4.6875, 0))
    assert triangular(7) == triangular(5)


def test_report_keeps_peer_sha_and_missing_peer_items(tmp_path):
    from tools.compare import render

    report = render(tmp_path, "12345678")
    assert "12345678" in report
    assert "| Item | Isaac law | Gazebo law | MuJoCo law | Behavioral agreement with Isaac |" in report
    assert "N/A (three-engine evidence incomplete)" in report


def test_camera_projects_target_to_center():
    from common.visual import project

    eye = (5.5, -5.5, 3.6)
    target = (.25, 0, .55)
    assert project(target, eye, target, 1.2864, 1280, 720) == pytest.approx((0, 0), abs=1e-14)


def test_attachment_and_finite_drive_laws_reject_bad_measurements():
    from common import laws

    assert laws.spring_give(100, 1e4) == pytest.approx(.0981)
    assert laws.ramp_lag_mm(.4, 1, 1e4) == pytest.approx(8)
    assert laws.push_backoff_mm(.5, 1, 0, .4, 1e4) == pytest.approx(.4905)
    assert not laws.frame_checks(dict(mean_lum=0, nonblack_frac=0, channel_std=0, lum_span=0))[0]["pass"]


def test_model_a_path_preserves_heading_and_hold():
    from common.modela import path

    assert path(8) == pytest.approx((2.5, 0, 0))
    assert path(28) == pytest.approx((5.964101615, 2, 1.047197551))
    assert path(40) == path(28)


def test_matched_deviation_uses_absolute_reference_and_reports_zero():
    from tools.matched_report import deviation

    assert deviation(-3, -2) == "-50.0%"
    assert deviation(0, 0) == "0.0%"
    assert deviation(.5, 0) == "undefined (zero reference)"


def test_demo_script_rejects_unknown_mode(tmp_path):
    from pathlib import Path
    import subprocess

    root = Path(__file__).resolve().parents[2]
    stub = tmp_path / "docker"
    stub.write_text("#!/bin/sh\nexit 73\n")
    stub.chmod(0o755)
    result = subprocess.run(["bash", "script/ci/record_demo.sh", "unknown"], cwd=root,
                            text=True, capture_output=True, env={"PATH": f"{tmp_path}:/usr/bin:/bin"})
    assert result.returncode == 2
    assert "usage:" in result.stderr


def test_matched_observation_uses_command_written_before_physics():
    from common.interaction import command_time

    dt = 1 / 60
    assert command_time(1, dt, True) == 0
    assert command_time(180, dt, True) == pytest.approx(3 - dt)
    assert command_time(180, dt, False) == pytest.approx(3)


def test_payload_drag_is_sent_to_the_probe_with_mass_scaling():
    from common.l2 import payload
    from common.probe import World

    world = World(.001, 1)
    payload(world, "cube", .2, 2, (0, 0, .8), damping=.2)
    assert world.bodies[0]["linear_drag_N_s_per_m"] == pytest.approx(.4)
    assert "<velocity_decay>" not in world.models[0]


def test_push_trace_retains_every_command_pose_and_contact():
    from common.interaction import push_points

    samples = [
        [1, [], [[0, 0, .32, 1, 0, 0, 0, 0, False],
                 [1, 0, .15, 1, 0, 0, 0, 0, False],
                 [.1, 4, .32, 1, 0, 0, 0, 0, False]]],
        [2, [], [[.2, 0, .32, 1, 0, 0, 0, 0, True],
                 [1.1, 0, .15, 1, 0, 0, 0, .1, False],
                 [.3, 4, .32, 1, 0, 0, 0, 0, False]]],
    ]
    settled = [
        3, [], [[.33, 0, .32, 1, 0, 0, 0, 0, False],
                [1.1, 0, .15, 1, 0, 0, 0, 0, False],
                [.35, 4, .32, 1, 0, 0, 0, 0, False]],
    ]
    matched, = push_points(samples + [settled], [.15, .35, .35],
                           [("FF", True, 0), ("FF", False, 2)], 1e4, 3, 1,
                           isaac_matched=True)
    assert matched["isaac_metrics"] == pytest.approx({
        "backoff_overall_mm": 150,
        "backoff_contact_mm": 150,
        "control_following_lag_mm": 50,
        "contact_reaction_mm": 100,
        "steady_lag_mm": 20,
    })
    case, = push_points(samples, [.15, .35], [("FF", True, 0), ("FF", False, 2)],
                        1e4, 3, 1)
    assert case["stiffness"] == 1e4
    assert case["feed_forward"] is True
    assert case["time_series"] == {
        "time_s": [3, 6],
        "command_x_m": [.15, .35],
        "plate_xyz_m": [[0, 0, .32], [.2, 0, .32]],
        "control_plate_x_m": [.1, .3],
        "cube_xyz_m": [[1, 0, .15], [1.1, 0, .15]],
        "plate_cube_contact": [False, True],
    }
    assert case["cube"]["contact_backoff_mm"] == pytest.approx(100)


def test_push_trace_sidecar_round_trips_cases(tmp_path):
    import gzip
    import json

    from common.interaction import write_push_series

    output = tmp_path / "D1.json"
    trace = {
        "time_s": [0.000031625124568, 0.000063250249136],
        "plate_xyz_m": [[1.0000000001234, 0, .32], [1.0000000005678, 0, .32]],
        "plate_cube_contact": [False, True],
    }
    points = [
        {"stiffness": 1e7, "feed_forward": False, "time_series": trace},
        {"stiffness": 1e7, "feed_forward": True, "time_series": trace},
    ]
    write_push_series(output, points)
    for index, point in enumerate(points):
        link = point["time_series"]
        assert set(link) == {"path", "case_index", "sample_count"}
        assert link["case_index"] == index
        assert link["sample_count"] == 2
        with gzip.open(output.parent / link["path"], "rt") as stream:
            case = json.load(stream)[index]
        assert case["stiffness"] == point["stiffness"]
        assert case["feed_forward"] is point["feed_forward"]
        assert case["time_series"] == {
            "time_s": [0.000031625125, 0.000063250249],
            "plate_xyz_m": [[1.000000000123, 0, .32], [1.000000000568, 0, .32]],
            "plate_cube_contact": [False, True],
        }


@pytest.mark.parametrize("matched", [False, True])
def test_push_replay_metadata(monkeypatch, matched):
    from common import interaction

    monkeypatch.setenv("ROS_DOMAIN_ID", "162")
    monkeypatch.setattr(interaction, "STIFFNESSES", ())
    params, data, _, _ = interaction.measure("push", isaac_matched=matched)
    assert "ros_domain_id" not in params
    if matched:
        assert data["isaac_time_series"]["status"] == "Isaac data pending (paused)"
    else:
        assert "isaac_time_series" not in data
