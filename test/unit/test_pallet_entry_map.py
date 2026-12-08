import pytest

from common.pallet_rays import YS, ZS, summarize


def test_archived_grid_distinguishes_face_hits_deep_hits_and_misses():
    hits = [None] * (len(YS) * len(ZS))
    hits[:3] = [-.605, -.405, -.406]
    result = summarize(hits)
    assert result["map_top_to_bottom"][0].startswith("#.#")
    assert result["grid_hit_x_m"][0][:3] == [-.605, -.405, -.406]
    assert result["open_cells"] == len(hits) - 2


def test_entry_map_rejects_missing_physics_query_results():
    with pytest.raises(ValueError, match="221"):
        summarize([])


def test_entry_query_selects_a_ray_capable_collision_detector(tmp_path):
    from xml.etree import ElementTree as ET

    from common.pallet_rays import Survey

    model = ET.fromstring('<model name="synthetic"><link name="body"/></model>')
    world = Survey(model, tmp_path).write(tmp_path)
    assert ET.parse(world).findtext("world/physics/dart/collision_detector") == "bullet"
