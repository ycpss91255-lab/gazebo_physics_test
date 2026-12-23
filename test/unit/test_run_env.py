import json
import math
from pathlib import Path
import sys

import pytest

import exp_drive_precision_load as load
from common import cli, schema, visual

ROOT = Path("test/results")
VERSIONS = dict(gz_sim="8.16.0", gz_physics="7.6.0")
KEYS = {"workstation", "location", "ros_discovery_range", "renderer_query", "renderer_used",
        "ros_domain_id", "gz_partition", "ros_automatic_discovery_range", "image", "host",
        "gpu", "renderer", "rendering", "video_requested", "run_environment", "run_env"}


def assert_separate(data):
    if isinstance(data, dict):
        assert not KEYS.intersection(data)
        for value in data.values():
            assert_separate(value)
    elif isinstance(data, list):
        for value in data:
            assert_separate(value)


@pytest.mark.parametrize("path", sorted(ROOT.rglob("*.json")), ids=str)
def test_committed_environment_is_separate(path):
    result = json.loads(path.read_text())
    if isinstance(result, dict):
        if "run_env" in result:
            for key in VERSIONS:
                version = result["run_env"][key]
                assert isinstance(version, str) and version.strip()
                if "engine_version" in result:
                    assert version == result["engine_version"][key]
        assert_separate({key: value for key, value in result.items() if key != "run_env"})


@pytest.mark.parametrize("item", ["A-212-load", "D1-viz"])
def test_driver_environment(item, monkeypatch, tmp_path):
    monkeypatch.setenv("ROS_DOMAIN_ID", "37")
    monkeypatch.setenv("GZ_PARTITION", "trial")
    monkeypatch.setenv("PHYSICS_IMAGE", "sim")
    monkeypatch.setattr(schema, "gazebo_version", lambda: dict(VERSIONS, physics_plugin="dartsim"))
    reference = json.loads((ROOT / f"{item}.json").read_text())
    out = tmp_path / "result.json"
    if item == "A-212-load":
        monkeypatch.setattr(sys, "argv", ["load", "--out", str(out)])
        monkeypatch.setattr(load.World, "run", lambda self: [])
        monkeypatch.setattr(load, "data", lambda samples: reference["measurements"]["points"])
        assert load.main() == 0
    else:
        data = reference["measurements"]

        def measure():
            return visual.viz_result(False, 60, data["frames"], data["frame_checks"], data["gif"], None, False)

        assert cli.execute(item, "exp_l25_dynamic_interaction", measure, out)
    result = json.loads(out.read_text())
    assert_separate(result["params"])
    assert_separate(result["measurements"])
    assert result["run_env"]["ros_domain_id"] == "37"
    assert result["run_env"]["gz_partition"] == "trial"
    assert VERSIONS.items() <= result["run_env"].items()
    assert result["run_env"]["image"] == "sim"
    if item == "D1-viz":
        assert result["run_env"]["video_requested"] is False


def test_teleport_environment(monkeypatch, tmp_path):
    from common import b220_teleport as teleport

    monkeypatch.setenv("PHYSICS_IMAGE", "sim")
    monkeypatch.setattr(teleport, "gazebo_version", lambda: dict(VERSIONS, physics_plugin="dart"))
    monkeypatch.setattr(teleport, "CONFIGURATIONS", {})
    path = tmp_path / "teleport.json"
    teleport.record(path)
    result = json.loads(path.read_text())
    assert VERSIONS.items() <= result["run_env"].items()
    assert result.pop("run_env")["image"] == "sim"
    assert_separate(result)


def test_video_environment(monkeypatch, tmp_path):
    from PIL import ImageFont
    import record_law_videos as videos

    item = "planar-cmd-vel"
    reference = videos.load_reference(item)
    shots = videos.selected_shots(item, reference)
    env = dict(ros_domain_id=42, gz_partition="case")
    actual = dict(reference["cases"][0], run_env=env)
    monkeypatch.setattr(ImageFont, "truetype", lambda *args: None)
    monkeypatch.setattr(videos, "capture", lambda *args: (actual, []))
    monkeypatch.setattr(videos, "encode", lambda *args: None)
    checks, cases = videos.footage(item, shots[:1], tmp_path, tmp_path / "proof.mp4")
    assert cases == {shots[0][0].title: env}
    assert_separate(checks)


