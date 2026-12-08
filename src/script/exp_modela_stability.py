import argparse
from functools import partial
import os
from pathlib import Path

from common.cli import execute
from common.modela import measure


def local_model():
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    return root / "converted" / "model-a.sdf"


def main():
    parser = argparse.ArgumentParser(description="Run Gazebo physics experiment #94")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--isaac-matched", action="store_true")
    parser.add_argument("--local-model", action="store_true")
    args = parser.parse_args()
    asset = local_model() if args.local_model else None
    if asset is not None and not asset.is_file():
        print("#94: needs local models (converted/model-a.sdf)")
        return 0
    run = partial(measure, isaac_matched=args.isaac_matched, asset=asset)
    return 0 if execute("#94", Path(__file__).stem, run, args.out) else 1


if __name__ == "__main__":
    raise SystemExit(main())
