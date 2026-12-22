"""Plot D1 push samples and the available historical Isaac loaded-plate trace."""

import argparse
import gzip
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def load_result(path):
    result = json.loads(path.read_text())
    sidecars = {}
    for case in result["measurements"]["points"]:
        trace = case["time_series"]
        if "path" not in trace:
            continue
        if trace["path"] not in sidecars:
            with gzip.open(path.parent / trace["path"], "rt") as stream:
                sidecars[trace["path"]] = json.load(stream)
        case["time_series"] = sidecars[trace["path"]][trace["case_index"]]["time_series"]
    return result


def plot(result, isaac, output):
    points = result["measurements"]["points"]
    reference = {case["stiffness"]: case["frames"] for case in isaac["per_k"].values()}
    params = result["params"]
    start = params["warmup_s"]
    end = start + params["sweep_s"]
    output.mkdir(parents=True, exist_ok=True)

    for gain in sorted({case["stiffness"] for case in points}):
        by_feed_forward = {case["feed_forward"]: case for case in points if case["stiffness"] == gain}
        fig, axes = plt.subplots(2, 2, figsize=(12, 6), sharex=True, layout="constrained")
        fig.suptitle(f"D1 · Native spring at 1/60 s · {gain:,.0f} N/m")
        for column, feed_forward in enumerate((False, True)):
            case = by_feed_forward[feed_forward]
            trace = case["time_series"]
            time = np.array(trace["time_s"])
            command = np.array(trace["command_x_m"])
            free = np.array(trace["control_plate_x_m"])
            loaded = np.array(trace["plate_xyz_m"])[:, 0]
            contact = np.array(trace["plate_cube_contact"])
            lag_axis, backoff_axis = axes[:, column]
            lag_axis.set_title(f"Feed-forward {'on' if feed_forward else 'off'}")
            lag_axis.plot(time, 1000 * (command - free), label="Gazebo unloaded", color="#0068a0")
            lag_axis.plot(time, 1000 * (command - loaded), label="Gazebo loaded", color="#bc5500")
            lag_axis.hlines(case["control"]["predicted_lag_mm"], start, end,
                            color="#1e7452", linestyle=":", label="Following-lag law")
            if gain in reference:
                samples = reference[gain]
                lag_axis.plot([s["t_s"] for s in samples],
                              [1000 * (s["cmd_x_m"] - s["actual_x_m"]) for s in samples],
                              "o--", color="#6e5d8d", markersize=3, label="Isaac loaded (historical)")
            backoff_axis.plot(time, 1000 * (free - loaded), color="#0068a0",
                              label="Unloaded minus loaded")
            edges = np.r_[time[0], (time[1:] + time[:-1]) / 2, time[-1]]
            boundaries = np.flatnonzero(np.diff(np.r_[False, contact, False]))
            for index, (first, last) in enumerate(boundaries.reshape(-1, 2)):
                backoff_axis.axvspan(edges[first], edges[last], color="#bc5500", alpha=.12,
                                     label="Plate–cube contact" if index == 0 else None)
            prediction = case["cube"]["predicted_backoff_mm"]
            backoff_axis.hlines(prediction, start, end, color="#1e7452", linestyle=":",
                                label=f"F/k = {prediction:.4g} mm")
            linear_threshold = 2 * prediction
            backoff_axis.set_yscale("symlog", linthresh=linear_threshold)
            bottom, top = backoff_axis.get_ylim()
            ticks = [tick for tick in backoff_axis.get_yticks()
                     if bottom <= tick <= top and (tick == 0 or abs(tick) >= linear_threshold)]
            backoff_axis.set_yticks(ticks)
            lag_axis.set_ylabel("Following lag (mm)")
            backoff_axis.set_ylabel("Contact back-off (mm, symlog)")
            backoff_axis.set_xlabel("Simulation time (s)")
            for axis in (lag_axis, backoff_axis):
                axis.set_xlim(0, time[-1])
                axis.grid(alpha=.22)
                axis.legend(fontsize=8, loc="upper right")
        fig.savefig(output / f"D1-timeseries-{gain:.0f}.png", dpi=135)
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("isaac", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    plot(load_result(args.result), json.loads(args.isaac.read_text()), args.output)
