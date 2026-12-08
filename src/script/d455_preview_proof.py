import argparse
import hashlib
import json
from pathlib import Path
import re


def preview_proof(recording, run_json, ffprobe, mpdecimate, desktop_hashes, sensor_trace, results_dir):
    run, = json.loads(run_json.read_text())["runs"]
    stream, = json.loads(ffprobe.read_text())["streams"]
    retained = int(re.findall(r"frame=\s*(\d+)", mpdecimate.read_text())[-1])
    hashes = [line.rsplit(",", 1)[1].strip() for line in desktop_hashes.read_text().splitlines()
              if line and not line.startswith("#")]
    source_counts = {}
    for line in sensor_trace.read_text().splitlines():
        record = json.loads(line)
        source_counts.setdefault(record["topic"], set()).add((record["sim_ns"], record["sha256"]))
    frames = int(stream["nb_read_frames"])
    if (stream["avg_frame_rate"] != "60/1" or stream["r_frame_rate"] != "60/1"
            or not frames or frames != retained or frames != len(hashes) or frames != len(set(hashes))
            or not all(re.fullmatch(r"[a-f0-9]{64}", digest) for digest in hashes)
            or set(source_counts) != {"/d455/depth_0", "/d455/rgb_0"}):
        raise ValueError("expected 60 fps, unique desktop hashes and a source trace for both sensors")
    with recording.open("rb") as video:
        video_digest = hashlib.file_digest(video, "sha256").hexdigest()
    return {
        "capture": "Live depth and RGB X11 window captured with FFmpeg x11grab",
        "ros_domain_id": run["ros_domain_id"],
        "gz_partition": run["gz_partition"],
        "sha256_mp4": video_digest,
        "ffprobe": stream,
        "mpdecimate_filter": "mpdecimate=hi=0:lo=0:frac=0",
        "mpdecimate_retained_frames": retained,
        "desktop_source_frames": len(hashes),
        "unique_desktop_source_sha256": len(set(hashes)),
        "desktop_source_hashes": desktop_hashes.relative_to(results_dir).as_posix(),
        "preview_sensor_source_hashes": sensor_trace.relative_to(results_dir).as_posix(),
        "displayed_sensor_captures": {topic: len(values) for topic, values in sorted(source_counts.items())},
    }


def main():
    parser = argparse.ArgumentParser()
    for name in ("recording", "run-json", "ffprobe", "mpdecimate", "desktop-hashes",
                 "sensor-trace", "results-dir", "out"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    args = parser.parse_args()
    result = preview_proof(args.recording, args.run_json, args.ffprobe, args.mpdecimate,
                           args.desktop_hashes, args.sensor_trace, args.results_dir)
    args.out.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
