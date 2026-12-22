from exp_pallet_insertion import LANES, build_world, summarize


def test_forks_start_with_one_impulse_on_a_free_prismatic_joint(tmp_path):
    for name in LANES[1:]:
        (tmp_path / f"{name}.sdf").write_text(f'<sdf><model name="{name}"><link name="body"/></model></sdf>')
    world = build_world(tmp_path)
    assert world.dt == 1 / 120
    assert world.steps == 640
    assert len(world.joints) == len(world.bodies) == 15
    assert all(command["mode"] == "impulse" and command["load"] == 60 for command in world.joints)


def test_entry_uses_peak_tip_penetration_before_each_render_frame():
    positions = [0.8, 0.1, 0.8, 0.04, 0.8, 0.8]
    samples = [(step, [(position,)] * 15, []) for step, position in enumerate(positions, start=1)]
    result = summarize(samples)
    assert abs(result[0]["forks"][0]["penetration_depth_m"] - .07) < 1e-10
    assert not result[0]["any_entered"]


def test_decomposition_difference_reports_measured_depths():
    from exp_pallet_insertion import differences

    case = dict(lane="convexDecomposition", forks=[
        dict(lateral_y_m=y, penetration_depth_m=d, isaac_penetration_depth_m=i)
        for y, d, i in [(-.15, .12345, 2.6284), (0, -.005, .005), (.15, .02, 2.6284)]
    ])
    report = " ".join(differences([case]))
    for value in ("0.12345", "-0.00500", "0.02000", "2.62840", "0.00500"):
        assert value in report


def test_camera_selects_even_physics_ticks_without_filling_gaps(tmp_path):
    from encode_pallet_insertion import camera_frames

    for step in (1, 2, 3, 4, 5, 7, 8):
        (tmp_path / f"{8333333 * step}.ppm").touch()
    assert [int(path.stem) for path in camera_frames(tmp_path)] == [16666666, 33333332, 66666664]


def test_camera_teardown_requires_complete_capture(tmp_path, monkeypatch):
    import signal
    import subprocess
    from pathlib import Path

    import pytest

    from common.probe import World
    from exp_pallet_insertion import run_capture

    world = World(1 / 120, 640 / 120)
    world.camera_output = tmp_path
    count = 640
    status = -signal.SIGSEGV

    def simulate(command, **kwargs):
        Path(command[-1]).with_name("samples").write_text("".join(
            f"[{i},[],[]]\n" for i in range(1, count + 1)))
        return subprocess.CompletedProcess(command, status)

    monkeypatch.setattr(subprocess, "run", simulate)
    for tick in range(2, 641, 2):
        with (tmp_path / f"{tick * 8333333}.ppm").open("wb") as frame:
            frame.truncate(len(b"P6\n1280 720\n255\n") + 1280 * 720 * 3)
    assert len(run_capture(world)) == 640
    status = 1
    with pytest.raises(subprocess.CalledProcessError):
        run_capture(world)
    status = -signal.SIGSEGV
    count = 639
    with pytest.raises(RuntimeError, match="640 probe samples"):
        run_capture(world)
    count = 640
    (tmp_path / "16666666.ppm").unlink()
    with pytest.raises(RuntimeError, match="320"):
        run_capture(world)


def test_pallet_baseline_records_synchronous_decomposition():
    import json
    from pathlib import Path

    result = json.loads(Path("test/results/pallet-insertion.json").read_text())
    settings = result["params"]["decomposition"]
    assert settings["async_acd"] is False
    assert settings["rank_tolerance"] == 1e-7
    assert settings["hulls_returned"] == settings["hulls_kept"] + settings["dropped_rank_lt3"]
    assert settings["hulls_kept"] == 64
    assert settings["dropped_rank_lt3"] == 0
