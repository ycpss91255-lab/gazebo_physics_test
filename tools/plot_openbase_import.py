import argparse
import hashlib
import json
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

from exp_openbase_import import deviations, FPS


def plot(data, output):
    fig, axes = plt.subplots(2, 1, figsize=(11, 7), layout="constrained")
    errors = [row for case in data["imports"].values() for row in deviations(case)]
    labels, mass, inertia = zip(*errors)
    ax, motion = axes
    ax.plot(mass, color="#165584", lw=3, marker="o", label="Absolute mass error (kg)")
    ax.plot(inertia, color="#e18024", ls="--", marker=".", label="Max absolute tensor error (kg m²)")
    ax.set_xticks(range(len(labels)), ["minimal"] + [s.removesuffix("_link").replace("_roller_", " ")
                                                  for s in labels[1:]], rotation=50, ha="right")
    ax.set_title("OpenBase import   /   Minimal and 28 full-model bodies", loc="left", weight="bold")
    ax.set_yticks([0])
    for engine, color in zip(("dart", "bullet-featherstone"), ("#165584", "#c45c13")):
        for label, style in (("minimal", "--"), ("full", "-")):
            z = data["settle"][engine][label]["z_m_60hz"]
            motion.plot([(i+1)/FPS for i in range(len(z))], [h*1000 for h in z],
                        ls=style, color=color, label=f"{engine} · {label}")
    motion.set(xlabel="Simulation time (s)", ylabel="Root height (mm)")
    for panel in axes:
        panel.spines[["top", "right"]].set_visible(False)
        panel.grid(alpha=.18)
        panel.legend(ncol=2, loc="upper right", frameon=False)
    fig.savefig(output, dpi=145)


def film(data, frames):
    font = ImageFont.truetype("DejaVuSans.ttf", 19)
    for i, (engine, case) in enumerate(data["settle"].items()):
        for j, (stamp, sha) in enumerate(case["frames"].items()):
            src = frames / engine / f"{stamp}.ppm"
            if hashlib.sha256(src.read_bytes()).hexdigest() != sha:
                raise ValueError(src)
            frame = Image.open(src)
            draw = ImageDraw.Draw(frame)
            draw.rectangle((0, 0, 800, 42), fill="#102535")
            draw.text((18, 9), f"OpenBase   /   {engine}      ·      minimal (L)     full (R)", font=font)
            draw.text((686, 9), f"{int(stamp)/1e9:.3f} s", font=font)
            frame.save(frames / f"{120*i+j:03}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("chart", type=Path)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    data = json.loads(args.result.read_text())["measurements"]
    plot(data, args.chart)
    if args.frames:
        film(data, args.frames)
