import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def sample():
    return {"monotonic_ns": time.monotonic_ns(), "load": float(Path("/proc/loadavg").read_text().split()[0])}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--collector", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir()
    command = [
        sys.executable, str(Path(__file__).with_name("exp_d455_camera_cost.py")),
        "--collector", args.collector, "--measurement-host", args.host,
        "--image-digest", os.environ["IMAGE_DIGEST"], "--domain-start", os.environ["ROS_DOMAIN_ID"],
        "--warmup", "60", "--steps", "480", "--stepped",
        "--out", str(args.out / "video.json"), "--work-dir", str(args.out / "live"),
    ]
    env = {
        "nproc": int(subprocess.check_output(["nproc"])),
        "lp_num_threads": int(os.environ["LP_NUM_THREADS"]),
        "image": os.environ["BASE_IMAGE"],
        "ros_automatic_discovery_range": os.environ["ROS_AUTOMATIC_DISCOVERY_RANGE"],
    }
    samples = [sample()]
    with subprocess.Popen(command) as process:
        while True:
            try:
                status = process.wait(timeout=1)
                break
            except subprocess.TimeoutExpired:
                samples.append(sample())
    after = sample()
    if status:
        raise subprocess.CalledProcessError(status, command)
    (args.out / "before").write_text(str(samples[0]["load"]))
    (args.out / "after").write_text(str(after["load"]))
    env.update(load_samples_1s=samples, capture_end_monotonic_ns=after["monotonic_ns"])
    (args.out / "capture.json").write_text(json.dumps(env, indent=2) + "\n")
    print(env)


if __name__ == "__main__":
    main()
