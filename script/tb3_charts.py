"""Plot TurtleBot3 command-boundary traces and mean endpoint errors."""

import json
from pathlib import Path

import matplotlib.pyplot as plt


OUTPUT = Path("doc/experiments/charts")
RESULT = json.loads(Path("test/results/132.json").read_text())
GROUPS = {(g["engine"], g["route"], g["damping_usd_per_degree"], g["substeps"]): g
          for g in RESULT["groups"]}
ENGINES = {"dart": ("DART", "#175594"), "bullet-featherstone": ("Bullet Featherstone", "#bf5017")}
STEPS = (1, 2, 5, 10)
ROUTES = ("straight", "square")


def chart(key, title, note, plot):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.8))
    fig.subplots_adjust(left=.09, right=.97, top=.78, bottom=.25, wspace=.3)
    fig.text(.04, .9, title, size=19, weight="bold", color="#172c43")
    for ax, route, label in zip(axes, ROUTES, ("Straight, 1 m", "Square, three laps")):
        ax.grid(color="#e3eaf0")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_title(label, weight="bold", pad=12)
        plot(ax, route)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(.5, .087), frameon=False, ncol=4)
    fig.text(.5, .06, note, ha="center")
    fig.text(.5, .02, "Unarchived settings · Isaac data pending (paused)", ha="center", color="#465b70")
    fig.savefig(OUTPUT / f"132-{key}.png", dpi=150)
    plt.close(fig)


def paths(ax, route):
    scale = 1000 if route == "straight" else 1
    for engine, (name, color) in ENGINES.items():
        x, y, _ = zip(*GROUPS[engine, route, 1, 10]["trace_xy_yaw"])
        ax.plot(x, [v * scale for v in y], color=color, label=name, lw=2)
        ax.scatter(x[-1], y[-1] * scale, color=color, zorder=5)
    x, y, _ = zip(*RESULT["law"]["trace_xy_yaw"][route])
    ax.plot(x, [v * scale for v in y], "--", color="#43535e", label="No slip")
    ax.set(xlabel="X (m)", ylabel="Y (mm)" if scale == 1000 else "Y (m)")
    if scale == 1:
        ax.set_aspect("equal")


def errors(ax, route):
    rates = [60 * n for n in STEPS]
    for engine, (name, color) in ENGINES.items():
        ax.plot(rates, [GROUPS[engine, route, 1, n]["mean_endpoint_error_mm"] for n in STEPS],
                "-o", color=color, label=name)
    if route == "straight":
        ax.plot(rates, [GROUPS["dart", route, 1, n]["drive_lag_prediction_mm"] for n in STEPS],
                "--", color="#303f48", label="Rolling lag estimate")
    ax.set(xlabel="Physics rate (Hz)", ylabel="Mean endpoint error (mm, log scale)", xticks=rates, yscale="log")


def damping(ax, route):
    inputs = [1, 10, 174.5]
    for engine, (name, color) in ENGINES.items():
        ax.plot(inputs, [GROUPS[engine, route, d, 10]["mean_endpoint_error_mm"] for d in inputs],
                "-o", color=color, label=name)
    ax.set(xscale="log", xlabel="Damping (USD per degree)", ylabel="Mean endpoint error (mm)")
    ax.set_xticks(inputs, labels=[str(d) for d in inputs])


chart("paths", "TurtleBot3 trajectories   /   D = 1 at 600 Hz",
      "Dots mark the final positions of the first repeat. The straight panel magnifies lateral drift.", paths)
chart("errors", "Physics rate and endpoint error   /   D = 1",
      "Earlier drive · six Bullet 60 Hz mismatches involved both host and model changes (1ef1a5ea → 7889fcd9).", errors)
chart("damping", "Damping and endpoint error   /   600 Hz",
      "Three repeats per point. The implicit drive uses wheel inertia plus half the reflected chassis load.", damping)
