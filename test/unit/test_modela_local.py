import subprocess
import sys
from pathlib import Path

from common.modela import build_world
from exp_modela_stability import local_model


def fixture(monkeypatch, tmp_path):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    asset = tmp_path / "tmp" / "gazebo_physics_test-83" / "model-a.sdf"
    asset.parent.mkdir(parents=True)
    asset.write_text("""<sdf version="1.9"><world name="converted">
      <model name="forklift"><link name="chassis"><pose>0 0 1 0 0 0</pose></link></model>
      <model name="pallet"><pose>3.5 0 .075 0 0 0</pose>
        <link name="body"><inertial><mass>25</mass></inertial></link></model>
      <model name="ground"><static>true</static><link name="tiles"/></model>
    </world></sdf>""")
    return asset


def test_model_a_loads_staged_geometry(monkeypatch, tmp_path):
    asset = fixture(monkeypatch, tmp_path)
    assert local_model() == asset
    world, _, mass = build_world(True, asset)
    assert world.dt == 1 / 60
    assert mass == 25
    assert any('<joint name="chassis_mount"' in model for model in world.models)
    assert any('<pose>0 0 1 0 0 0</pose>' in model for model in world.models)
    assert any('<link name="tiles"' in model for model in world.models)
    assert not any('fork_left_mount' in model for model in world.models)


def test_model_a_skip_message_when_local_geometry_is_absent(monkeypatch, tmp_path):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    output = tmp_path / "result.json"
    result = subprocess.run(
        [sys.executable, "src/script/exp_modela_stability.py", "--local-model", "--out", str(output)],
        capture_output=True, text=True, check=True,
    )
    assert "needs local models" in result.stdout
    assert not output.exists()


def test_cube_tracking_rotates_the_rest_offset_and_measures_each_body():
    import math
    from common.modela import cube_tracking

    yaw = math.pi / 2
    expected = (4, 6, .5, math.cos(yaw / 2), 0, 0, math.sin(yaw / 2))
    rows = [(1, [], [expected]), (2, [], [(4.002, *expected[1:])])]
    targets = [None, (4, 5, yaw), (4, 5, yaw)]
    result = cube_tracking(rows, targets, [("chassis", (1, 0, .5))])[0]
    assert result["cube"] == "chassis"
    assert abs(result["max_pos_track_err_m"] - .002) < 1e-9
    assert abs(result["mean_pos_track_err_m"] - .001) < 1e-9
    assert result["max_ang_track_err_deg"] < 1e-9
    assert not result["tracks_exact"]


def test_settling_uses_readback_differences_over_final_thirty_percent(monkeypatch, tmp_path):
    from common.modela import measure
    from common.probe import World

    def run(world):
        joints = [(0,), (0,), (0,)]
        chassis = (0, 0, 0, 1, 0, 0, 0, 0)
        rows = []
        for index in range(world.steps):
            position = min(240, max(0, index - 1799)) * world.dt * .12
            obstacle = (position, 0, 0, 1, 0, 0, 0, 1)
            rows.append((index + 1, joints, [chassis, *([obstacle] * 9), chassis]))
        return rows

    monkeypatch.setattr(World, "run", run)
    _, measurements, _, differences = measure(isaac_matched=True, asset=fixture(monkeypatch, tmp_path))
    for body in measurements["bodies"]:
        assert abs(body["settle_speed_mps"] - .04) < 1e-12
        assert body["settled"]
    assert measurements["isaac_reference"]["version"] == "6.2.0"
    assert measurements["isaac_reference"]["bodies"]["light_a"]["displacement_m"] == .3649740805141951
    assert differences
    assert measurements["drop_b_contact"]["final_penetration_m"] == .15
    assert measurements["drop_b_contact"]["penetrating_at_end"]
    assert differences[-1]["body"] == "drop_b"
    assert differences[0]["displacement_delta_m"] == measurements["bodies"][0]["displacement_m"] - .3649740805141951
    assert differences[5]["final_z_delta_m"] == -.1499999314546585
    assert "displacement_delta_m" not in differences[5]
    assert "run_environment" not in measurements


