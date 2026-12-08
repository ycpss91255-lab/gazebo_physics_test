import subprocess
import sys
from pathlib import Path

from common.modela import build_world
from exp_modela_stability import local_model


def test_model_a_loads_staged_geometry(monkeypatch, tmp_path):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    asset = tmp_path / "converted" / "model-a.sdf"
    asset.parent.mkdir()
    asset.write_text("""<sdf version="1.9"><world name="converted">
      <model name="forklift"><link name="chassis"><pose>0 0 1 0 0 0</pose></link></model>
      <model name="pallet"><pose>3.5 0 .075 0 0 0</pose>
        <link name="body"><inertial><mass>25</mass></inertial></link></model>
      <model name="ground"><static>true</static><link name="tiles"/></model>
    </world></sdf>""")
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


def test_settling_uses_readback_differences_over_final_thirty_percent(monkeypatch):
    from common.modela import measure
    from common.probe import World

    def run(world):
        joints = [(0,), (0,), (0,)]
        chassis = (0, 0, 0, 1, 0, 0, 0, 0)
        rows = []
        for index in range(world.steps):
            position = min(240, max(0, index - 1799)) * world.dt * .12
            obstacle = (position, 0, 0, 1, 0, 0, 0, 1)
            rows.append((index + 1, joints, [chassis, *([obstacle] * 9)]))
        return rows

    monkeypatch.setattr(World, "run", run)
    _, measurements, _, _ = measure(isaac_matched=True)
    for body in measurements["bodies"]:
        assert abs(body["settle_speed_mps"] - .04) < 1e-12
        assert body["settled"]
