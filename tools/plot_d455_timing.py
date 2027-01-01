import argparse
import json
from pathlib import Path

from matplotlib.figure import Figure


def plot(directory, output):
    report = json.loads((directory / "d455-video.json").read_text())
    env, proof = report["run_env"], report["preview"]
    rows = [json.loads(line) for line in (directory / proof["desktop_source_hashes"]).read_text().splitlines()]

    def elapsed(key):
        return [(row[key] - rows[0][key]) / 1e9 for row in rows]

    sim, wall = elapsed("sim_ns"), elapsed("display_ns")
    counts = proof["distinct_screen_frames_per_wall_second"][:-1]
    fig = Figure(figsize=(10, 9), dpi=135, layout="constrained")
    fig.suptitle(f'D455 RGB + depth   /   {env["host"]}   /   {env["renderer"]}', weight="bold", fontsize=15)
    pace, cadence, gaps, load = fig.subplots(4)
    for axis in (pace, cadence, gaps, load):
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", alpha=.25)
    pace.plot(sim, wall, label="Screen read", color="#c64917", linewidth=3)
    pace.plot(sim, elapsed("clock_arrival_ns"), label="Clock callback", color="#174e80")
    pace.plot(sim, sim, "--", label="Real time", color="#303030")
    pace.set(xlabel="Simulation time (s)", ylabel="Elapsed wall time (s)")
    pace.legend(frameon=False, ncol=3)
    cadence.axhline(60, color="#555555", linestyle="--")
    cadence.plot(range(len(counts)), counts, "o-", color="#174e80")
    cadence.set(xticks=range(len(counts)), ylabel="Distinct screens",
                xlabel="Start of each complete wall second (s)", ylim=(0, max([60, *counts]) + 12))
    for index, count in enumerate(counts):
        cadence.annotate(str(count), (index, count), xytext=(0, 6), textcoords="offset points", ha="center")
    gaps.plot(wall[1:], [(b - a) * 1000 for a, b in zip(wall, wall[1:])], color="#c64917")
    gaps.set(ylabel="Read interval (ms)", ylim=(0, None))
    samples = env["load_samples_1s"]
    load.step([(s["monotonic_ns"] - env["first_screen_read_monotonic_ns"]) / 1e9 for s in samples],
              [s["load"] for s in samples], where="post", color="#14726b", marker="o")
    load.set(ylabel="1-minute load", xlabel="Wall time since first screen read (s)", ylim=(0, None))
    for axis in (gaps, load):
        axis.set_xlim(0, wall[-1])
    fig.savefig(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    plot(args.directory, args.output)
