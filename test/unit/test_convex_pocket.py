from xml.etree import ElementTree

from exp_convex_pocket import build_world, summarize


def test_pocket_uses_identical_drops_and_both_decomposition_budgets(tmp_path):
    world = build_world(tmp_path)
    world_xml = world.write(tmp_path).read_text()
    assert '<sdf version="1.11">' in world_xml
    pockets = ElementTree.fromstring(world_xml).findall(".//model/link/collision[@name='pocket']/..")
    assert len(pockets) == 3
    for pocket in pockets:
        names = [child.attrib["name"] for child in pocket if child.tag in {"collision", "visual"}]
        assert len(names) == len(set(names))
    assert world_xml.count('<mesh optimization="convex_hull">') == 1
    assert world_xml.count('<mesh optimization="convex_decomposition">') == 2
    assert world_xml.count("<voxel_resolution>500000</voxel_resolution>") == 2
    assert "<max_convex_hulls>8</max_convex_hulls>" in world_xml
    assert "<max_convex_hulls>64</max_convex_hulls>" in world_xml
    assert (tmp_path / "pocket.obj").is_file()
    assert world.steps == 210 and world.dt == 1 / 60
    assert len(world.bodies) == 3
    assert all(f" 1.1 0 0 0</pose>" in model for model in world.models if 'name="probe_' in model)


def test_pocket_entry_uses_center_height_against_the_archived_threshold():
    points = summarize([(210, [], [[0, 0, .75], [0, 0, .45], [0, 0, .4625]])])
    assert [point["entered_pocket"] for point in points] == [False, True, True]
    assert [point["predicted_center_z_m"] for point in points] == [.75, .45, .45]


def test_obj_exports_normals_referenced_by_each_collision_face(tmp_path):
    from exp_convex_pocket import write_obj

    mesh = tmp_path / "triangle.obj"
    write_obj(mesh, [(0, 0, 0), (1, 0, 0), (0, 1, 0)], [(0, 1, 2)])
    assert "vn 0.0 0.0 1.0" in mesh.read_text()
    assert "f 1//1 2//1 3//1" in mesh.read_text()


def test_fine_step_control_preserves_total_simulated_time(tmp_path):
    world = build_world(tmp_path, dt=.001)
    assert world.dt == .001
    assert world.steps == 3500