def test_video_proof_versions(monkeypatch, tmp_path):
    from common import engine_version
    import record_law_videos as videos

    packages = dict(sim="8.16.0", physics="7.6.0", transport="13.5.0", msgs="10.3.2")
    monkeypatch.setattr(engine_version, "package_version", packages.__getitem__)

    def capture(item, reference, temp, movie):
        movie.touch()
        return {}

    probe = dict(format=dict(duration="1"), streams=[dict(codec_name="h264", avg_frame_rate="60", nb_frames="60")])
    monkeypatch.setattr(videos, "visual_footage", capture)
    monkeypatch.setattr(videos.subprocess, "check_output", lambda *args, **kwargs: json.dumps(probe))
    monkeypatch.setattr(videos.subprocess, "run", lambda *args, **kwargs: None)
    videos.record_item("D1-viz", tmp_path)
    proof = json.loads((tmp_path / "D1-viz.json").read_text())
    for name, version in packages.items():
        assert proof["run_env"][f"gz_{name}"] == version


@pytest.mark.parametrize("cart,speed,status", [(0, 0, 0), (0.1, 0, 1), (0, 2, 1)])
def test_cartpole_lane_environment(monkeypatch, tmp_path, cart, speed, status):
    import exp_cartpole_engine_pair as cartpole

    path = tmp_path / "cartpole.json"
    monkeypatch.setattr(sys, "argv", ["cartpole", "--out", str(path)])
    monkeypatch.setattr(cartpole, "gazebo_version", lambda: dict(VERSIONS, physics_plugin="dartsim"))
    monkeypatch.setattr(cartpole, "load_model", lambda: cartpole.ET.Element("sdf"))
    monkeypatch.setattr(cartpole, "mass_properties", lambda scene: (8, 1, 0.3, 0.05))
    observed = {}
    for key in ("ROS_DOMAIN_ID", "GZ_PARTITION", "ROS_AUTOMATIC_DISCOVERY_RANGE"):
        monkeypatch.setenv(key, "parent")

    def simulate(world):
        engine = cartpole.LANES[len(observed)][0]
        observed[engine] = dict(ros_domain_id=int(cartpole.os.environ["ROS_DOMAIN_ID"]),
                                gz_partition=world.partition)
        return [(1, ((cart, speed), (math.pi - 2 * cartpole.INITIAL_RAD, 0)), [])]

    monkeypatch.setattr(cartpole.World, "run", simulate)
    assert cartpole.main() == status
    result = json.loads(path.read_text())
    env = result.pop("run_env")
    assert_separate(result)
    assert VERSIONS.items() <= env.items()
    assert env["lanes"] == observed
    assert result["isaac_trace_cart_and_energy"] == "Isaac data pending (paused)"
    assert env["ros_automatic_discovery_range"] == "LOCALHOST"
    for key in ("ros_domain_id", "gz_partition"):
        assert key not in env
        assert len({lane[key] for lane in observed.values()}) == 2


def test_native_gazebo_versions(monkeypatch, request):
    from common import engine_version

    engine_version.package_version.cache_clear()
    request.addfinalizer(engine_version.package_version.cache_clear)
    packages = {"libgz-sim8": "8.16.0", "libgz-physics7": "7.9.0",
                "libgz-transport13": "13.7.1", "libgz-msgs10": "10.4.0"}

    def query(command, **kwargs):
        return packages.get(command[-1], "8.11.0") + "-1~noble\n"

    monkeypatch.setattr(engine_version.subprocess, "check_output", query)
    assert engine_version.gazebo_version()["gz_sim"] == "8.16.0"
    assert engine_version.gazebo_version()["gz_physics"] == "7.9.0"
    assert engine_version.messaging_versions() == dict(gz_transport="13.7.1", gz_msgs="10.4.0")
