"""Run the L2.5 push, carry, or visualization."""
import argparse
from functools import partial
from pathlib import Path

from common.cli import execute
from common.interaction import measure
from common.probe import MATCHED_DRIVES

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("push", "carry", "viz"), required=True)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--isaac-matched", action="store_true")
    parser.add_argument("--matched-drive", choices=MATCHED_DRIVES)
    parser.add_argument("--no-video", action="store_true", help="Skip the D1-viz MP4")
    args = parser.parse_args()
    if args.matched_drive and (not args.isaac_matched or args.mode == "viz"):
        parser.error("--matched-drive requires --isaac-matched with push or carry")
    if args.no_video and args.mode != "viz":
        parser.error("--no-video requires --mode viz")
    if args.mode == "viz":
        from common.visual import viz
        experiment = partial(viz, isaac_matched=args.isaac_matched, video=not args.no_video)
    else:
        experiment = partial(measure, args.mode, isaac_matched=args.isaac_matched,
                             matched_drive=args.matched_drive, trace_output=args.out)
    item = {"push": "D1", "carry": "D2", "viz": "D1-viz"}[args.mode]
    raise SystemExit(0 if execute(item, Path(__file__).stem, experiment, args.out, matched_drive=args.matched_drive) else 1)
