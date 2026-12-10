from pathlib import Path
import json
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from exp_planar_cmd_vel import DURATION, DT, PUBLISH_HZ, build_world, main, measure


class PlanarCmdVelTest(unittest.TestCase):
    def test_main_fails_when_grounded_chassis_misses_integrated_twist(self):
        stationary = [0, 0, .075, 1, 0, 0, 0, 0, True]
        moving = [.005, 0, .075, 1, 0, 0, 0, .3, True]
        rows = [(0, [], [stationary])] + [
            (step, [], [moving]) for step in range(1, round(DURATION / DT) + 1)
        ]

        def run_case(command, domain):
            return dict(measure(rows, command, start=1), ros_domain_id=domain,
                        publish_sim_time_ns=[round(index * 1e9 / PUBLISH_HZ)
                                             for index in range(DURATION * PUBLISH_HZ)])

        with TemporaryDirectory() as directory:
            out = Path(directory) / "result.json"
            with patch("sys.argv", ["exp_planar_cmd_vel.py", "--out", str(out)]), \
                 patch("exp_planar_cmd_vel.run_case", side_effect=run_case), \
                 patch("exp_planar_cmd_vel.schema.gazebo_version", return_value="8.11.0"):
                exit_code = main()
            result = json.loads(out.read_text())

        self.assertEqual(exit_code, 1)
        self.assertFalse(result["pass"])
        self.assertTrue(all(check["pass"] for check in result["checks"]))
        self.assertEqual({law["id"]: law["pass"] for law in result["laws"]}, {
            "straight position": False, "straight heading": True,
            "arc position": False, "arc heading": False,
        })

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
