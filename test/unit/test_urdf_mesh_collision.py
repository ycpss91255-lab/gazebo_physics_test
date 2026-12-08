from xml.etree import ElementTree as ET

from exp_urdf_mesh_collision import make_urdf, read_import


def test_urdf_uses_the_same_asset_for_visual_and_collision(tmp_path):
    path = tmp_path / "local pallet.obj"
    root = ET.fromstring(make_urdf(path))
    assert root.find("link/inertial/mass").attrib["value"] == "25.0"
    assert root.find("link/visual/geometry/mesh").attrib["filename"] == path.as_uri()
    assert root.find("link/collision/geometry/mesh").attrib["filename"] == path.as_uri()


def test_import_inspection_records_the_mesh_and_pins_the_static_control():
    model, shapes = read_import("""<sdf><model name="pallet_mesh"><link name="base_link">
        <collision name="mesh"><geometry><mesh><uri>file:///local.obj</uri></mesh></geometry></collision>
    </link></model></sdf>""")
    assert model.findtext("static") == "true"
    assert shapes == [{"geometry": "mesh", "optimization": None}]


def test_entry_grid_counts_misses_and_hits_at_the_archived_threshold():
    from common.pallet_rays import OPEN_X, YS, ZS, summarize

    hits = [-0.605] * (len(YS) * len(ZS))
    hits[0:3] = [None, OPEN_X, OPEN_X - 0.001]
    result = summarize(hits)
    assert result["open_cells"] == 2
    assert result["map_top_to_bottom"] == ["..###############"] + ["#################"] * 12
