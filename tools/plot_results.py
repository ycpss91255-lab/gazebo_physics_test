import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path


@dataclass
class Series:
    label: str
    x: list[float]
    y: list[float]



@dataclass
class RangeSeries(Series):
    lower: list[float]
    upper: list[float]


def d455_series(document, metric):
    curves = []
    for mode, label in (("depth", "Depth"), ("depth-rgb", "Depth + RGB")):
        cases = sorted(
            (case for case in document["cases"] if case["mode"] == mode and case.get(metric) is not None),
            key=lambda case: case["pairs"],
        )
        curves.append(RangeSeries(
            label, [case["pairs"] for case in cases],
            [case[metric]["median"] for case in cases],
            [case[metric]["min"] for case in cases],
            [case[metric]["max"] for case in cases],
        ))
    return curves


def d455_metrics(document):
    last = ("physics_wall_hz", "Physics updates", "Steps/s", 60)
    if any(case["render_vram_peak_sample_mib"] is not None for case in document["cases"]):
        last = ("render_vram_peak_sample_mib", "Sampled peak render VRAM", "MiB", None)
    return (
        ("rtf", "Real-time factor", "RTF", 1),
        ("slowest_stream_wall_hz", "Slowest stream", "Wall captures/s", 1 / document["sensor_period_s"]),
        ("gazebo_mean_cpu_cores", "Gazebo server CPU", "CPU cores", None),
        last,
    )


def render_d455(document, output, title):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    figure = Figure(figsize=(10, 7), layout="constrained")
    FigureCanvasAgg(figure)
    figure.suptitle(f"{title}\nMedian and observed min–max")
    metrics = d455_metrics(document)
    counts = sorted({case["pairs"] for case in document["cases"]})
    for axis, (metric, name, unit, reference) in zip(figure.subplots(2, 2).flat, metrics):
        for curve, color, marker in zip(d455_series(document, metric), ("#237a89", "#af521f"), ("o", "s")):
            errors = ([y - lo for y, lo in zip(curve.y, curve.lower)],
                      [hi - y for y, hi in zip(curve.y, curve.upper)])
            axis.errorbar(curve.x, curve.y, yerr=errors, marker=marker, color=color,
                          capsize=4, label=curve.label)
        if reference is not None:
            axis.axhline(reference, color="#555555", linestyle="--", linewidth=1, label="RTF 1 reference")
        axis.set(title=name, xlabel="D455 rigs", ylabel=unit, xticks=counts, xlim=(-0.15, max(counts) + 0.15),
                 ylim=(0, None))
        axis.grid(axis="y", alpha=0.25)
        axis.spines[["top", "right"]].set_visible(False)
    figure.axes[0].legend(loc="lower left", frameon=False)
    figure.savefig(output, format="png", dpi=150)

def select(value, path):
    for key in path.split("."):
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def load_series(document, path, clock, fields, filters, prefix=""):
    rows = select(document, path)
    for expression in filters:
        field, value = expression.split("=", 1)
        rows = [row for row in rows if select(row, field) == json.loads(value)]
    if len(rows) < 2:
        raise ValueError(f"{path}: no samples or fewer than two samples after filtering")
    x = [select(row, clock) for row in rows]
    if not all(math.isfinite(t) for t in x) or any(a >= b for a, b in zip(x, x[1:])):
        raise ValueError(f"{path}: sample clock must be finite and strictly increasing")
    series = []
    for field in fields:
        label, expression = field.split("=", 1)
        columns = expression.split(" - ")
        if len(columns) not in (1, 2):
            raise ValueError(f"{expression}: expected a field or a difference of two fields")
        y = [select(row, columns[0]) for row in rows]
        if len(columns) == 2:
            y = [value - select(row, columns[1]) for value, row in zip(y, rows)]
        if any(value is not None and not math.isfinite(value) for value in y):
            raise ValueError(f"{expression}: nonfinite value")
        series.append(Series(prefix + label, x, y))
    return series


def sag_series(documents):
    curves = []
    for document in documents:
        native = "measurements" in document
        result = document["measurements"] if native else document
        params = document["params"] if native else document
        engine = document["engine"].capitalize() if native else "Isaac"
        stiffness = "stiffness_N_per_m" if native else "stiffness"
        points = sorted(
            (row[stiffness], row["droop_mm"])
            for row in result["points"] if row.get("solver_health", "ok") == "ok"
        )
        if not points or any(x <= 0 or y <= 0 or not math.isfinite(x + y) for x, y in points):
            raise ValueError(f"{engine}: log-scale data must be finite and positive")
        x, y = map(list, zip(*points))
        curves.append(Series(engine, x, y))
        load = params["mass_kg"] * params["gravity"]
        prediction = Series("mg/k", x, [1000 * load / k for k in x])
        if len(curves) == 1:
            law = prediction
            reference_load = load
        elif not math.isclose(reference_load, load):
            raise ValueError("stiffness sweeps must use the same load")
    return [*curves, law]


def render(series, output, title, xlabel, ylabel, loglog):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    figure = Figure(figsize=(9, 4.5), layout="constrained")
    FigureCanvasAgg(figure)
    axes = figure.subplots()
    if loglog:
        axes.set(xscale="log", yscale="log")
    for curve in series:
        axes.plot(curve.x, curve.y, label=curve.label, marker="o" if loglog else None)
    axes.set(title=title, xlabel=xlabel, ylabel=ylabel)
    axes.legend()
    axes.grid(alpha=0.25)
    figure.savefig(output, format="png", dpi=140)


def main():
    parser = argparse.ArgumentParser(description="Plot committed physics results as PNG.")
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", required=True)
    subparsers = parser.add_subparsers(dest="mode", required=True)
    sag = subparsers.add_parser("sag", help="Plot log-log droop from A-212 result files")
    sag.add_argument("documents", type=Path, nargs="+")
    d455 = subparsers.add_parser("d455", help="Plot D455 medians with observed min–max whiskers")
    d455.add_argument("document", type=Path)
    trace = subparsers.add_parser("trace", help="Plot fields from a time-ordered sample list")
    trace.add_argument("document", type=Path)
    trace.add_argument("--rows", required=True, help="Dot-delimited path to the list")
    trace.add_argument("--clock", required=True, help="Field containing simulation time in seconds")
    trace.add_argument("--filter", action="append", default=[], help="Field=JSON value")
    trace.add_argument("--series", action="append", required=True,
                       help="Label=field or Label=command - actual")
    trace.add_argument("--unit", required=True, help="Label for the vertical axis")
    args = parser.parse_args()
    try:
        if args.mode == "sag":
            series = sag_series([json.loads(path.read_text()) for path in args.documents])
            render(series, args.output, args.title, "Stiffness (N/m)", "Droop (mm)", True)
        elif args.mode == "d455":
            render_d455(json.loads(args.document.read_text()), args.output, args.title)
        else:
            document = json.loads(args.document.read_text())
            series = load_series(document, args.rows, args.clock, args.series, args.filter)
            render(series, args.output, args.title, "Simulation time (s)", args.unit, False)
    except (ImportError, KeyError, OSError, TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
