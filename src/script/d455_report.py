import argparse
import json
import math
from pathlib import Path
import shutil

from d455_preview_proof import preview_proof, workstation_sources
from exp_d455_camera_cost import combine_results


MANIFEST = Path("artifacts/d455-proof/workstation-frames.jsonl")


def locked_run(directory, filename):
    data = json.loads((directory / filename).read_text())
    env = data["environment"]
    if not env["gl_renderer"].startswith("D3D12 ("):
        raise ValueError("expected a D3D12 workstation run")
    env.update(exclusive_perf_lock=True, perf_lock="flock perf-measure.lock",
               ros_automatic_discovery_range="LOCALHOST")
    for phase in ("before", "after"):
        load = float((directory / phase).read_text())
        if not math.isfinite(load) or load < 0:
            raise ValueError("invalid load average")
        env[f"load_avg_1m_{phase}"] = load
    return data


def video_summary(directory, video):
    proof = json.loads((directory / "proof.json").read_text())
    manifest = directory / MANIFEST
    if proof != preview_proof(directory / "d455.mp4", directory / "video.json",
                              directory / "probe.json", directory / "decimate.log",
                              manifest, None, directory):
        raise ValueError("video proof does not match the recording and run")
    _, sources, _ = workstation_sources(manifest)
    displayed = {
        topic: {"distinct_captures": proof["displayed_sensor_captures"][topic],
                "distinct_payloads": len({digest for _, digest in captures})}
        for topic, captures in sources.items()
    }
    return {
        "capture": proof["capture"],
        "motion": "Red box x = 1.1 sin(1.8 t) m via Gazebo set_pose, t in simulation seconds",
        "sensor_target_hz": video["target_sim_capture_hz"],
        "launch_rtf": video["runs"][0]["rtf"],
        "displayed": displayed,
        "manifest": proof["desktop_source_hashes"],
        "unique_desktop_rgb24_sha256": proof["unique_desktop_source_sha256"],
        **{key: proof[key] for key in ("ffprobe", "mpdecimate_filter", "mpdecimate_retained_frames",
                                       "sha256_mp4", "desktop_source_frames", "desktop_grab_interval_ms",
                                       "maximum_absolute_schedule_error_ms")},
    }


def main(argv=None):
    parser = argparse.ArgumentParser()
    for name in ("archive", "sweep", "video", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--host-gpu", required=True)
    args = parser.parse_args(argv)
    archive = json.loads(args.archive.read_text())
    sweep = locked_run(args.sweep, "local.json")
    video = locked_run(args.video, "video.json")
    env = video["environment"]
    for key in ("gl_renderer", "image_digest"):
        if env[key] != sweep["environment"][key]:
            raise ValueError(f"video and sweep disagree on {key}")
    run, = video["runs"]
    env.update(host_gpu=args.host_gpu, driver_preload="libd3d12core.so",
               **{key: run[key] for key in ("ros_domain_id", "gz_partition", "host_load_average")})
    report = combine_results(archive, sweep, args.host_gpu)
    report["run_env"]["nuc_archive"].setdefault("ros_automatic_discovery_range", "LOCALHOST")
    report["run_env"]["workstation_video"] = env
    report["sources"] = {
        "runs, cases, preview": "Historical NUC archive, including top-level cadence fields",
        "workstation_replay": "Local workstation (WSL2), three launches per case under exclusive flock",
        "workstation_video": "Local workstation (WSL2), separate recording under exclusive flock",
    }
    report["workstation_video"] = video_summary(args.video, video)
    target = args.out.parent / MANIFEST
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.resolve() != (args.video / MANIFEST).resolve():
        shutil.copyfile(args.video / MANIFEST, target)
    args.out.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
