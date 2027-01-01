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


def main():
    parser = argparse.ArgumentParser()
    for name in ("sweep", "video", "lidar", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--image", required=True)
    args = parser.parse_args()
    sweep = camera_report(args.sweep, "camera.json")
    video = camera_report(args.video, "video.json")
    lidar = json.loads(args.lidar.read_text())
    reference = sweep["run_env"]
    for key in ("image_digest", "gz_sensors", "gz_rendering"):
        lidar["run_env"][key] = reference[key]
    proof = preview_proof(args.video / "d455.mp4", args.video / "video.json",
                          args.video / "probe.json", args.video / "decimate.log",
                          args.video / MANIFEST, None, args.video)
    launch, = video["run_env"]["launches"]
    for key in ("ros_domain_id", "gz_partition"):
        if launch[key] != proof.pop(key):
            raise ValueError(f"Recording mismatch on {key}")
    video["preview"] = proof
    video["run_env"]["encoding"] = loads(args.video, "encode-")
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
