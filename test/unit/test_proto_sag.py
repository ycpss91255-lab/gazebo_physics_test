from xml.etree import ElementTree as ET

from exp_proto_sag import build_world, local_model, summarize


def test_run_phase_loads_the_conversion_and_pins_the_replay_parameters(monkeypatch, tmp_path):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    path = local_model()
    assert path == tmp_path / "converted" / "proto-sag.sdf"
    path.parent.mkdir()
    path.write_text("""<sdf version="1.9"><model name="lift">
      <link name="base"/><link name="arm"><inertial><mass>10</mass></inertial></link>
      <joint name="drive" type="prismatic"><axis><xyz>0 0 1</xyz></axis></joint>
    </model></sdf>""")
    world = build_world(path)
    assert world.steps == 300
    assert world.dt == 1 / 60
    assert world.real_time_factor == 1
    model, commands = world.drive_scene()
    axis = ET.fromstring(model[0]).find('joint[@name="drive"]/axis')
    assert axis.findtext("xyz") == "0 0 1"
    assert float(axis.findtext("dynamics/spring_stiffness")) == 100000
    assert float(axis.findtext("dynamics/damping")) == 2000
    assert float(axis.findtext("dynamics/spring_reference")) == .3
    assert len(commands) == 1


def test_final_droop_and_final_second_drift():
    rows = [(index, [(pose,)], []) for index, pose in enumerate([.298] * 241 + [.299019] * 59, 1)]
    summary = summarize(rows)
    assert abs(summary["droop_mm"] - .981) < 1e-9
    assert abs(summary["drift_mm"] - 1.019) < 1e-9
