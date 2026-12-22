import re
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator


DOC = Path(__file__).resolve().parents[1] / "doc"


def plot_panel(ax, lines, lane, title):
    rows = [line.split("|") for line in lines if line.startswith(f"| control_lag · {lane},")]
    gains = [float(re.search(r"K=([^,]+)", row[1])[1]) for row in rows]
    ax.set(xscale="log", yscale="log", xlabel="Stiffness K (N/m)", ylabel="Following lag (mm)")
    ax.set_title(title, loc="left", weight="bold", pad=10)
    ax.grid(axis="y", color="#dae3ea")
    ax.spines[["right", "top"]].set_visible(False)
    ax.xaxis.set_minor_locator(NullLocator())
    series = [
        ("Isaac 6.2.0 maximum", "#b04a25", "o-", 6),
        ("Gazebo steady", "#165396", "s-", 9),
        ("MuJoCo steady", "#059581", "o--", 5),
    ]
    for column, (name, color, style, size) in enumerate(series, 3):
        cells = [row[column].split()[0] for row in rows]
        if all(cell == "missing" for cell in cells):
            continue
        values = [float(cell) if cell != "missing" else float("nan") for cell in cells]
        ax.plot(gains, values, style, color=color, ms=size, label=name, mfc="white" if column == 4 else color)
    ax.plot(gains, [float(row[2].split()[0]) for row in rows], ":", color="#646574",
            label="Upper bound" if lane == "FF" else "Law prediction", lw=2)
    ax.legend(frameon=False, fontsize=8, loc="center right" if lane == "FF" else "upper right")


def main():
    lines = (DOC / "SIM_DIFFERENCES.md").read_text(encoding="utf-8").splitlines()
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    fig.subplots_adjust(left=.08, right=.97, bottom=.24, top=.77, wspace=.22)
    fig.suptitle("D1   /   Following lag by drive setting", x=.055, ha="left",
                 weight="bold", color="#18304b", fontsize=18)
    plot_panel(axes[0], lines, "FF", "With feed-forward")
    plot_panel(axes[1], lines, "noFF", "Without feed-forward")
    fig.text(.055, .045, "The Isaac 6.2.0 re-validation covered only feed-forward. "
             "Isaac data pending (paused) for 6.2.0 without it.\nBoth panels use logarithmic axes with different vertical scales.",
             color="#324862")
    fig.savefig(DOC / "experiments/charts/D1-matched-control-lag.png", dpi=160)


if __name__ == "__main__":
    main()
