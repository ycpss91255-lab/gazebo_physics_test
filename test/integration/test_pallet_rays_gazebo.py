from xml.etree import ElementTree as ET

from common.pallet_rays import measure


def test_solid_box_occludes_entry_grid(tmp_path):
    model = ET.fromstring(
        '<model name="solid"><static>true</static><link name="body">'
        '<collision name="box"><geometry><box><size>1 1 1</size></box></geometry></collision>'
        '</link></model>'
    )
    assert measure(model, tmp_path)["open_cells"] == 0
