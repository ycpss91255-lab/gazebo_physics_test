import json
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
LABELS = ["Free coast", "Bounding box", "Convex hull", "V-HACD", "Raw mesh"]


def main():
    result = json.loads((ROOT / "test/results/pallet-insertion.json").read_text())
    lanes = result["measurements"]["lanes"]
    params = result["params"]
    fig, axes = plt.subplots(1, len(lanes), figsize=(15, 4.7), sharey=True)
    for ax, lane, title in zip(axes, lanes, LABELS, strict=True):
        ax.set_title(title, loc="left", weight="bold")
        ax.axhline(params["entry_threshold_m"], color="#778899", lw=1, ls=":")
        for fork, color, style, marker in zip(lane["forks"], ("#2165ad", "#ca4b15", "#10816f"),
                                               ("-", "--", ":"), ("o", "s", "^"), strict=True):
            trace = fork["trace_penetration_m"]
            times = [i * params["sample_dt_s"] for i in range(len(trace))]
            ax.plot(times, trace, style, lw=2.4, color=color, label=f"y = {fork['lateral_y_m']:+.2f} m")
            if "isaac_penetration_depth_m" in fork:
                ax.scatter(5.65 + .32 * len(ax.collections), fork["isaac_penetration_depth_m"],
                           marker=marker, color=color, s=36, zorder=3)
        ax.set(xlim=(-.1, 6.65), xticks=[0, 2, 4, 6], xticklabels=["0", "2", "4", "Isaac" if title != "Raw mesh" else ""])
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=.2)
    axes[0].set_ylabel("Fork-tip penetration (m)")
    fig.subplots_adjust(left=.06, right=.98, top=.75, bottom=.23, wspace=.16)
    fig.suptitle("Pallet insertion   /   Gazebo trajectories and archived Isaac peaks", x=.06, ha="left",
                 fontsize=18, weight="bold")
    fig.legend(*axes[0].get_legend_handles_labels(), ncol=3, loc="upper right", frameon=False)
    fig.text(.06, .83, "Time in seconds  ·  Dotted horizontal line marks entry at 0.30 m  ·  Right-hand symbols show peaks only")
    fig.text(.06, .06, "Coincident traces overlap.     Raw mesh control — Isaac data pending (paused).")
    fig.savefig(ROOT / "doc/experiments/charts/pallet-insertion.png", dpi=150)


if __name__ == "__main__":
    main()
