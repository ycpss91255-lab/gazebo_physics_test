import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.result.read_text())
    lanes = data["measurements"]["lanes"]
    dt = data["params"]["dt_s"]
    fig, axes = plt.subplots(2, 2, figsize=(12, 7), layout="constrained")
    fig.suptitle("Arm readback   /   DART and Bullet Featherstone", fontsize=17, weight="bold")
    for (name, lane), color, style in zip(lanes.items(), ["#006baa", "#cb4800"], ["-", "--"], strict=True):
        label = "DART" if name == "dart" else "Bullet Featherstone"
        for column, point in enumerate(lane["tracking"][1:]):
            sine = column == 0
            rows = [row for row in point["trace"] if (row[0] > 35000 if sine else row[0] <= 150)]
            t = [row[0]*dt - 3.5 if sine else row[0]*dt*1000 for row in rows]
            for i, unit in enumerate(["Position (rad)", "Velocity (rad/s)"]):
                ax = axes[i, column]
                if name == "dart":
                    ax.plot(t, [row[1+i] for row in rows], color="#333333", label="Command", lw=1.4)
                ax.plot(t, [row[3+i] for row in rows], style, color=color, label=label, lw=2)
                ax.set_ylabel(unit)
                ax.grid(alpha=.2)
                ax.margins(x=.015)
                ax.set_xlabel("Time since sine start (s)" if sine else "Time since step (ms)")
    axes[0, 0].set_title("Sine tracking   ·   K = 5,000 Nm/rad")
    axes[0, 1].set_title("Step response   ·   K = 50,000 Nm/rad")
    axes[0, 1].legend(loc="lower right")
    fig.savefig(args.output, dpi=150)


if __name__ == "__main__":
    main()
