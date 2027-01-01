import argparse
import json
from pathlib import Path
import shutil

from d455_preview_proof import preview_proof


MANIFEST = Path("artifacts/d455-proof/rc3-frames.jsonl")


def loads(directory, prefix=""):
    return {f"load_avg_1m_{phase}": float((directory / (prefix + phase)).read_text().split()[0])
            for phase in ("before", "after")}


def camera_report(directory, filename):
    result = json.loads((directory / filename).read_text())
    env = result.pop("environment")
    env["gz_sim"] = env.pop("gazebo_sim")
    env["rendering"] = result.pop("renderer")
    env["renderer"] = env.pop("gl_renderer")
    env.update(loads(directory), launches=[])
    for run in result["runs"]:
        env["launches"].append({key: run.pop(key) for key in (
            "ros_domain_id", "gz_partition", "image_digest", "host_load_average")})
    result["run_env"] = env
    return result


def video_report(directory, manifest):
    video = camera_report(directory, "video.json")
    proof = preview_proof(directory / "d455.mp4", directory / "video.json",
                          directory / "probe.json", directory / "decimate.log",
                          directory / manifest, None, directory)
    launch, = video["run_env"]["launches"]
    for key in ("ros_domain_id", "gz_partition"):
        if launch[key] != proof.pop(key):
            raise ValueError(f"Recording mismatch on {key}")
    video["preview"] = proof
    video["run_env"]["encoding"] = loads(directory, "encode-")
    return video


def capture_environment(directory):
    env = json.loads((directory / "capture.json").read_text())
    samples = env["load_samples_1s"]
    rows = (directory / "frames.jsonl").read_text().splitlines()
    first, last = json.loads(rows[0]), json.loads(rows[-1])
    log = directory / "live/run-01/depth-rgb-1-capture.log"
    arrivals = {int(fields[1]): int(fields[2]) for line in log.read_text().splitlines()
                if (fields := line.split()) and fields[0] == "clock"}
    start = arrivals[first["sim_ns"]] - first["clock_arrival_ns"]
    if not (samples[0]["monotonic_ns"] <= start and
            start + last["display_ns"] <= samples[-1]["monotonic_ns"]):
        raise ValueError("Incomplete load sample coverage of screen reads")
    env.update(first_screen_read_monotonic_ns=start,
               load_avg_1m_max_during=max(row["load"] for row in samples))
    return env


def main():
    parser = argparse.ArgumentParser()
    for name in ("sweep", "video", "lidar", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--image", required=True)
    args = parser.parse_args()
    sweep = camera_report(args.sweep, "camera.json")
    video = video_report(args.video, MANIFEST)
    lidar = json.loads(args.lidar.read_text())
    reference = sweep["run_env"]
    for key in ("image_digest", "gz_sensors", "gz_rendering"):
        lidar["run_env"][key] = reference[key]
    for name, report in (("d455-camera-cost", sweep), ("d455-video", video), ("vlp16-lidar-cost", lidar)):
        env = report["run_env"]
        for key in ("host", "renderer", "image_digest", "gz_sim", "gz_physics", "gz_sensors", "gz_rendering"):
            if not env[key] or env[key] != reference[key]:
                raise ValueError(f"{name} disagrees with camera sweep on {key}")
        env.update(image=args.image, host_gpu=lidar["run_env"]["host_gpu"], exclusive_perf_lock=True,
                   ros_automatic_discovery_range="LOCALHOST")
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / f"{name}.json").write_text(json.dumps(report, indent=2) + "\n")
    (args.out / MANIFEST).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(args.video / MANIFEST, args.out / MANIFEST)


if __name__ == "__main__":
    main()
