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


def test_height_terms_sum_to_measured_gap_with_tilt_and_oblique_contact():
    import math
    import exp_convex_pocket as pocket

    floor = [[-1, -1, .306], [1, -1, .306], [0, 1, .306]]
    wall = [[.21, -1, .6], [.5, -1, .6], [.21, 1, .6]]
    angle = .1
    pose = [0, 0, .44, math.cos(angle / 2), math.sin(angle / 2), 0, 0]
    result = pocket.height_breakdown([floor, wall], pose, [[.002, -.5], [.003, 1]], .45)
    terms = result["terms_mm"]
    assert math.isclose(result["level_top_mm"], 306)
    assert math.isclose(result["tilt_deg"], math.degrees(angle))
    assert math.isclose(terms["geometry"], 6)
    assert math.isclose(terms["pose"], 200 * math.sin(angle) + 150 * (math.cos(angle) - 1))
    assert terms["contact"] == -4
    assert math.isclose(sum(terms.values()), 1000 * (.44 - .45))


def test_support_clips_sloped_triangle_at_probe_edge():
    from exp_convex_pocket import support

    triangle = [[-.5, -1, 0], [.5, 0, 1], [-.5, 1, 0]]
    assert abs(support([triangle], [0, 0, 0, 1, 0, 0, 0]) - .8) < 1e-10


def test_measure_uses_first_mesh_and_last_contacts(monkeypatch):
    import exp_convex_pocket as pocket

    def run(world):
        assert [body.get("partner") for body in world.bodies] == ["pocket_" + lane[0] for lane in pocket.LANES]
        triangle = [[-1, -1, .3], [1, -1, .3], [0, 1, .3]]
        start = [0, 0, 1.1, 1, 0, 0, 0, 0, 0, 0, 0, 0, [], [triangle]]
        end = [0, 0, .44, 1, 0, 0, 0, 0, 1, 0, -.002, 10, [[.008, 1]]]
        return [(1, [], [start] * 3), (210, [], [end] * 3)]

    monkeypatch.setattr(pocket.World, "run", run)
    lane = pocket.measure()[1]
    assert lane["height_breakdown"]["final_vz_mm_s"] == -2
    assert abs(lane["height_breakdown"]["terms_mm"]["residual"] + 2) < 1e-9
    assert abs(lane["isaac_gap_mm"] - 12.5) < 1e-9
    assert lane["isaac_terms_mm"] == "Isaac data pending (paused)"
