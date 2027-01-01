import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

from exp_kinematic_internal_link import DT, capture_paths, energy, motion

LABELS = {"dartsim": "DART", "bullet-featherstone": "Bullet Featherstone"}


def chart(lanes, path):
    fig, axes = plt.subplots(2, 2, figsize=(12, 7), layout="constrained")
    for lane in lanes:
        engine, a = lane["engine"], lane["accel_m_s2"]
        dart = engine == "dartsim"
        style = dict(color={2: "#126688", 5: "#bd451b"}[a], lw=3 if dart else 1.5,
                     ls="-" if dart else "--", alpha=.5 if dart else 1,
                     label=f"{LABELS[engine]}  ·  {a} m/s²")
        rows = lane["trace"]
        t = [step * DT for step, _, _ in rows]
        if lane["topology"] == "internal":
            axes[0, 0].plot(t, [.5 - b[0][2] for _, _, b in rows], **style)
        else:
            axes[0, 1].plot(t, [b[0][0] for _, _, b in rows], **style)
            axes[1, 0].plot(t, [j[1][0] for _, j, _ in rows], **style)
            axes[1, 1].plot(t, [energy(*j[2][:2]) for _, j, _ in rows], **style)
    for a in (2, 5):
        axes[0, 1].plot(t[::10], motion(a)[2][::10], "k.", ms=3)
    titles = ["Dynamic root   /   middle drop (m)", "Rail   /   middle x (m) and targets (dots)",
              "Rail   /   base hinge (rad)", "Rail   /   child swing energy (J)"]
    for ax, title in zip(axes.flat, titles):
        ax.set_title(title, loc="left")
        ax.grid(alpha=.2)
        ax.axvspan(2.5, 3.5, color="#229578", alpha=.1)
        ax.set(xlim=(0, 3.5), xlabel="Simulation time (s)")
    axes[0, 0].legend(loc="upper left", frameon=False, fontsize=9)
    fig.suptitle("Internal link substitution    |    Engine traces overlap. Shading marks the final hold.")
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=140)


def video(lanes, frames, output):
    large = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
    small = ImageFont.truetype("DejaVuSans.ttf", 19)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x800",
           "-r", "60", "-i", "-", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(output)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as ffmpeg:
        for a in (2, 5):
            group = [lane for lane in lanes if lane["accel_m_s2"] == a]
            sources = [capture_paths(frames / f'{l["engine"]}-{a}-{l["topology"]}') for l in group]
            for i, paths in enumerate(zip(*sources, strict=True)):
                panel = Image.new("RGB", (1280, 800), "#102136")
                draw = ImageDraw.Draw(panel)
                draw.text((20, 15), f"Internal link    /    {a} m/s²    ·    t = {(61+i)*DT:.3f} s", font=large)
                draw.text((660, 16), "Blue   base       Green   prescribed middle       Orange   child", font=small)
                for lane, path in zip(group, paths):
                    if hashlib.sha256(path.read_bytes()).hexdigest() != lane["ppm_sha256"][i]:
                        raise ValueError(f"Frame hash mismatch: {path}")
                    x = 640 if lane["topology"] == "rerooted" else 0
                    y = 370 if lane["engine"] == "bullet-featherstone" else 0
                    panel.paste(Image.open(path), (x, y + 103))
                    title = "Re-rooted on rail" if x else "Dynamic root"
                    z = lane["trace"][60 + i][2][0][2]
                    draw.text((x+20, y+65), f'{LABELS[lane["engine"]]}   /   {title}      z = {z:.3f} m', font=small)
                ffmpeg.stdin.write(panel.tobytes())
    if ffmpeg.returncode:
        raise RuntimeError("Video encoding failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    lanes = json.loads(args.result.read_text())["measurements"]["lanes"]
    chart(lanes, Path("doc/experiments/charts/internal-link.png"))
    if args.frames:
        video(lanes, args.frames, Path("internal-link.mp4"))
