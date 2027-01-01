"""Plot saved wheel samples and encode their synchronized Ogre2 frames."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean
import subprocess

from exp_jetbot_240hz import BAND, DURATION, FLOOR, HZ, SETTLE, TARGET, spectrum


def charts(rows, directory):
    import matplotlib.pyplot as plt

    directory.mkdir(parents=True, exist_ok=True)
    time = [(i + 1) / HZ for i in range(HZ * DURATION)]
    bins = range(1, 25)
    for spectral, name in enumerate(("velocity", "spectrum")):
        fig, axes = plt.subplots(2, 2, figsize=(12, 6.5), layout="constrained", sharex=True)
        for ax, row in zip(axes.flat, rows[::2]):
            engine = "DART" if row["engine"] == "dart" else "Bullet Featherstone"
            ax.set_title(f"{engine}   /   {row['physics_hz']} Hz physics", loc="left")
            ax.grid(alpha=.2)
            if spectral:
                ax.axvspan(1 / BAND[1], 1 / BAND[0], color="#c3ded7", alpha=.55)
                ax.axhline(FLOOR, color="gray", ls=":")
                ax.set_ylim(1e-5, 10)
            else:
                ax.axhline(TARGET, color="gray", ls=":")
                for start, end in ((10, 15), (60, 80)):
                    ax.axvspan(start, end, color="#c3ded7", alpha=.45)
        for i, row in enumerate(rows):
            ax = axes.flat[i // 2]
            speed = [fmean(pair) for pair in row["trace"]]
            style = dict(color=("#145593", "#d45720")[i % 2],
                         label=f"Kp {row['kp']:g}   Ki {row['ki']:g}", lw=1.5)
            if spectral:
                ax.semilogy([k / DURATION for k in bins], spectrum(speed, bins), ".-", **style)
            else:
                ax.plot(time, speed, **style)
        axes[0, 0].legend(fontsize=9, loc="upper right")
        fig.supxlabel("Frequency (Hz)" if spectral else "Time after command (s)")
        fig.supylabel("Hann amplitude (rad/s)" if spectral else "Mean wheel speed (rad/s)")
        fig.savefig(directory / f"jetbot-240hz-{name}.png", dpi=145)
        plt.close(fig)


def video(trace, frames, output):
    from PIL import Image, ImageDraw, ImageFont

    sources = {round(int(p.stem) * 1e-9 * HZ) - SETTLE * HZ: p for p in frames.glob("*.ppm")}
    ticks = range(4 * HZ + 1, 24 * HZ, HZ // 60)
    hashes = []
    font = ImageFont.truetype("DejaVuSans.ttf", 17)
    command = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "640x420", "-r", "60", "-i", "-", "-vcodec", "libx264", "-crf", "16",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for tick in ticks:
            with Image.open(sources[tick]) as raw:
                hashes.append(sha256(raw.tobytes()).hexdigest())
                frame = Image.new("RGB", (640, 420), "#112338")
                frame.paste(raw)
            draw = ImageDraw.Draw(frame)
            left, right = trace[tick - 1]
            draw.text((16, 367), "Jetbot    /    DART    /    240 Hz PI    /    Target 10 rad/s",
                      font=font, fill="white")
            draw.text((16, 392), f"{tick/HZ:6.3f} s      Left {left:.3f} rad/s      Right {right:.3f} rad/s",
                      font=font, fill="#74dfde")
            encoder.stdin.write(frame.tobytes())
    if encoder.returncode or len(set(hashes)) != len(ticks):
        raise RuntimeError("Incomplete or repeated frames")
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height,avg_frame_rate,r_frame_rate,nb_read_frames,duration",
        "-of", "json", str(output)])
    stream, = json.loads(probe)["streams"]
    decoded = subprocess.check_output([
        "ffmpeg", "-loglevel", "error", "-i", str(output), "-vf", "mpdecimate=hi=0:lo=0:frac=0",
        "-fps_mode", "vfr", "-f", "framemd5", "-"], text=True)
    distinct = sum(line.startswith("0,") for line in decoded.splitlines())
    if (distinct != len(ticks) or int(stream["nb_read_frames"]) != distinct
            or stream["avg_frame_rate"] != "60/1"):
        raise RuntimeError("Video cadence mismatch")
    return dict(case_index=0, fps=60, first_tick=ticks.start, stride=ticks.step, rgb_sha256=hashes,
                ffprobe=stream, mpdecimate_frames=distinct)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("--charts", type=Path, default=Path("doc/experiments/charts"))
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    data = json.loads(args.result.read_text())
    rows = data["measurements"]
    charts(rows, args.charts)
    if args.frames:
        data["video"] = video(rows[0]["trace"], args.frames, Path("jetbot.mp4"))
        args.result.write_text(json.dumps(data, separators=(",", ":"), allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
