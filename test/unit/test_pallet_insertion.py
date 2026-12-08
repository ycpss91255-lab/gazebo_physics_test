from exp_pallet_insertion import LANES, build_world, summarize


def test_forks_start_with_one_impulse_on_a_free_prismatic_joint(tmp_path):
    for name in LANES[1:]:
        (tmp_path / f"{name}.sdf").write_text(f'<sdf><model name="{name}"><link name="body"/></model></sdf>')
    world = build_world(tmp_path)
    assert world.dt == 1 / 120
    assert world.steps == 640
    assert len(world.joints) == len(world.bodies) == 12
    assert all(command["mode"] == "impulse" and command["load"] == 60 for command in world.joints)


def test_entry_uses_peak_tip_penetration_before_each_render_frame():
    positions = [0.8, 0.1, 0.8, 0.04, 0.8, 0.8]
    samples = [(step, [(position,)] * 12, []) for step, position in enumerate(positions, start=1)]
    result = summarize(samples)
    assert abs(result[0]["forks"][0]["penetration_depth_m"] - .07) < 1e-10
    assert not result[0]["any_entered"]
