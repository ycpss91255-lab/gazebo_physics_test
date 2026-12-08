from exp_import_fidelity import inspect


def test_import_fidelity_composes_the_fixed_joint_frame():
    result = inspect("""<sdf><model name="fidelity"><link name="base_link"/>
      <joint name="j" type="fixed"><pose relative_to="base_link">0 0 .5 0 0 0</pose>
        <parent>base_link</parent><child>probe_link</child></joint>
      <link name="probe_link"><pose relative_to="j">0 0 0 0 0 0</pose>
        <inertial><mass>7.5</mass><inertia><ixx>.021</ixx><iyy>.034</iyy><izz>.047</izz></inertia></inertial>
        <collision name="box"><pose>.3 -.2 .15 0 0 0</pose></collision>
      </link></model></sdf>""")
    assert result["mass_kg"] == 7.5
    assert result["inertia_diagonal_kg_m2"] == [.021, .034, .047]
    assert result["collider_world_xyz_m"] == [.3, -.2, .65]
