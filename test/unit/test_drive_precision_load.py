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
        bodies = [[0] * 11 + [98], [0] * 12, [0] * 11 + [99], [0] * 12]
        rows = data([(50, joints, bodies)])
        self.assertAlmostEqual(rows[0]["droop_mm"], 1)
        self.assertAlmostEqual(rows[1]["droop_mm"], 20)
        self.assertEqual([row["contact_force_N"] for row in rows], [98, 99])
        self.assertEqual(DT, .0001)
