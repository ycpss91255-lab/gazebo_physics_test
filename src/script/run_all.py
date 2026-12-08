"""Run Gazebo experiments and write their result recordings."""
import argparse
from functools import partial
from pathlib import Path

from common import attachments, drive, interaction, kinematic, modela, visual
from common.cli import execute

EXPERIMENTS = (
    ("P0", "probe_velocity_semantics", kinematic.p0),
    ("A-212", "exp_l25_sag_sweep", drive.a212),
    ("A-227", "exp_multijoint_sag", drive.a227),
    ("A-216", "exp_traj_tracking", drive.a216),
    ("A-219", "exp_drive_limits", drive.a219),
    ("A-189", "exp_revolute_gain_scaling", drive.a189),
    ("B-215", "exp_l2_kinematic_substitution", kinematic.b215),
    ("B-218", "exp_l2_carry_speed_limit", kinematic.b218),
    ("B-220", "exp_l2_push_dynamic", kinematic.b220),
    ("C-221", "exp_l2_loop_joint_boundary", attachments.weld),
    ("C-229", "exp_l2_base_carries_arm", attachments.arm),
    ("D1", "exp_l25_dynamic_interaction", partial(interaction.measure, "push")),
    ("D2", "exp_l25_dynamic_interaction", partial(interaction.measure, "carry")),
    ("D1-viz", "exp_l25_dynamic_interaction", visual.viz),
    ("#209", "exp_visual_metric_acceptance", visual.visual_metric),
    ("#94", "exp_modela_stability", modela.measure),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--item", action="append", choices=[item for item, _, _ in EXPERIMENTS])
    parser.add_argument("--isaac-matched", action="store_true")
    args = parser.parse_args()
    matched = args.isaac_matched
    if matched and args.item and "P0" in args.item:
        parser.error("P0 has no Isaac recording")
    out = args.out_dir or Path("test/results/isaac-matched" if matched else "test/results")
    results = []
    for item, driver, measure in EXPERIMENTS:
        if (args.item and item not in args.item) or (matched and item == "P0"):
            continue
        experiment = partial(measure, isaac_matched=True) if matched else measure
        results.append(execute(item, driver, experiment, out / f"{item.lstrip('#')}.json"))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
