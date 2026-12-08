from xml.etree import ElementTree as ET

from exp_sag_import_modes import build_world, cases, summarize


def test_archived_sag_protocol_matches_across_import_and_stream_modes():
    assert list(cases()) == [("sdf", False), ("urdf", False), ("sdf", True), ("urdf", True)]
    for scene, live in cases():
        world = build_world(scene, live, import_urdf=lambda fixture: ET.fromstring(
            '<model name="lift"><link name="base"/><link name="arm"/>'
            '<joint name="drive" type="prismatic"><axis><dynamics><damping>0</damping></dynamics></axis></joint></model>'))
        assert world.dt == 1 / 60
        assert world.steps == 400
        assert bool(world.systems) == live
        assert world.real_time_factor == float(live)
        (model,), (drive,) = world.drive_scene()
        dynamics = ET.fromstring(model).findall('joint[@name="drive"]/axis/dynamics')
        assert len(dynamics) == 1
        assert float(dynamics[0].findtext("spring_stiffness")) == 100000
        assert drive["mode"] == "spring_target"
        assert drive["k"] == 100000 and drive["d"] == 2000
        assert drive["target"]["offset"] == .3


def test_sag_result_measures_droop_and_last_sixty_steps():
    trajectory = [.1] * 340 + [.298, .3] * 29 + [.3, .299019]
    result = summarize([(index, [(q,)], []) for index, q in enumerate(trajectory, 1)])
    assert abs(result["droop_mm"] - .981) < 1e-9
    assert abs(result["drift_mm"] - 2) < 1e-9
    assert abs(result["predicted_mm"] - .981) < 1e-9
