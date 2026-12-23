import argparse
from datetime import datetime, timezone
from functools import partial
import os
from pathlib import Path
from uuid import uuid4

from common.cli import execute
from common.modela import measure


def local_model():
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    return root / "tmp" / "gazebo_physics_test-83" / "model-a.sdf"


def summarize(trials, differences, launch):
    hashes = [trial["trace_sha256"] for trial in trials]
    bounds = [trial["max_abs_coord_m"] for trial in trials]
    bodies = {}
    for i, body in enumerate(trials[0]["bodies"]):
        name = body["name"]
        reference = trials[0]["isaac_reference"]["bodies"][name]
        metrics = [("displacement", "m"), ("settle_speed", "mps")]
        if body["role"] == "drop":
            metrics.append(("final_z", "m"))
        entry = bodies[name] = {}
        for metric, unit in metrics:
            key = f"{metric}_{unit}"
            values = [trial["bodies"][i][key] for trial in trials]
            span = [min(values), max(values)]
            entry[f"{metric}_by_trial_{unit}"] = values
            entry[f"{metric}_range_{unit}"] = span
            if body["role"] == "drop" and metric == "displacement":
                continue
            target = reference["settle_mean_speed_mps" if metric == "settle_speed" else key]
            differences[i][f"{metric}_delta_range_{unit}"] = [v - target for v in span]
    return dict(launch=launch, run_count=len(trials), distinct_trajectories=len(set(hashes)),
                trace_sha256=hashes, trace_encoding="Python json.dumps of the full parsed probe rows, UTF-8",
                max_abs_coord_range_m=[min(bounds), max(bounds)], bodies=bodies,
                stable_count=sum(t["stable"] for t in trials))


def repeat(asset, run_env, trials, cli_trials, direct_control_trials):
    first = int(os.getenv("ROS_DOMAIN_ID", "1"))
    available = [domain for domain in range(max(first, 1), 233) if domain != 73]
    if first < 1 or trials + cli_trials + direct_control_trials > len(available):
        raise ValueError("Select enough ROS domains in 1..232 excluding 73")
    domains = iter(available)
    run_env["ros_automatic_discovery_range"] = "LOCALHOST"

    def series(key, count, stock_cli=False):
        records = run_env[key] = []
        samples = []
        timestamps = []
        for i in range(count):
            domain = str(next(domains))
            partition = f"model-a-{uuid4().hex}"
            env = dict(os.environ, ROS_DOMAIN_ID=domain, ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
                       GZ_PARTITION=partition)
            params, sample, _, deltas = measure(True, asset, stock_cli=stock_cli, env=env)
            if i == 0:
                differences = deltas
            records.append(dict(ros_domain_id=domain, gz_partition=partition))
            timestamps.append(datetime.now(timezone.utc).isoformat())
            samples.append(sample)
            print(key, i + 1, sample["trace_sha256"], flush=True)
        launch = "gz sim -s -r --iterations" if stock_cli else "physics_server"
        report = summarize(samples, differences, launch)
        report["timestamps_utc"] = timestamps
        return params, samples[0], differences, report

    params, m, differences, server = series("trials", trials)
    run_env.update(run_env["trials"][0])
    server.update(representative_trial=1, prediction="The six cubes follow the rotated rest offsets. "
                  "Chassis height, roll and pitch stay fixed.")
    m["repeatability"] = server
    m["artifacts"] = dict(png=["doc/experiments/charts/94-local.png",
                               "doc/experiments/charts/94-local-trials.png"])
    summary = dict(evidence="DART pointer-keyed collision registration changes ODE pair order and "
                            "the coupled contact solve. See MODEL_A_LOCAL.md for permutation controls.")
    groups = {"": server}
    if cli_trials:
        _, _, deltas, cli = series("cli_trials", cli_trials, True)
        m["cli_repeatability"] = cli
        summary["cli_observed_deltas"] = deltas
        groups["cli_"] = cli
    if direct_control_trials:
        _, _, _, control = series("direct_control_trials", direct_control_trials)
        summary["direct_server_control_2520_steps"] = control
        groups["direct_control_"] = control
    for prefix, sample in groups.items():
        summary[prefix + "displacement_ranges_m"] = {
            name: data["displacement_range_m"] for name, data in sample["bodies"].items()}
    hashes = {digest for sample in groups.values() for digest in sample["trace_sha256"]}
    summary["description"] = ("Gazebo is not deterministic in this scene" if len(hashes) > 1
                              else "One trace observed in this sample. Other processes may differ.")
    differences.append(summary)
    return params, m, [], differences


def main():
    parser = argparse.ArgumentParser(description="Run Gazebo physics experiment #94")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--isaac-matched", action="store_true")
    parser.add_argument("--local-model", action="store_true")
    parser.add_argument("--stock-cli", action="store_true")
    parser.add_argument("--trials", type=int, default=1)
    parser.add_argument("--cli-trials", type=int, default=0)
    parser.add_argument("--direct-control-trials", type=int, default=0)
    args = parser.parse_args()
    if args.trials < 1 or min(args.cli_trials, args.direct_control_trials) < 0:
        parser.error("Require positive server count and nonnegative control counts")
    batch = args.trials > 1 or args.cli_trials or args.direct_control_trials
    if batch and (not args.local_model or not args.isaac_matched or args.stock_cli):
        parser.error("Trial batches require --local-model --isaac-matched without --stock-cli")
    asset = local_model() if args.local_model else None
    if asset is not None and not asset.is_file():
        print("#94: needs local models (tmp/gazebo_physics_test-83/model-a.sdf)")
        return 0
    run_env = None
    if asset is not None:
        os.environ.setdefault("ROS_DOMAIN_ID", str(1 + uuid4().int % 72) if not batch else "1")
        os.environ["ROS_AUTOMATIC_DISCOVERY_RANGE"] = "LOCALHOST"
        if not batch and int(os.environ["ROS_DOMAIN_ID"]) in (0, 73):
            parser.error("Select a nonzero ROS_DOMAIN_ID other than 73")
        os.environ.setdefault("GZ_PARTITION", f"model-a-{uuid4().hex}")
        run_env = dict(platform=os.getenv("PHYSICS_PLATFORM"),
                       malloc_arena_max=os.getenv("MALLOC_ARENA_MAX"))
    run = partial(measure, isaac_matched=args.isaac_matched, asset=asset, stock_cli=args.stock_cli)
    if batch:
        run = partial(repeat, asset, run_env, args.trials, args.cli_trials, args.direct_control_trials)
    return 0 if execute("#94", Path(__file__).stem, run, args.out, run_env=run_env) else 1


if __name__ == "__main__":
    raise SystemExit(main())
