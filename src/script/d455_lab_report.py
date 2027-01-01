import argparse
import hashlib
import json
from pathlib import Path
import shutil

from d455_preview_proof import stepped_sources
from sensor_cost_report import capture_environment, video_report


def verify_sources(directory, manifest):
    hashes, sources, _ = stepped_sources(manifest)
    with (directory / "desktop.rgb").open("rb") as raw:
        for digest in hashes:
            if hashlib.sha256(raw.read(1280 * 720 * 3)).hexdigest() != digest:
                raise ValueError("Screen read differs from manifest")
        if raw.read(1):
            raise ValueError("Unexpected extra screen data")
    for topic, pairs in sources.items():
        for stamp, digest in pairs:
            with (directory / f"{topic.split('/')[-1]}.frame.{stamp}").open("rb") as source:
                if (source.readline().decode().split() != [str(stamp), digest]
                        or hashlib.file_digest(source, "sha256").hexdigest() != digest):
                    raise ValueError(f"Invalid {topic} payload at {stamp}")
    return {topic: len({digest for _, digest in pairs}) for topic, pairs in sources.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("video", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    directory = args.video
    live = directory / "live/run-01"
    manifest = directory / "frames.jsonl"
    shutil.copyfile(live / "workstation-frames.jsonl", manifest)
    report = video_report(directory, Path(manifest.name))
    report["run_env"].update(capture_environment(directory), exclusive_perf_lock=True)
    report["isaac_reference"]["single_pair_recording"] = "Isaac data pending (paused)"
    proof = report["preview"]
    decoded = [line.split()[-1] for line in (directory / "decoded.txt").read_text().splitlines()
               if line and not line.startswith("#")]
    if len(decoded) != len(set(decoded)) or len(decoded) != proof["desktop_source_frames"]:
        raise ValueError("Expected one distinct decoded frame per screen read")
    proof.update(unique_decoded_sha256=len(set(decoded)), distinct_payloads=verify_sources(live, manifest),
                 predicted_wall_hz_per_stream=proof["clock_rtf"] / report["sensor_period_s"])
    args.out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(manifest, args.out / manifest.name)
    (args.out / "d455-video.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
