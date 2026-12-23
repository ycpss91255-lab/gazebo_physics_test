import argparse
import json
from itertools import accumulate
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mujoco", type=Path, help="decomp-rest-gap.json from mujoco_physics_test@48cd36e")
    args = parser.parse_args()
    reference = json.loads(args.mujoco.read_text())["lanes"]
    lanes = json.loads(Path("test/results/convex-pocket.json").read_text())["measurements"]["lanes"]
    fig, axes = plt.subplots(1, 3, figsize=(13, 5), sharey=True)
    fig.subplots_adjust(left=.07, right=.98, bottom=.2, top=.78, wspace=.09)
    fig.suptitle("Pocket probe  |  Center height relative to design", fontsize=17, weight="bold")
    for ax, lane, other, title in zip(axes, lanes, reference[:3], ("Single hull", "Cap 8", "Cap 64"), strict=True):
        breakdown = lane["height_breakdown"]
        keys = ("geometry", "pose", "contact", "residual")
        for label, color, terms in (
            ("Gazebo", "#156591", breakdown["terms_mm"]),
            ("MuJoCo", "#cf632c", other["terms_mm"]),
        ):
            heights = list(accumulate((terms[k] for k in keys), initial=0))
            ax.plot(range(5), heights, marker="o", color=color, label=label, lw=2)
        ax.scatter(4, lane["isaac_gap_mm"], marker="D", color="#62398e", label="Isaac archive", zorder=4)
        ax.set_title(title, weight="bold")
        ax.set_xticks(range(5), ["Design", "Hull top", "+ Tilt", "+ Contact", "+ Residual"], fontsize=9)
        ax.axhline(0, color="#303947", lw=.9)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e2e6ea")
        ax.spines[:].set_visible(False)
    axes[0].set_ylabel("Cumulative height above design (mm)")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(.5, .92),
               ncol=3, frameon=False)
    fig.text(.5, .06, "Design centers are 750 mm (hull) and 450 mm (caps).  "
             "Only Isaac totals are archived.  Individual terms — Isaac data pending (paused).",
             ha="center", fontsize=10)
    fig.savefig("doc/experiments/charts/convex-pocket-height.png", dpi=160)


if __name__ == "__main__":
    main()
