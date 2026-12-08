"""Generate the Gazebo and Isaac comparison from their recorded results."""

import argparse
import json
from pathlib import Path

from isaac_adapter import FILES, ROOT, adapt
from common import laws
from common.schema import validate


ITEMS = {
    "P0": ("Velocity semantics", "Travel = plate travel − v²/(2μg), within 10%. Teleport travel < 5%."),
    "A-212": ("Single-joint sag", "Sag = mg/k within 2%, log slope −1 ±0.02, drift ≤0.001 mm, damping spread ≤1%."),
    "A-227": ("Serial-joint sag", "Sag = supported weight / k within 5%. Held joints move >1 mm and return within 0.05 mm."),
    "A-216": ("Trajectory tracking", "Sine RMS matches the linear ODE within 10%, with decade slope −0.5 ±0.1."),
    "A-219": ("Drive limits", "Drive force = min(mg, Fmax) within 1%. Position settles and peaks within 2 mm of the upper limit."),
    "A-189": ("Gain units", "SI read-back equals config within 10⁻⁶ relative. Load / deflection equals stiffness within 1%."),
    "B-215": ("L2 pose tracking", "Position <10⁻⁶ m, angle <10⁻⁴°, with contact on all shapes."),
    "B-218": ("L2 carry speed", "Critical speed = √(2μgL), L = 1.1 m. Carried lag = v²/(2μg), both within 10%."),
    "B-220": ("L2 push", "Geometric push 1.2 ±0.02 m, peak speed 0.36–0.48 m/s, final height 0.15 ±0.005 m."),
}

NOTES = {
    "P0": "Isaac has no standalone P0 recording. Gazebo records G2 as a diagnostic lane.",
    "A-212": "Isaac artifact (implicit drive, dt = 1/60). See [sag and damping evidence](experiments/REPRODUCE.md#a-212).",
    "A-216": "Isaac's damping ratio is 7.57 at dt = 1/60 s. Its slope describes the discretization regime.",
    "A-219": "Isaac artifact (implicit drive, dt = 1/60) for hold droop. Isaac's reported force includes the limit reaction. See [drive-limit evidence](experiments/REPRODUCE.md#a-219).",
    "A-189": "Isaac stores angular gains per degree. The table shows SI values after one conversion. The Isaac benchmark was stage-only.",
    "B-218": "Isaac's high-friction lag is short (friction-patch artifact). Its recording has no teleport lane.",
}


DEVIATIONS = {
    "A-212": "Isaac departs from static sag and damping independence.",
    "A-219": "Isaac exceeds the held-sag and low-speed tolerances.",
    "B-218": "Isaac departs from the high-friction lag law. Gazebo exceeds two teleport transfer limits.",
    "B-220": "Gazebo exceeds the loaded plate tracking and cube speed limits.",
}


def format_value(value):
    if isinstance(value, bool) or value is None:
        return str(value)
    if isinstance(value, (int, float)):
        return f"{value:.7g}"
    if isinstance(value, (tuple, list)):
        return "[" + ", ".join(map(format_value, value)) + "]"
    return str(value)


def observed(row):
    if row.get("status") == "N/A":
        return f"N/A ({row['tolerance']})"
    obs, pred = row["observed"], row["predicted"]
    value = format_value(obs)
    if all(type(number) in (float, int) for number in (obs, pred)):
        delta = (obs / pred - 1) * 100 if pred and row["tolerance"].startswith("rel") else obs - pred
        suffix = "%" if pred and row["tolerance"].startswith("rel") else ""
        value = f"{value} (Δ {delta:+.4g}{suffix})"
    return f"{value} {'✓' if row['pass'] else '✗'}"


def status(result):
    return "N/A (no recording)" if result is None else "PASS" if result["pass"] else "FAIL"


def items_by_id(result):
    if result is None:
        return {}
    rows = {}
    for row in result["laws"] + result["checks"]:
        label = row["id"]
        if result["item"] == "A-189" and label.startswith("stored_"):
            _, quantity, index = label.split("_")
            point = result["measurements"]["cases"][int(index)]
            kind = "revolute" if point["joint_kind"] == "hinge" else point["joint_kind"]
            lane = " · import" if point.get("path") == "import_path" else ""
            label = f"{kind} {point['config_K']:g} · gain {quantity}{lane}"
        rows[label] = row
    return rows


