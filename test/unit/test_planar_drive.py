import unittest

from exp_planar_drive import build_world, CASES, DT, summarize


class PlanarDriveTest(unittest.TestCase):
    def test_world_dispatches_translation_and_body_arc_at_60_hz(self):
        world, targets = build_world()
        self.assertEqual(world.dt, 1 / 60)
        self.assertEqual([case[0] for case in CASES], ["world_translation", "body_arc"])
        self.assertEqual(len(world.joints), 6)
        self.assertEqual(targets[0][-1], (2.0, 0.0, 0))
        self.assertAlmostEqual(targets[1][-1][2], 2)

    def test_summary_detects_pose_and_velocity_errors_independently(self):
        _, targets = build_world()
        joints = [[1, .5], [0, 0], [0, 0], [0, .5], [0, 0], [0, .4]]
        straight, arc = summarize([(1, joints, [])], targets)
        self.assertAlmostEqual(straight["position_error_m"], 1 - .5 * DT)
        self.assertEqual(straight["linear_error_mps"], 0)
        self.assertAlmostEqual(arc["angular_error_radps"], .1)