def test_primitive_settling_uses_probe_velocity_over_last_eight_seconds(monkeypatch):
    from common.modela import measure
    from common.probe import World

    def run(world):
        joints = [(0,), (0,), (0,)]
        def row(speed):
            return [(0, 0, 0, 1, 0, 0, 0, speed)] * 10
        early, late = row(1), row(.0003)
        return [(i + 1, joints, late if i >= world.steps - round(8/world.dt) else early)
                for i in range(world.steps)]

    monkeypatch.setattr(World, "run", run)
    for matched in (False, True):
        params, measurements, _, _ = measure(isaac_matched=matched)
        assert "fixture" not in params
        assert measurements["bodies"][0]["settle_speed_mps"] == .0003


def test_converted_clutter_uses_box_inertia(monkeypatch, tmp_path):
    import xml.etree.ElementTree as ET
    import pytest

    world, _, _ = build_world(True, fixture(monkeypatch, tmp_path))
    models = {model.get("name"): model for model in map(ET.fromstring, world.models)}
    for name, expected in (
        ("baffle_wall", (11.225, 1.28125, 10.05625)),
        ("heavy_backstop", (30.5 / 12, 30.5 / 12, 25 / 12)),
    ):
        inertia = models[name].find("link/inertial/inertia")
        assert tuple(float(inertia.findtext(axis)) for axis in ("ixx", "iyy", "izz")) == pytest.approx(expected)


def test_only_converted_model_uses_blocking_server(monkeypatch, tmp_path):
    monkeypatch.setenv("PHYSICS_PROBE_BUILD", str(tmp_path))
    commands = []

    def capture(command, **kwargs):
        commands.append(command[:-1])
        Path(command[-1]).with_name("samples").write_text("[]\n")

    monkeypatch.setattr(subprocess, "run", capture)
    for asset in (fixture(monkeypatch, tmp_path), None):
        world, _, _ = build_world(True, asset)
        world.steps = 1
        world.run()
    assert commands == [
        [str(tmp_path / "physics_server"), "1"],
        ["gz", "sim", "-s", "-r", "--iterations", "1"],
    ]


def test_local_repeatability_reports_observed_trials():
    import json

    result = json.loads(Path("test/results/issue-83/94-local.json").read_text())
    measurements = result["measurements"]
    differences = result["expected_engine_differences"]
    for prefix in ("", "cli_"):
        sample = measurements[prefix + "repeatability"]
        n = sample["run_count"]
        assert n >= 30
        deltas = differences[-1]["cli_observed_deltas"] if prefix else differences
        assert len(sample["trace_sha256"]) == n
        assert sample["distinct_trajectories"] == len(set(sample["trace_sha256"]))
        trials = result["run_env"][prefix + "trials"]
        assert len({trial["gz_partition"] for trial in trials}) == n
        for delta in deltas[:9]:
            name = delta["body"]
            body = sample["bodies"][name]
            reference = measurements["isaac_reference"]["bodies"][name]
            for metric, unit in (("displacement", "m"), ("settle_speed", "mps"), ("final_z", "m")):
                if metric == "final_z" and "final_z_range_m" not in body:
                    continue
                values = body[f"{metric}_by_trial_{unit}"]
                assert len(values) == n
                observed = [min(values), max(values)]
                assert body[f"{metric}_range_{unit}"] == observed
                if metric == "displacement" and "final_z_range_m" in body:
                    continue
                key = "settle_mean_speed_mps" if metric == "settle_speed" else f"{metric}_{unit}"
                assert delta[f"{metric}_delta_range_{unit}"] == [v - reference[key] for v in observed]


def test_repeat_both_launchers(monkeypatch, tmp_path):
    import hashlib
    import json
    from common.probe import World
    import exp_modela_stability as experiment

    fixture(monkeypatch, tmp_path)
    monkeypatch.setenv("ROS_DOMAIN_ID", "72")
    launches = []
    hashes = []

    def run(world, env):
        launches.append((world.direct_server, env["ROS_DOMAIN_ID"], world.partition))
        chassis = (0, 0, 0, 1, 0, 0, 0, 0)
        rows = [(i, [(0,), (0,), (0,)], [chassis] * 11) for i in range(1, world.steps + 1)]
        rows[-1][2][1] = (len(launches), *chassis[1:])
        hashes.append(hashlib.sha256(json.dumps(rows).encode()).hexdigest())
        return rows

    monkeypatch.setattr(World, "run", run)
    env = {}
    _, m, _, differences = experiment.repeat(local_model(), env, 2, 2, 1)
    assert [x[0] for x in launches] == [True, True, False, False, True]
    assert [x[1] for x in launches] == ["72", "74", "75", "76", "77"]
    assert len({x[2] for x in launches}) == 5
    assert env["direct_control_trials"][0]["gz_partition"] == launches[-1][2]
    assert m["repeatability"]["trace_sha256"] == hashes[:2]
    assert m["cli_repeatability"]["trace_sha256"] == hashes[2:4]
    assert m["repeatability"]["distinct_trajectories"] == 2
    assert differences[-1]["displacement_ranges_m"]["light_a"] == [1, 2]
    assert differences[-1]["cli_displacement_ranges_m"]["light_a"] == [3, 4]
    assert "Gazebo is not deterministic in this scene" in differences[-1]["description"]