def carry_rows(gazebo, isaac):
    content = ["| μ | Predicted critical speed (m/s) | Isaac bracket (m/s) | Gazebo bracket (m/s) |",
               "|---|---|---|---|"]
    for gz, ix in zip(gazebo["measurements"]["thresholds"], isaac["measurements"]["thresholds"]):
        prediction = gz["predicted_v_crit_mps"]

        def bracket(point):
            values = [point["carried_max_v"], point["failed_min_v"]]
            delta = [(value / prediction - 1) * 100 for value in values]
            return f"{format_value(values)} ({delta[0]:+.1f}%, {delta[1]:+.1f}%)"

        content.append(f"| {gz['mu']} | {prediction:.5f} | {bracket(ix)} | {bracket(gz)} |")
    return [*content, ""]


def gain_rows(gazebo, isaac):
    refs = {(case["joint_kind"], case["config_K"]): case for case in isaac["measurements"]["cases"]
            if case["path"] == "runtime_apply_path"}
    content = ["| Gain | Configured stiffness | Isaac stored, converted to SI | Gazebo measured effective stiffness |",
               "|---|---|---|---|"]
    for point in gazebo["measurements"]["dynamic"]:
        expected = point["config_K"]
        label = point["joint_kind"]
        key = "hinge" if label == "revolute" else label
        source = refs.get((key, expected))
        si = laws.engine_gain(source["stored_K"], key) if source else None

        def reading(value):
            return f"{value:.7g} ({(value / expected - 1) * 100:+.3g}%)" if value is not None else "—"

        unit = "N·m/rad" if label == "revolute" else "N/m"
        content.append(f"| {label} | {expected:g} {unit} | {reading(si)} | {reading(point['K_eff'])} |")
    return [*content, ""]


def render():
    lines = ["# Round-one physics comparison", "",
             "Isaac Sim 6.2.0 and Gazebo Harmonic were graded with the same laws.",
             f"Isaac recording revision `{(ROOT / 'test/isaac_ref/SHA').read_text().strip()}`.",
             "Recording host AMD Ryzen 9 5950X, x86-64 Linux.", ""]
    rollup = []
    for item, (name, law) in ITEMS.items():
        path = ROOT / "test/results" / f"{item}.json"
        gazebo = json.loads(path.read_text())
        validate(gazebo)
        isaac = adapt(item) if item in FILES else None
        gz = items_by_id(gazebo)
        ix = items_by_id(isaac)
        lines.extend([f"## {item} · {name}", "", law, "",
                      f"Gazebo {gazebo['engine_version']['gz_sim']} / gz-physics "
                      f"{gazebo['engine_version']['gz_physics']} / "
                      f"{gazebo['engine_version']['physics_plugin']}, "
                      f"revision `{gazebo['git_sha']}`, recorded {gazebo['timestamp_utc']}.",
                      "", f"[Gazebo result](../test/results/{item}.json)"
                      + (f" · [Isaac recording](../{isaac['params']['source_json']})" if isaac else ""),
                      "", "| Check | Predicted · tolerance | Isaac 6.2.0 | Gazebo |",
                      "|---|---|---|---|"])
        for key in dict.fromkeys([*gz, *ix]):
            left, right = ix.get(key), gz.get(key)
            reference = right or left
            prediction = f"{format_value(reference['predicted'])} · {reference['tolerance']}"
            if left and right and left["predicted"] != right["predicted"]:
                prediction += f" (Isaac {format_value(left['predicted'])})"
            lines.append(f"| {key} | {prediction} | {observed(left) if left else '—'} | "
                         f"{observed(right) if right else '—'} |")
        lines.extend([f"| **Law pass** | | **{status(isaac)}** | **{status(gazebo)}** |", ""])
        if item == "A-189":
            lines.extend(gain_rows(gazebo, isaac))
        if item == "B-218":
            lines.extend(carry_rows(gazebo, isaac))
        if item in NOTES:
            lines.extend([NOTES[item], ""])
        if item == "B-218":
            lines.extend(["See [the pull request](https://github.com/ycpss91255-lab/gazebo_physics_test/pulls?q=head%3Afeat%2Fphysics-r1) for the camera recording.", ""])
        deviations = [engine for engine, result in (("Isaac", isaac), ("Gazebo", gazebo))
                      if result is not None and not result["pass"]]
        if deviations:
            verdict = DEVIATIONS.get(item, f"Failed checks for {', '.join(deviations)} appear above.")
        elif isaac:
            verdict = "Both engines meet the applicable laws"
        else:
            verdict = "Gazebo meets the law. Isaac has no P0 recording."
        rollup.append(f"| {item} | {status(isaac)} | {status(gazebo)} | {verdict} |")
    return "\n".join([*lines, "## Roll-up", "", "| Item | Isaac | Gazebo | Agreement |",
                      "|---|---|---|---|", *rollup, ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "doc/COMPARISON.md")
    args = parser.parse_args()
    args.out.write_text(render())
