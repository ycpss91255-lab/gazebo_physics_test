from pathlib import Path
import json
import math
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from common.laws import integrate_twist
from exp_planar_cmd_vel import DURATION, DT, PUBLISH_HZ, build_world, main, measure


class PlanarCmdVelTest(unittest.TestCase):
    def test_chassis_and_floor_have_no_sliding_drag(self):
        chassis, floor = build_world().models
        for surface in (chassis, floor):
            ode = ElementTree.fromstring(surface).find(".//friction/ode")
            for coefficient in ("mu", "mu2"):
                self.assertEqual(float(ode.findtext(coefficient)), 0)

    def test_main_accepts_one_step_latency(self):
        self.check_tracking(1, True)

    def test_main_rejects_excessive_latency(self):
        self.check_tracking(6, False)

    def check_tracking(self, delay, passes):
        def run_case(command, domain):
            rows = []
            for step in range(round(DURATION / DT) + 1):
                t = max(0, step - delay) * DT
                x, y, yaw = integrate_twist((0, 0, 0), command, t, True)
                body = [x, y, .075, math.cos(yaw / 2), 0, 0, math.sin(yaw / 2), .5 if t else 0, True]
                rows.append((step, [], [body]))
            return dict(measure(rows, command, start=1), run_env=dict(ros_domain_id=domain, gz_partition=str(domain)),
                        publish_sim_time_ns=[round(index * 1e9 / PUBLISH_HZ)
                                             for index in range(DURATION * PUBLISH_HZ)])

        with TemporaryDirectory() as directory:
            out = Path(directory) / "result.json"
            with patch("sys.argv", ["exp_planar_cmd_vel.py", "--out", str(out)]), \
                 patch("exp_planar_cmd_vel.run_case", side_effect=run_case), \
                 patch("exp_planar_cmd_vel.schema.gazebo_version", return_value=dict(gz_sim="8.11.0", gz_physics="7.6.0")):
                exit_code = main()
            result = json.loads(out.read_text())

        self.assertEqual(set(result["run_env"]["cases"]), {"straight", "arc"})
        for row in result["measurements"]["cases"]:
            self.assertIn("publish_sim_time_ns", row)
            self.assertFalse({"ros_domain_id", "gz_partition", "run_env"}.intersection(row))
            self.assertGreater(result["run_env"]["cases"][row["case"]]["ros_domain_id"], 0)
        self.assertEqual(exit_code, 0 if passes else 1)
        self.assertEqual(result["pass"], passes)
        self.assertEqual(result["measurements"]["isaac"], "Isaac data pending (paused)")
        self.assertTrue(all(check["pass"] for check in result["checks"]))
        self.assertEqual({law["id"]: law["pass"] for law in result["laws"]}, {
            "straight position": passes, "straight heading": True,
            "arc position": passes, "arc heading": passes,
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
