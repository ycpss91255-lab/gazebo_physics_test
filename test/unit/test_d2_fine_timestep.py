import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "script"))

from exp_d2_fine_timestep import REFERENCE, build_case
from common import interaction
from common.l2 import target


def test_replay_matches_archived_fine_timestep_protocol():
    for point in REFERENCE["points"]:
        world, command, lanes = build_case(point["stiffness"])
        assert world.dt == REFERENCE["physics_dt"]
        assert world.steps == sum(REFERENCE[key] for key in (
            "warmup_steps", "move_steps", "settle_steps"))
        assert abs(target(command, interaction.WARMUP + 5) - REFERENCE["total_travel_m"]) < 1e-6
        assert lanes == [("FF", True, 0)]
        joint = world.drive_scene()[1][0]
        assert joint["mode"] == "spring_target"
        assert joint["feed_forward"] == REFERENCE["feedforward"]
        assert joint["d"] == point["damping_critical"]


def test_highest_stiffness_has_finite_tracking_prediction():
    stiffness = REFERENCE["stiffness_sweep"][-1]
    world, _, lanes = build_case(stiffness)
    body = (0, 0, .8)
    samples = [(step, [(0,)], [body, body]) for step in range(1, world.steps + 1)]
    points = interaction.carry_points(samples, [0] * world.steps, lanes, stiffness, world.dt, True,
                                      subdivide_reference=True)
    assert 0 < points[0]["carrier"]["err_ref_max_mm"] < .001
