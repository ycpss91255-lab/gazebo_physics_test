import json
from xml.etree import ElementTree as ET

import pytest

from exp_collision_import import BOXES, ISAAC_REFERENCE, ROOT, compare_isaac, fixture, inspect


def test_fixture_preserves_the_source_box_parameters():
    root = ET.fromstring(fixture())
    authored = root.findall("link/collision")
    assert len(authored) == 3
    for element, (_, dimensions, origin) in zip(authored, BOXES, strict=True):
        assert tuple(map(float, element.find("origin").attrib["xyz"].split())) == origin
        assert tuple(map(float, element.find("geometry/box").attrib["size"].split())) == dimensions


def test_inspection_distinguishes_mesh_and_analytic_colliders():
    sdf = """<sdf><model name="multibox"><link name="base_link">
      <collision name="analytic"><pose>.3 0 0 0 0 0</pose>
        <geometry><box><size>.2 .2 .2</size></box></geometry></collision>
      <collision name="mesh"><geometry><mesh><uri>mesh.dae</uri></mesh></geometry></collision>
    </link></model></sdf>"""
    analytic, mesh = inspect(sdf)
    assert analytic == dict(name="analytic", parent_link="base_link", geometry="box",
                            size_m=(.2, .2, .2), local_xyz_m=(.3, 0, 0))
    assert mesh["geometry"] == "mesh" and mesh["size_m"] is None
    assert mesh["local_xyz_m"] == (0, 0, 0)


@pytest.mark.parametrize("change", [
    None,
    {"geometry": "mesh"},
    {"parent_link": "other_link"},
    {"local_xyz_m": (0, 0, 0)},
])
def test_isaac_comparison_requires_analytic_boxes_at_the_same_offsets_and_parents(change):
    reference = json.loads((ROOT / ISAAC_REFERENCE).read_text())
    colliders = [dict(geometry="box", parent_link="base_link", local_xyz_m=origin)
                 for _, _, origin in reversed(BOXES)]
    assert not compare_isaac(colliders[:-1], reference)["pass"]
    if change:
        colliders[0].update(change)
    assert compare_isaac(colliders, reference)["pass"] is (change is None)