def test_allocator_control_records_environment(monkeypatch, tmp_path):
    import exp_modela_stability as experiment

    fixture(monkeypatch, tmp_path)
    monkeypatch.setenv("MALLOC_ARENA_MAX", "1")
    monkeypatch.setattr(sys, "argv", ["modela", "--local-model", "--isaac-matched",
                                     "--trials", "2", "--out", str(tmp_path / "report.json")])
    captured = {}

    def execute(*args, run_env):
        captured.update(run_env)
        return True

    monkeypatch.setattr(experiment, "execute", execute)
    assert experiment.main() == 0
    assert captured["malloc_arena_max"] == "1"


def test_model_a_preserves_schema_environment(monkeypatch, tmp_path):
    import json
    import exp_modela_stability as experiment
    from common import schema

    fixture(monkeypatch, tmp_path)
    path = tmp_path / "report.json"
    versions = dict(gz_sim="8.11.0", gz_physics="7.6.0")
    monkeypatch.setattr(schema, "gazebo_version", lambda: versions)
    monkeypatch.setenv("PHYSICS_IMAGE", "sim")
    monkeypatch.setenv("ROS_DOMAIN_ID", "37")
    monkeypatch.setenv("GZ_PARTITION", "model-a-test")
    monkeypatch.setenv("ROS_AUTOMATIC_DISCOVERY_RANGE", "LOCALHOST")
    monkeypatch.setattr(sys, "argv", ["modela", "--local-model", "--isaac-matched", "--out", str(path)])
    monkeypatch.setattr(experiment, "measure", lambda **kwargs: (dict(isaac_matched=True), {}, [], []))
    assert experiment.main() == 0
    report = json.loads(path.read_text())
    assert "image" not in report
    assert schema.run_env(versions).items() <= report["run_env"].items()


def test_registration_controls_and_camera_evidence():
    from collections import Counter
    import json

    root = Path("test/results/issue-83")
    result = json.loads((root / "94-local.json").read_text())
    default = json.loads((root / "94-local-default.json").read_text())
    env = result["run_env"]
    controls = result["measurements"]["collision_registration"]
    records = []
    for batch in (env, default["run_env"]):
        for key in ("trials", "cli_trials", "direct_control_trials"):
            records.extend(batch[key])
    for mode in ("asc", "rev", "native"):
        assert env[mode]["malloc_arena_max"] == env["malloc_arena_max"] == "1"
        for launcher, key in (("blocking", "trials"), ("cli", "cli_trials")):
            sample = controls[mode][launcher]
            records.extend(env[mode][key])
            n = len(env[mode][key])
            assert n == sample["run_count"] == len(sample["trace_sha256"])
            assert n >= 10
            assert Counter(sample["trace_sha256"]) == sample["trace_counts"]
            assert len(sample["registration_order_by_trial"]) == n
            for order in sample["registration_order_by_trial"]:
                assert len(order) == len(set(order)) == 11
                if mode != "native":
                    assert order == sorted(order, reverse=mode == "rev")
    video = env["video"]
    records.append(video)
    domains = {int(record["ros_domain_id"]) for record in records}
    assert len(domains) == len(records) == len({record["gz_partition"] for record in records})
    assert domains <= set(range(1, 233)) - {73}
    frames = json.loads(Path(video["manifest"]).read_text())["frames"]
    assert len(frames) == int(video["ffprobe"]["nb_read_frames"]) == result["params"]["steps"]
    assert len({frame["sha256"] for frame in frames}) == video["distinct_rgb24_sha256"]
    for step, frame in enumerate(frames, 1):
        assert step == frame["frame"] == frame["step"]
        assert abs(frame["sim_time_ns"] / 1e9 - step * result["params"]["dt_s"]) < step * 1e-9
