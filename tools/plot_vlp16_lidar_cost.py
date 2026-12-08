import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


def plot(result, out):
    counts = [row["count"] for row in result["summary"]]
    figure, axes = plt.subplots(1, 3, figsize=(12, 3.8), layout="constrained")
    figure.suptitle("Gazebo VLP-16 cost and cadence", fontsize=16, weight="bold")
    for axis, key, title, units in zip(
        axes, ("median_wall_scans_hz", "rtf", "cpu_cores"),
        ("Distinct sweeps per sensor", "Real-time factor", "CPU usage"),
        ("Sweeps / wall s", "Sim s / wall s", "CPU cores"),
    ):
        axis.set(title=title, ylabel=units, xlabel="Active LiDARs", xticks=counts)
        axis.grid(axis="y", alpha=0.25)
        axis.spines[["right", "top"]].set_visible(False)
        for run in result["runs"]:
            values = ([sensor["distinct_wall_scans_hz"] for sensor in run["sensors"]]
                      if key == "median_wall_scans_hz" else [run[key]])
            axis.scatter([run["count"]] * len(values), values, color="#007b87", alpha=0.3,
                         zorder=3)
        axis.plot(counts, [row[key] for row in result["summary"]], "o-",
                  color="#005e69", label="Gazebo median")
    active = [row for row in result["summary"] if row["count"]]
    reference = [row for row in result["isaac_reference"]["counts"] if row["sensors"] in counts
                 and row["sensors"]]
    axes[0].plot([row["count"] for row in active], [row["wall_target_scans_hz"] for row in active],
                 "--", color="#aa5500", label="10 Hz × RTF")
    axes[0].plot([row["sensors"] for row in reference], [row["wall_scans_hz"] for row in reference],
                 ":", color="#7048a3", label="Isaac RTX 5090")
    axes[0].set_ylim(min([9.5] + [row["wall_scans_hz_range"][0] - 0.1 for row in active]), 10.25)
    axes[0].legend(loc="lower left", fontsize=8)
    axes[1].axhline(1, color="#aa5500", linestyle="--", linewidth=1)
    rtfs = [run["rtf"] for run in result["runs"]]
    axes[1].set_ylim(min(0.99, min(rtfs) - 0.005), max(1.01, max(rtfs) + 0.005))
    axes[2].set_ylim(bottom=0)
    out.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(out, dpi=160)
    plt.close(figure)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    plot(json.loads(args.result.read_text()), args.out)
