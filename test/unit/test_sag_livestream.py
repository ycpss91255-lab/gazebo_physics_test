import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from common.l2 import target
from exp_sag_livestream import write_scene


class SagLivestreamTest(unittest.TestCase):
    def test_world_exposes_loaded_lift_and_command_reference(self):
        with TemporaryDirectory() as name:
            directory = Path(name)
            world = ET.parse(write_scene(directory))
            spec = json.loads((directory / "spec.json").read_text())
        self.assertIsNotNone(world.find('.//plugin[@name="gz::sim::systems::SceneBroadcaster"]'))
        self.assertEqual(world.findtext('.//model[@name="lift"]/link[@name="arm"]/inertial/mass'), '10')
        self.assertIsNotNone(world.find('.//model[@name="target"]/link/visual'))
        joint, = spec['joints']
        self.assertEqual(joint['k'], 5000)
        self.assertEqual([target(joint['target'], t) for t in (1, 5, 9)], [.3, 0, .3])
