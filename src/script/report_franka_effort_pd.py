import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess

from exp_franka_effort_pd import ENGINES, TIMINGS, recording


def chart(result, path):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(5, 2, figsize=(12, 12), sharex="row")
    target = result["params"]["target_rad"]
    for row, (hz, substeps) in zip(axes, TIMINGS):
        for run in result["measurements"]["runs"]:
            if (run["control_hz"], run["substeps"], run["attempt"]) != (hz, substeps, 1):
                continue
            trace = run["trace"]
            width = 6 if run["finite"] else 1
            times = [sample[0] for sample in trace[width - 1::width]]
            error = [math.dist(sample[1:8], target) / math.sqrt(7) for sample in trace]
            speed = [sample[8] for sample in trace]
            label, color = ("DART", "#1261a0") if run["engine"] == ENGINES[0] else ("Bullet Featherstone", "#c34a11")
            if run["passive_damping"]:
                label += ", damping 1"
                color = "#007d61" if run["engine"] == ENGINES[0] else "#813995"
            if run["verdict"] == "saturated":
                label += " (100 rad/s cap)"
            panels = row if run["finite"] else axes[-1]
            for ax, values in zip(panels, (error, speed)):
                values = [max(values[i:i + width]) for i in range(0, len(values), width)]
                ax.plot(times, values, color=color, label=label, linewidth=1, alpha=.85,
                        linestyle="--" if run["passive_damping"] else "-")
                ax.set_yscale("log")
                ax.grid(alpha=.22)
                ax.set_xlim(0, times[-1])
                if not run["finite"]:
                    ax.text(.05, .8, f"DART abort after {times[-1]:.2f} s", transform=ax.transAxes, color=color)
        row[0].set_ylabel(f"{hz} Hz\n{substeps} substep" + ("s" if substeps > 1 else ""))
    axes[-1, 0].set_ylabel("60 Hz, 1 substep\nDART prefix")
    axes[0, 0].set_title("RMS across seven angle errors (rad)")
    axes[0, 1].set_title("Maximum absolute joint speed (rad/s)")
    for ax in axes[-1]:
        ax.set_xlabel("Simulation time (s)")
    fig.suptitle("Franka effort PD  •  zero armature  •  first attempt  •  0.1 s peaks from 60 Hz samples", fontsize=15)
    fig.legend(handles=axes[0, 0].lines, loc="upper center", ncol=2, bbox_to_anchor=(.5, .96))
    fig.tight_layout(rect=(0, 0, 1, .91))
    fig.savefig(path, dpi=130)


def video(frames, measurements, path):
    capture = recording(frames)
    if capture != measurements["recording"]:
        raise ValueError("camera timestamps or source hashes differ from measurement")
    with subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "60",
                           "-vcodec", "ppm", "-i", "-", "-c:v", "libx264", "-crf", "17",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", path], stdin=subprocess.PIPE) as process:
        for frame in capture["frames"]:
            process.stdin.write((frames / f'{frame["stamp_ns"]}.ppm').read_bytes())
        process.stdin.close()
        if process.wait():
            raise RuntimeError("video encoding failed")
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "stream=codec_name,avg_frame_rate,nb_frames,width,height,duration",
        "-of", "json", path]))["streams"][0]
    progress = subprocess.check_output([
        "ffmpeg", "-v", "error", "-nostats", "-progress", "pipe:1", "-i", path,
        "-vf", "mpdecimate=hi=0:lo=0:frac=0", "-fps_mode", "passthrough", "-f", "null", "-"
    ], text=True)
    kept = int([line.split("=")[1] for line in progress.splitlines() if line.startswith("frame=")][-1])
    distinct = len({f["sha256"] for f in capture["frames"]})
    print(probe, "mpdecimate", kept, "distinct sources", distinct, "sha256", hashlib.sha256(path.read_bytes()).hexdigest())
    if probe["avg_frame_rate"] != "60/1" or not int(probe["nb_frames"]) == kept == distinct == 600:
        raise ValueError("expected 600 distinct frames at 60 fps")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("chart", type=Path)
    parser.add_argument("--frames", type=Path)
    parser.add_argument("--video", type=Path)
    args = parser.parse_args()
    data = json.loads(args.result.read_text())
    chart(data, args.chart)
    if args.video:
        video(args.frames, data["measurements"], args.video)
