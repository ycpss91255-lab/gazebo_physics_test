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
        self.assertEqual(model.findtext("link/gravity"), "true")
        self.assertEqual(world.bodies[0]["partner"], "ground")
        self.assertEqual(world.joints, [])

    def test_ground_gates_reject_the_25_mm_float_and_lost_contact(self):
        from exp_planar_cmd_vel import ground_checks

        cases = (
            (.075, True, .075, True, True),
            (.100, True, .100, True, False),
            (.075, False, .075, True, False),
            (.075, True, .075, False, False),
            (.075, True, .100, True, False),
        )
        for settled_z, settled_contact, moving_z, moving_contact, passes in cases:
            with self.subTest(case=(settled_z, settled_contact, moving_z, moving_contact)):
                settled = [0, 0, settled_z, 1, 0, 0, 0, 0, settled_contact]
                moving = [.005, 0, moving_z, 1, 0, 0, 0, .5, moving_contact]
                rows = [(1, [], [settled]), (2, [], [moving])]
                result = measure(rows, (.5, 0, 0), start=1, duration=.01, dt=.01)
                self.assertEqual(all(check["pass"] for check in ground_checks("straight", result)), passes)

    def test_report_rebases_the_first_moving_sample(self):
        stationary = [10, 0, .1, 1, 0, 0, 0, 0, 0]
        moving = [10.005, 0, .1, 1, 0, 0, 0, .5, 0]
        next_sample = [10.010, 0, .1, 1, 0, 0, 0, .5, 0]
        rows = [(1, [], [stationary]), (2, [], [moving]), (3, [], [next_sample])]
        result = measure(rows, (.5, 0, 0), start=1, duration=.02, dt=.01)
        self.assertAlmostEqual(result["trace"][-1]["pose"][0], .01)
        self.assertAlmostEqual(result["position_error_m"], 0)
