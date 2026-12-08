"""Run the L2.5 push, carry, or visualization."""
import argparse
from functools import partial
from pathlib import Path

from common.cli import execute
from common.interaction import measure

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("push", "carry", "viz"), required=True)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--isaac-matched", action="store_true")
    args = parser.parse_args()
    if args.mode == "viz":
        from common.visual import viz
        experiment = partial(viz, isaac_matched=args.isaac_matched)
    else:
        experiment = partial(measure, args.mode, isaac_matched=args.isaac_matched)
    item = {"push": "D1", "carry": "D2", "viz": "D1-viz"}[args.mode]
    raise SystemExit(0 if execute(item, Path(__file__).stem, experiment, args.out) else 1)
