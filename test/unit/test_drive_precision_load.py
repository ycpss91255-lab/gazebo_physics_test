import unittest

from exp_drive_precision_load import build_world, data, DT


class LoadPrecisionTest(unittest.TestCase):
    def test_world_probes_external_payload_independently(self):
        world = build_world()
        self.assertEqual([joint["k"] for joint in world.joints], [100000, 5000])
        self.assertEqual([body.get("partner") for body in world.bodies],
                         ["payload_0", None, "payload_1", None])

    def test_settled_droop_and_contact_read_different_channels(self):
        joints = [[.299, 0, 100, 100], [.28, 0, 100, 100]]
        bodies = [[0, 0, .5] + [0] * 8 + [98], [0, 0, .6195] + [0] * 9,
                  [0, 0, .48] + [0] * 8 + [99], [0, 0, .60025] + [0] * 9]
        rows = data([(50, joints, bodies)])
        self.assertAlmostEqual(rows[0]["droop_mm"], 1)
        self.assertAlmostEqual(rows[1]["droop_mm"], 20)
        self.assertEqual([row["contact_force_N"] for row in rows], [98, 99])
        self.assertEqual(DT, .0001)

    def test_payload_gap_sign_and_steady_window(self):
        joints = [[.299], [.28]]
        def bodies(payload_z):
            return [[0, 0, z] + [0] * 9 for z in (.5, payload_z, .48, .60025)]

        rows = data([(89999, joints, bodies(.622))] * 49
                    + [(90000, joints, bodies(.622))]
                    + [(90001, joints, bodies(.6195))] * 5000
                    + [(95001, joints, bodies(.6197))] * 5000)
        self.assertAlmostEqual(rows[0].get("payload_gap_mm", 0), -.4)
        self.assertAlmostEqual(rows[0]["payload_gap_steady"]["min_mm"], -.5)
        self.assertAlmostEqual(rows[0]["payload_gap_steady"]["max_mm"], -.3)
        self.assertAlmostEqual(rows[0]["trace"][0]["payload_gap_mm"], 2)
        self.assertAlmostEqual(rows[1]["payload_gap_mm"], .25)

    def test_gap_comparison_uses_pinned_isaac_values_and_reports_readback_floor(self):
        joints = [[.299], [.28]]
        bodies = [[0, 0, z] + [0] * 9 for z in (.5, .62, .48, .6)]
        rows = data([(50, joints, bodies)])
        for row, isaac_gap in zip(rows, (-.4189980030059326, -.5585920810698974)):
            self.assertEqual(row["isaac_payload_gap_mm"], isaac_gap)
            self.assertAlmostEqual(row["gazebo_minus_isaac_final_gap_mm"], -isaac_gap)
            self.assertEqual(row["payload_gap_steady"]["mean_report"], "< 0.001 mm (readback floor)")
            self.assertEqual(row["payload_gap_steady"]["final_report"], "< 0.001 mm (readback floor)")
