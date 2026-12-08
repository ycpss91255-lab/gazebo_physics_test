"""Plot the 60 Hz traces from the fixed-duration Waffle Pi sweep."""

import json
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    results = Path("test/results")
    data = json.loads((results / "tb3-wheel-colliders.json").read_text())
    version = data["run_env"]["gz_sim"]
    engines = {"dart": "DART", "bullet-featherstone": "Bullet Featherstone"}
    colors = ["#0c6681", "#c14f17"]
    for travel in (True, False):
        name = "travel" if travel else "wheel-speed"
        unit = "Planar displacement (m)" if travel else "Wheel speed (rad/s)"
        fig, axes = plt.subplots(2, 3, figsize=(14, 7), sharex=True, sharey=True)
        for row, (engine, title) in enumerate(engines.items()):
            for column, variant in enumerate(("cylinder", "hull", "sphere")):
                ax = axes[row, column]
                run = next(r for r in data["measurements"] if (r["engine"], r["variant"]) == (engine, variant))
                trace = list(zip(*run["trace"]))
                t = trace[0]
                ax.set_title(f"{title}   /   {variant}", loc="left", fontsize=11)
                if travel:
                    ax.plot(t, trace[1], color=colors[0], label="Measured")
                    ax.plot(t, [s * data["law"]["travel_m"] / t[-1] for s in t],
                            color=colors[1], ls="--", label="Nominal no-slip")
                    ax.text(.04, .79, f"{trace[1][-1]:.4f} m", transform=ax.transAxes)
                else:
                    for i, side in enumerate(("Left", "Right")):
                        ax.plot(t, trace[i + 5], color=colors[i], label=side, lw=1, alpha=.85)
                    ax.axhline(data["params"]["target_rad_s"], ls="--", color="#303b49",
                               label="Target", lw=1)
                ax.grid(alpha=.18)
                ax.set_xlim(0, 10)
                if column == 0:
                    ax.set_ylabel(unit)
                if row:
                    ax.set_xlabel("Time after command (s)")
        fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", ncol=3)
        fig.text(.5, .02, f"Waffle Pi   •   Gazebo Sim {version}   •   60 Hz samples   •   Isaac time series: Isaac data pending (paused)",
                 ha="center", color="#425774")
        fig.tight_layout(rect=(0, .05, 1, .94))
        fig.savefig(results / "artifacts" / f"tb3-{name}.png", dpi=130)
        plt.close(fig)


if __name__ == "__main__":
    main()
