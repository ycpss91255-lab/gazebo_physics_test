from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from common import attachments
from common.probe import World


class ArticTest(unittest.TestCase):
    def test_artic_builds_floating_two_link_followers_and_keeps_a_trace(self):
        def samples(world):
            followers = [ElementTree.fromstring(model) for model in world.models
                         if model.startswith('<model name="child_')]
            self.assertEqual(len(followers), 4)
            for follower in followers:
                self.assertEqual([link.attrib["name"] for link in follower.findall("link")],
                                 ["body", "child"])
                fixed, = follower.findall("joint")
                self.assertEqual(fixed.attrib["type"], "fixed")
                self.assertEqual(fixed.findtext("parent"), "body")
                self.assertEqual(fixed.findtext("child"), "child")
            return [(step, [[step / 60]] * 4,
                     [[step / 60, 0, 2.0], [step / 60, 0, 1.4]] * 4)
                    for step in range(1, world.steps + 1)]

        with patch.object(World, "run", samples):
            params, measurements, _, _ = attachments.weld(isaac_matched=True, artic=True)
        self.assertTrue(params["artic"])
        self.assertEqual(measurements["lanes"][0]["follow_ratio"], 1)
        self.assertGreater(len(measurements["lanes"][0]["trace"]), 5)
