from pathlib import Path
import sys
import unittest
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from exp_planar_cmd_vel import build_world, measure


class PlanarCmdVelTest(unittest.TestCase):
    def test_velocity_control_uses_a_free_chassis(self):
        world = build_world()
        model = ElementTree.fromstring(world.models[0])
        self.assertEqual(model.findall("joint"), [])
        self.assertEqual(model.findtext("plugin/topic"), "/cmd_vel")
        self.assertEqual(world.joints, [])

    def test_report_rebases_the_first_moving_sample(self):
        stationary = [10, 0, .1, 0, 0, 0, 0, 0, 0]
        moving = [10.005, 0, .1, 0, 0, 0, .5, 0, 0]
        next_sample = [10.010, 0, .1, 0, 0, 0, .5, 0, 0]
        rows = [(1, [], [stationary]), (2, [], [moving]), (3, [], [next_sample])]
        result = measure(rows, (.5, 0, 0), duration=.01, dt=.01)
        self.assertAlmostEqual(result["trace"][-1]["pose"][0], .01)
        self.assertAlmostEqual(result["position_error_m"], 0)
