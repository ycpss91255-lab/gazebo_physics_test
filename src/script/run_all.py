"""Run each round-one experiment and write the result index."""

import argparse
from pathlib import Path

from common import drive, kinematic
from common.cli import execute

EXPERIMENTS = (
    ("P0", "probe_velocity_semantics", kinematic.p0),
    ("A-212", "exp_l25_sag_sweep", drive.a212),
    ("A-227", "exp_multijoint_sag", drive.a227),
    ("A-189", "exp_revolute_gain_scaling", drive.a189),
    ("A-216", "exp_traj_tracking", drive.a216),
    ("A-219", "exp_drive_limits", drive.a219),
    ("B-215", "exp_l2_kinematic_substitution", kinematic.b215),
    ("B-220", "exp_l2_push_dynamic", kinematic.b220),
    ("B-218", "exp_l2_carry_speed_limit", kinematic.b218),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("test/results"))
    parser.add_argument("--item", action="append", choices=[item for item, _, _ in EXPERIMENTS])
    args = parser.parse_args()
    results = []
    for item, driver, measure in EXPERIMENTS:
        if not args.item or item in args.item:
            results.append(execute(item, driver, measure, args.out_dir / f"{item}.json"))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
