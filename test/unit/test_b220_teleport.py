import json
import xml.etree.ElementTree as ET

import pytest

from common import b220_teleport
from common.l2 import target


def test_world_uses_only_pose_commands_and_preserves_isaac_tick_targets(tmp_path):
    world = b220_teleport.TeleportWorld(dt=1 / 240)
    path = world.write(tmp_path)
    scene = ET.parse(path)
    assert scene.findtext(".//model[@name='plate_static']/static") == "true"
    moving = scene.find(".//model[@name='plate_dynamic']")
    assert moving.findtext("static") == "false"
    assert float(moving.findtext("link/inertial/mass")) == 1e6
    spec = json.loads((tmp_path / "spec.json").read_text())
    for plate in (spec["bodies"][0], spec["bodies"][2]):
        assert plate["mode"] == "teleport"
        motion = plate["motion"][0]
        for tick in range(60, 361):
            assert target(motion, tick * 4 * world.dt) == pytest.approx((tick - 60) / 150)
    assert world.steps == 1440


def test_world_passes_supported_engine_option_and_dart_settings(tmp_path):
    bullet = b220_teleport.TeleportWorld(dt=.001, engine="bullet-featherstone")
    assert bullet.sim_options == ("--physics-engine", "gz-physics-bullet-featherstone-plugin")
    dart = b220_teleport.TeleportWorld(
        dt=.001, detector="bullet", solver="pgs", contact_tuning=True
    )
    scene = ET.parse(dart.write(tmp_path))
    assert scene.findtext(".//physics/dart/collision_detector") == "bullet"
    assert scene.findtext(".//physics/dart/solver/solver_type") == "pgs"
    for surface in scene.findall(".//surface/contact"):
        for engine in ("ode", "bullet"):
            assert surface.findtext(f"{engine}/soft_cfm") == "0"
            assert surface.findtext(f"{engine}/soft_erp") == "0.8"
        assert surface.findtext("ode/max_vel") == "10"
        assert surface.findtext("ode/min_depth") == "0"


def test_displacement_uses_settled_baseline_and_agreement_band():
    world = b220_teleport.TeleportWorld(dt=1 / 60)
    body = [0, 0, .3, 1, 0, 0, 0, 0, True]
    start = [1.01, 0, .15, 1, 0, 0, 0, 0, False]
    end = [2.19, 0, .15, 1, 0, 0, 0, .4, False]
    samples = [[step, [], [body, start if step <= 60 else end] * 2]
               for step in range(1, world.steps + 1)]
    lanes = b220_teleport.summarize(world, samples, isaac_displacement=1.193331241607666)
    assert lanes[0]["cube_displacement_m"] == pytest.approx(1.18)
    assert lanes[0]["within_5_percent"] is True
