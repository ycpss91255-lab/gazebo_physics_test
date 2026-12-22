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
