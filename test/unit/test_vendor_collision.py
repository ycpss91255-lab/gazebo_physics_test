from exp_vendor_collision import inspect


def test_vendor_collision_counts_visual_meshes_once_and_distinguishes_shape_types(tmp_path):
    mesh = tmp_path / "example.obj"
    mesh.write_text("v -.5 -1 0\nv .5 0 2\nv 0 1 0\nf 1 2 3\n")
    asset = tmp_path / "model.sdf"
    asset.write_text("""<sdf><model name="synthetic"><link name="body">
        <visual name="mesh"><geometry><mesh><uri>example.obj</uri></mesh></geometry></visual>
        <collision name="mesh"><geometry><mesh><uri>example.obj</uri></mesh></geometry></collision>
        <collision name="bound"><geometry><box><size>1 2 2</size></box></geometry></collision>
    </link></model></sdf>""")
    assert inspect(asset) == dict(asset="synthetic", mesh_count=1, total_triangles=1,
                                  collider_count=2, collider_types=["mesh", "box"],
                                  world_size_m=[1, 2, 2])


def test_bounds_exclude_visuals_outside_the_vendor_model(tmp_path):
    (tmp_path / "part.obj").write_text("v 0 0 0\nv 1 1 1\nf 1 2 1\n")
    (tmp_path / "ground.obj").write_text("v -25 -25 0\nv 25 25 0\nf 1 2 1\n")
    asset = tmp_path / "model.sdf"
    asset.write_text("""<sdf><model name="synthetic">
      <link name="body"><visual name="part"><geometry><mesh><uri>part.obj</uri></mesh></geometry></visual></link>
      <link name="stage"><visual name="ground"><geometry><mesh><uri>ground.obj</uri></mesh></geometry></visual></link>
    </model></sdf>""")
    recorded = inspect(asset)
    assert recorded["mesh_count"] == 2
    assert recorded["world_size_m"] == [1, 1, 1]


def test_bounds_compare_every_axis_to_isaac_at_half_a_tenth_of_a_millimeter():
    from exp_vendor_collision import bounds_match

    assert bounds_match([1.2132349, 0.8022985, 0.1425057], [1.2132, 0.8023, 0.1425])
    assert not bounds_match([1.2132, 0.8023, 0.14256], [1.2132, 0.8023, 0.1425])


def test_collider_kinds_compare_runtime_shape_multiplicity():
    from exp_vendor_collision import collider_kinds_match

    isaac = [
        dict(type="Mesh", approximation="boundingCube"),
        dict(type="Mesh", approximation="convexDecomposition"),
        dict(type="Cube", approximation=None),
        dict(type="Plane", approximation=None),
    ]
    entities = [["stage", "floor", "plane"], ["body", "wood", "mesh"],
                ["body", "bound", "box"], ["body", "load", "box"]]
    assert collider_kinds_match(isaac, entities)
    assert not collider_kinds_match(isaac, entities[:-1] + [["body", "load", "mesh"]])
    assert not collider_kinds_match(isaac, None)
    assert collider_kinds_match([], [])
