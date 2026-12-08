import sys
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from common.probe import World, profile


def test_headless_world_configures_local_probe_and_explicit_time_step(tmp_path):
    world = World(0.001, 2)
    world.write(tmp_path)
    root = ElementTree.parse(tmp_path / "world.sdf")
    assert root.findtext(".//gravity") == "0 0 -9.81"
    assert root.findtext(".//max_step_size") == "0.001"
    assert root.findtext(".//plugin/spec") == str(tmp_path / "spec.json")


def test_motion_profiles_keep_explicit_units():
    assert profile(0, speed=0.5, start=1, duration=5) == {
        "offset": 0, "speed": 0.5, "start": 1, "duration": 5
    }


def test_drive_fixtures_are_in_isolated_lanes(tmp_path):
    from common.drive import fixture

    world = World(0.001, 2)
    for index in range(2):
        fixture(world, f"arm_{index}", 800, 40, profile(0), angular=True)
    root = ElementTree.parse(world.write(tmp_path))
    origins = [list(map(float, pose.text.split()))[:3] for pose in root.findall(".//model/pose")]
    assert origins == [[0, 0, 0], [0, 4, 0]]


def test_velocity_carrier_resets_free_link_pose_and_velocity():
    from common.l2 import carrier, linear
    from common.probe import box

    world = World(0.001, 2)
    carrier(world, "plate", box("2 0.6 0.2"), (0, 4, 0.6),
            linear(0.4, 1, 1), "velocity", "payload")
    model = ElementTree.fromstring(world.models[0])
    assert model.findtext("static") == "false"
    assert float(model.findtext(".//mass")) == 1e6
    assert float(model.findtext(".//izz")) == 1e5
    assert not world.joints
    assert world.bodies[0]["mode"] == "overwrite"
    assert world.bodies[0]["motion"][1]["offset"] == 4


def test_headless_world_accepts_a_recording_timeout(monkeypatch):
    from pathlib import Path

    def run(command, *, env, check, timeout):
        assert timeout == 900
        Path(command[-1]).with_name("samples").write_text("[1, [], []]\n")

    monkeypatch.setattr("common.probe.subprocess.run", run)
    world = World(.001, .001)
    assert world.run(headless_rendering=True, timeout=900) == [[1, [], []]]
