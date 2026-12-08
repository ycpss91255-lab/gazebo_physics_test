import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, StrMethodFormatter


def plot(result, output):
    measurements = result["measurements"]
    target = result["params"]["target_m"]
    damping = measurements["damping_control"]
    cases = [(point["stiffness_N_per_m"], 1, point["predicted_mm"], point["trace"])
             for point in measurements["points"]]
    cases.extend((damping["fixed_stiffness"], point["damping_factor"],
                  damping["predicted_mm"], point["trace"])
                 for point in damping["points"] if point["damping_factor"] != 1)

    fig, axes = plt.subplots(4, 2, figsize=(10, 11), sharex=True, layout="constrained")
    fig.suptitle("A-212 · Single-joint sag", fontsize=17)
    for axis, (stiffness, factor, predicted, trace) in zip(axes.flat, cases):
        time = [sample["time_s"] for sample in trace]
        sag = [1000 * (target - sample["position_m"]) for sample in trace]
        axis.plot(time, sag, color="#12649b", linewidth=1.6, label="Gazebo")
        axis.axhline(predicted, color="#af521d", linestyle="--", linewidth=1.1,
                     label=f"mg/k = {predicted:g} mm")
        axis.set_title(f"k = {stiffness:,} N/m · damping {factor:g}× critical", fontsize=10)
        axis.set_xscale("symlog", linthresh=0.01)
        axis.set_yscale("symlog", linthresh=predicted)
        axis.set_xlim(0, 10)
        minimum = min(sag)
        lower = minimum * 1.25 if minimum < 0 else predicted / 2
        upper = max(sag) * 1.3
        axis.set_ylim(lower, upper)
        decades = [predicted * 10**power for power in range(5)]
        ticks = [tick for tick in sorted([-value for value in decades] + [0, *decades])
                 if lower <= tick <= upper]
        axis.yaxis.set_major_locator(FixedLocator(ticks))
        axis.yaxis.set_major_formatter(StrMethodFormatter("{x:g}"))
        axis.xaxis.set_major_locator(FixedLocator([0, 0.01, 0.1, 1, 10]))
        axis.xaxis.set_major_formatter(StrMethodFormatter("{x:g}"))
        axis.grid(alpha=0.22)
        axis.legend(loc="upper right", fontsize=8)

    fig.supxlabel("Simulation time (s)")
    fig.supylabel("Sag (mm) · target minus measured joint position")
    fig.savefig(output, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    plot(json.loads(args.result.read_text()), args.output)


if __name__ == "__main__":
    main()
