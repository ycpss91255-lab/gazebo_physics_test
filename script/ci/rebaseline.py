import argparse
import csv
import gzip
import io
import json
from pathlib import Path

MISSING = object()


def leaves(value, path):
    if isinstance(value, dict) and value:
        for key, child in value.items():
            yield from leaves(child, f"{path}.{key}")
    elif isinstance(value, list) and value:
        for index, child in enumerate(value):
            yield from leaves(child, f"{path}[{index}]")
    else:
        yield path, value


def fields(data):
    for key in ("measurements", "trials", "cases", "groups", "pass"):
        if key in data:
            yield from leaves(data[key], key)
    for section in ("laws", "checks"):
        seen = set()
        for index, row in enumerate(data.get(section, [])):
            name = row["id"]
            if name in seen:
                name = f"{name}[{index}]"
            seen.add(name)
            yield f"{section}.{name}.index", index
            yield from leaves(row, f"{section}.{name}")


def compare(old, new):
    before, after = dict(fields(old)), dict(fields(new))
    for path in before | after:
        a, b = before.get(path, MISSING), after.get(path, MISSING)
        absolute = relative = None
        if a is MISSING or b is MISSING:
            change = "added" if a is MISSING else "removed"
        else:
            numeric = type(a) in (int, float) and type(b) in (int, float)
            if numeric:
                absolute = abs(b - a)
                relative = absolute / abs(a) if a else (None if b else 0)
            if type(a) is type(b) and a == b:
                change = ""
            elif path == "pass" or path.endswith(".pass"):
                change = "verdict"
            elif numeric and int in (type(a), type(b)):
                change = "integer"
            else:
                change = "value"
        yield path, None if a is MISSING else a, None if b is MISSING else b, absolute, relative, change


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "summary.csv").open("w") as summary:
        totals = csv.writer(summary, lineterminator="\n")
        totals.writerow(["experiment", "old_sim", "new_sim", "verdicts", "flips", "inventory", "integers", "max_abs"])
        counts = [0, 0, 0, 0]
        peak = 0
        for path in sorted(args.old.rglob("*.json")):
            name = path.relative_to(args.old)
            old = json.loads(path.read_text())
            if not isinstance(old, dict) or not any(k in old for k in ("measurements", "cases", "groups", "trials")):
                continue
            new = json.loads((args.new / name).read_text())
            sim = new["run_env"]["gz_sim"]
            if sim != "8.16.0" or sim != new["engine_version"]["gz_sim"]:
                raise ValueError(name)
            output = args.output / name.with_suffix(".csv.gz")
            output.parent.mkdir(parents=True, exist_ok=True)
            verdicts = flips = inventory = integers = maximum = 0
            with output.open("wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as stream:
                with io.TextIOWrapper(stream) as text:
                    writer = csv.writer(text, lineterminator="\n")
                    writer.writerow(["field", "old", "new", "absolute", "relative", "change"])
                    for row in compare(old, new):
                        key, a, b, absolute, _, change = row
                        writer.writerow(row)
                        if key.startswith(("laws.", "checks.")) and key.endswith(".pass") and type(a) is bool:
                            verdicts += 1
                            flips += change == "verdict"
                        inventory += change in ("added", "removed")
                        integers += change == "integer"
                        maximum = max(maximum, absolute or 0)
            stats = [verdicts, flips, inventory, integers]
            counts = [a + b for a, b in zip(counts, stats)]
            peak = max(peak, maximum)
            totals.writerow([name.with_suffix(""),
                             old.get("run_env", {}).get("gz_sim", "unrecorded"), sim,
                             *stats, maximum])
        totals.writerow(["Total", "", "", *counts, peak])


if __name__ == "__main__":
    main()
