import argparse
import hashlib
import json
from pathlib import Path
import re
from statistics import median


def workstation_sources(manifest):
    hashes = []
    times = []
    sources = {topic: set() for topic in ("/d455/depth_0", "/d455/rgb_0")}
    for i, line in enumerate(manifest.read_text().splitlines()):
        row = json.loads(line)
        if row["frame"] != i or abs(row["display_ns"] - i * 10**9 // 60) >= 10**9 / 120:
            raise ValueError("expected a separate X11 grab within each 60 Hz frame interval")
        times.append(row["display_ns"])
        hashes.append(row["rgb24_sha256"])
        for topic in sources:
            sources[topic].add((row[topic]["sim_ns"], row[topic]["sha256"]))
    if len(hashes) != 360:
        raise ValueError("expected six seconds of 60 Hz grabs")
    gaps = [(b - a) / 1e6 for a, b in zip(times, times[1:])]
    timing = {
        "desktop_grab_interval_ms": {"min": min(gaps), "median": median(gaps), "max": max(gaps)},
        "maximum_absolute_schedule_error_ms": max(abs(t - i * 10**9 // 60) for i, t in enumerate(times)) / 1e6,
    }
    return hashes, sources, timing


def stepped_sources(manifest):
    from exp_d455_camera_cost import PANEL_X, SIM_STEP_NS

    rows = [json.loads(line) for line in manifest.read_text().splitlines()]
    sources = {topic: set() for topic in PANEL_X}
    if len(rows) != 360:
        raise ValueError("expected six seconds of simulation")
    for i, row in enumerate(rows):
        if (row["frame"] != i or row["sim_ns"] != rows[0]["sim_ns"] + i * SIM_STEP_NS
                or row["display_ns"] < row["clock_arrival_ns"]
                or i and (row["display_ns"] <= rows[i - 1]["display_ns"]
                          or row["clock_arrival_ns"] <= rows[i - 1]["clock_arrival_ns"])):
            raise ValueError("expected consecutive simulation steps and increasing grab times")
        for topic in sources:
            source = row[topic]
            if (not re.fullmatch(r"[a-f0-9]{64}", source["sha256"])
                    or source["sim_ns"] != rows[i - i % 2]["sim_ns"]
                    or i % 2 and source != rows[i - 1][topic]):
                raise ValueError("invalid sensor source")
            sources[topic].add((source["sim_ns"], source["sha256"]))
    wall = (rows[-1]["display_ns"] - rows[0]["display_ns"]) / 1e9
    sim = (rows[-1]["sim_ns"] - rows[0]["sim_ns"]) / 1e9
    gaps = [(b["display_ns"] - a["display_ns"]) / 1e6 for a, b in zip(rows, rows[1:])]
    clock_wall = (rows[-1]["clock_arrival_ns"] - rows[0]["clock_arrival_ns"]) / 1e9
    latency = [(row["display_ns"] - row["clock_arrival_ns"]) / 1e6 for row in rows]
    windows = {}
    for row in rows:
        second = (row["display_ns"] - rows[0]["display_ns"]) // 10**9
        windows.setdefault(second, set()).add(row["rgb24_sha256"])
    timing = {"distinct_screen_frames_per_wall_second": [len(windows.get(i, ())) for i in range(max(windows) + 1)],
              "window_sim_s": sim, "window_wall_s": wall, "window_rtf": sim / wall,
              "clock_wall_s": clock_wall, "clock_rtf": sim / clock_wall,
              "clock_to_grab_ms": {"min": min(latency), "median": median(latency), "max": max(latency)},
              "wall_grab_hz": (len(rows) - 1) / wall,
              "desktop_grab_interval_ms": {"min": min(gaps), "median": median(gaps), "max": max(gaps)}}
    return [row["rgb24_sha256"] for row in rows], sources, timing


def preview_proof(recording, run_json, ffprobe, mpdecimate, desktop_hashes, sensor_trace, results_dir):
    run, = json.loads(run_json.read_text())["runs"]
    stream, = json.loads(ffprobe.read_text())["streams"]
    retained = int(re.findall(r"frame=\s*(\d+)", mpdecimate.read_text())[-1])
    workstation = sensor_trace is None
    capture = "Live depth and RGB X11 window captured with FFmpeg x11grab"
    if workstation:
        sensor_trace = desktop_hashes
        if "sim_ns" in json.loads(desktop_hashes.read_text().splitlines()[0]):
            hashes, source_counts, timing = stepped_sources(desktop_hashes)
            capture = "Live depth and RGB X11 window read back once per simulation step"
        else:
            hashes, source_counts, timing = workstation_sources(desktop_hashes)
    else:
        timing = {}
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
        **timing,
        "capture": capture,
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
    sources = parser.add_mutually_exclusive_group(required=True)
    sources.add_argument("--manifest", type=Path)
    sources.add_argument("--desktop-hashes", type=Path)
    parser.add_argument("--sensor-trace", type=Path)
    for name in ("recording", "run-json", "ffprobe", "mpdecimate", "results-dir", "out"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    args = parser.parse_args()
    if bool(args.desktop_hashes) != bool(args.sensor_trace):
        parser.error("use --manifest alone or --desktop-hashes with --sensor-trace")
    result = preview_proof(args.recording, args.run_json, args.ffprobe, args.mpdecimate,
                           args.manifest or args.desktop_hashes, args.sensor_trace, args.results_dir)
    args.out.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
