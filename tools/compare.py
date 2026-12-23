"""Generate the Gazebo and Isaac comparison from their recorded results."""

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.isaac_adapter import FILES, ROOT, adapt
from common.schema import passes
from tools.matched_report import _matched_table, scope_matched_notes
from common.probe import MATCHED_DRIVES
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
    "C-221": ("L2 weld", "Rigid tree and loop attachment, with spring give mg/k as a control."),
    "C-229": ("L2 base and arm", "Jointed arm follows and matches the driven-pendulum ODE. The unjointed arm stays."),
    "D1": ("L2.5 push", "Following lag 2v√(m/k) without feed-forward and zero ideally with feed-forward, contact back-off F/k, cube travel 1.2 m."),
    "D2": ("L2.5 delivery", "Payload lag <1 mm. Carrier follows the loaded ODE."),
    "D1-viz": ("D1 visualization", "Frame statistics, steady following lag and visible reference gap."),
    "#209": ("Visual and metric acceptance", "Scene inventory, pose, dimensions, projection and frame statistics."),
    "#94": ("Model A primitive stability", "Rigid chassis tracking, bounded clutter, settling and pallet engagement."),
}

NOTES = {
    "P0": "Isaac has no standalone P0 recording. Gazebo uses the same free-link pose and velocity overwrite as B-215, B-218, and B-220.",
    "A-212": "Isaac’s fit is −1.156. DART’s implicit spring at 1/60 s still gives mg/k. The PhysX-specific high-gain deviation has an unresolved cause.",
    "A-216": "Isaac's damping ratio is 7.57 at dt = 1/60 s. Its slope describes the discretization regime.",
    "A-219": "Isaac deviates on hold droop. PhysX drive behavior is a hypothesis. Its reported force includes the limit reaction.",
    "A-189": "Isaac stores angular gains per degree. The table shows SI values after one conversion. The Isaac benchmark was stage-only.",
    "B-218": "At μ = 1 the payload reaches the tipping threshold. The pinned Isaac recording has no orientation or teleport control.",
    "C-221": "Isaac's static give is at its float32 read-back floor. Gazebo measures its fixed-link tree, detachable weld and compliant spring seam.",
    "C-229": "Isaac's absolute joint-angle peaks are unexplained. The [6.0.1 unjointed trace](../test/isaac_ref/C-229-hierarchy-6.0.1.json) provides the hierarchy reference.",
    "D1": "Isaac 6.2.0 reports maximum following lag with feed-forward (FF). The 6.0.1 noFF archive lacks an unloaded control trace. Gazebo and MuJoCo report steady lag with and without FF. Isaac’s maxima cannot establish the steady contact increment.",
    "D2": "The Isaac 6.2.0 sweep uses feed-forward. Isaac’s fine-step control reduces payload lag at 1e5 and 1e6 N/m, while lag grows at 1e7 N/m. [Fine-step evidence](../test/isaac_ref/D2-fine-dt-6.0.1.json).",
    "D1-viz": "The Isaac source is a 6.0.1 render trace. Rows match stiffness K and commanded plate position x within 4 mm (10 ms at 0.4 m/s). Ranges show the matched commands. Repeated hold samples retain their timestamps. Sample times use each engine’s clock, including a 1 s Isaac warm-up, so time spreads are omitted.",
    "#209": "Ogre2 scene ambient substitutes for the Isaac dome. Colour and luminance depend on the renderer.",
    "#94": "The primitive fixed-link assembly models the unavailable Isaac USD. The pallet mass is assumed to be 15 kg.",

}


PUSH_INVESTIGATION = """### B-220 recipe investigation

All trials used the same plate, cube, friction, sweep and settle phases. The flag trial used SDF 1.11. Errors use the actual post-physics plate pose.

| Trial | Step (ms) | Plate error (m) | Cube travel (m) | Cube peak (m/s) | Outcome |
|---|---:|---:|---:|---:|---|
| Original 1 kg joint servo | 1 | 2.02451e-4 | 1.216110 | 0.602446 | Plate error and cube peak fail |
| (a) 1 kg free link with `<kinematic>true</kinematic>` | 1 | 2.04989e-4 | 1.203719 | 0.401151 | Same measured motion as the unflagged control |
| (a) Matched free-link control without the flag | 1 | 2.04989e-4 | 1.203719 | 0.401151 | Plate error fails |
| (b) Pose and velocity overwrite, 10⁶ kg, original inertia | 1 | 1.95818e-8 | 1.216110 | 0.400023 | B-220 tracked within its bands. B-215 exposed inertia and velocity-frame errors. |
| (c) Dead-beat servo, 10⁶ kg, quarter timestep | 0.25 | 3.75e-5 | 1.216259 | 0.400000 | Plate error still fails |

The A/B flag trial used identical `WorldPoseCmd`, `LinearVelocityCmd` and `AngularVelocityCmd` commands. DART gave identical measured error, displacement and peak speed with and without the flag. Its SDF construction sets mobility from model-level `Static()`. [gz-physics 7.6.0 source](https://github.com/gazebosim/gz-physics/blob/gz-physics7_7.6.0/dartsim/src/SDFFeatures.cc)

At 3.002 s in the original servo run, the plate moved at 0.602451 m/s and the cube at 0.602446 m/s. The previous tracking lag of 0.202451 mm adds 0.202451 m/s to the 0.4 m/s target in the dead-beat update at 1 ms. The spike came from servo catch-up at contact. The prescribed constant sweep and the existing speed band agree with the overwrite run.

The selected recipe resets the gravity-free link to the start-of-step pose and finite-difference velocity at each step. It uses 10⁶ kg with 10⁵ kg·m² diagonal inertia. An initial B-215 trial still showed 1.636 mm position error at half rotation because Gazebo rotates link-frame velocity commands into world coordinates. The probe now transforms the world target velocity into the current link frame before sending the command. [Gazebo Sim 8.11.0 source](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2741)
"""


def teleport_investigation(gazebo):
    controls = gazebo["measurements"]["teleport_control"]
    point = next(p for p in controls if p["mu"] == 0.5 and p["commanded_velocity_mps"] == 0.6)
    trace = point["travel_history"]
    lines = [
        "### B-218 teleport phase trace",
        "",
        "The static control sends a pose command at every step. Gazebo applies it as a free-group pose update. The plate reports zero speed in each control, and the payload stays at its starting x while the nominal footprint is fully supported. [Gazebo Sim 8.11.0 source](https://github.com/gazebosim/gz-sim/blob/gz-sim8_8.11.0/src/systems/physics/Physics.cc#L2450)",
        "",
        "The 0.6 m/s, μ = 0.5 run records the following checkpoints.",
        "",
        "| Event | Time since motion start (s) | Plate travel (m) | Payload travel (m) | Payload z (m) | Payload vx (m/s) | Pitch (°) | Plate contact |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for key, label in (("full_footprint_loss", "Nominal footprint reaches trailing edge"),
                       ("first_backward_velocity", "First vx below −0.01 m/s"),
                       ("first_fall", "Payload drops below support height"),
                       ("first_near_ground", "Payload approaches the ground"),
                       ("final_excursion", "Last constant-speed sample")):
        if key not in trace:
            continue
        event = trace[key]
        lines.append(f"| {label} | {event['time_s']:.3f} | {event['plate_travel_m']:.4f} | "
                     f"{event['payload_travel_m']:+.6f} | {event['payload_z_m']:.5f} | "
                     f"{format_value(event.get('payload_vx_mps'))} | {format_value(event.get('payload_pitch_deg'))} | "
                     f"{event['plate_reports_payload_contact']} |")
    return [*lines, "",
            "Backward motion develops as the payload tips over the moving edge, then continues through the fall and landing. The formal check uses maximum horizontal excursion during top support divided by plate travel. The complete-sweep excursion is informational.", ""]



def format_value(value):
    if isinstance(value, bool) or value is None:
        return str(value)
    if isinstance(value, (int, float)):
        return f"{value:.7g}"
    if isinstance(value, (tuple, list)):
        return "[" + ", ".join(map(format_value, value)) + "]"
    return str(value)


def observed(row):
    if row["pass"] is None:
        return f"N/A ({row['tolerance']})"
    obs, pred = row["observed"], row["predicted"]
    value = format_value(obs)
    if all(type(number) in (float, int) for number in (obs, pred)):
        delta = (obs / pred - 1) * 100 if pred and row["tolerance"].startswith("rel") else obs - pred
        suffix = "%" if pred and row["tolerance"].startswith("rel") else ""
        value = f"{value} (Δ {delta:+.4g}{suffix})"
    if type(obs) in (int, float) and isinstance(pred, (tuple, list)) and len(pred) == 2 and all(type(p) in (int, float) for p in pred):
        delta = obs - min(max(obs, pred[0]), pred[1])
        value = f"{value} (Δ to band {delta:+.4g})"
    if "full_travel_fraction" in row:
        value += f" (full sweep {100 * row['full_travel_fraction']:.3g}%)"
    return f"{value} {'✓' if row['pass'] else '✗'}"


def status(result):
    return "N/A" if result is None else "PASS" if result["pass"] else "FAIL"


def case_parameters(result, metric, index):
    item, data = result["item"], result["measurements"]
    if item in ("D1", "D2") and metric in {
        "stable", "control_lag", "cube_travel", "cube_height", "backoff",
        "payload_lag", "riding", "settle", "carrier",
    }:
        p = data["points"][index]
        return f"{p['drive_lane']}, K={p['stiffness']:g}, D={p['damping']:.9g}"
    if item == "A-189":
        if metric in ("stored_K", "stored_D", "bias_K", "effective_gain"):
            p = data["dynamic" if metric == "effective_gain" else "cases"][index]
            kind = {"hinge": "revolute", "slide": "prismatic"}.get(p["joint_kind"], p["joint_kind"])
            path = " · import" if p.get("path") == "import_path" else ""
            return f"{kind}, K={p['config_K']:g}{path}"
        if metric == "range":
            return ("lower bound", "upper bound")[index]
    if item == "A-216" and metric == "slope":
        a, b = data["stiffness_sweep"][index:index + 2]
        return f"K={a['K_Nm_per_rad']:g} to {b['K_Nm_per_rad']:g}"
    if item == "A-219" and metric in ("held", "hold_droop", "drive_force", "effort_source"):
        return f"cap={data['effort_clamp']['points'][index]['max_force_N']:g} N"
    if item == "C-221" and metric in {
        "stable", "tree_static", "tree_motion", "tree_follow", "loop_static", "loop_follow", "spring",
    }:
        p = data["lanes"][index]
        lane = p.get("lane", "default")
        if result["engine"] == "mujoco":
            lane = {"default": "impulse", "default_ramp": "ramp"}.get(lane, lane)
        if result["engine"] == "isaac":
            lane = "impulse"
        return f"{p['mechanism']}, {lane}, {p['mass_kg']:g} kg"
    if item == "C-229":
        if metric in ("follow", "ride", "residual", "stable", "peak"):
            p = data["revolute"][index]
            return f"K={p.get('config_K', p['K']):g}, acceleration={p['accel']:g} m/s²"
        if metric == "acceleration_ratio":
            p = data["accel_monotonic"][index]
            gain = p.get("config_K", p.get("K"))
            if gain is None:
                gain = data["revolute"][2 * index]["K"]
            return f"K={gain:g}"
    if item == "D1-viz" and metric in {
        "mean_lum", "nonblack_frac", "channel_std", "lum_span", "sample_time", "lag", "contact", "gap",
    }:
        p = data["frames"][index]
        return p.get("command_label", f"K={p['k']:g}, x={p['cmd_x_m']:.9g} m, t={p['t_s']:.9g} s")
    return None


def align_viz_frames(results):
    aligned = []
    samples = []
    for engine, result in enumerate(results):
        if not result or result.get("item") != "D1-viz":
            aligned.append(result)
            continue
        data = result["measurements"]
        frames = [frame.copy() for frame in data["frames"]]
        aligned.append(dict(result, measurements=dict(data, frames=frames)))
        for frame in frames:
            samples.append((frame["k"], frame["cmd_x_m"], frame["t_s"], engine, frame))

    groups = []
    for gain, x, _, engine, frame in sorted(samples, key=lambda sample: sample[:4]):
        if (not groups or gain != groups[-1][0] or x - groups[-1][1] > 0.004
                or engine in groups[-1][2]):
            groups.append((gain, x, {}))
        groups[-1][2][engine] = frame

    counts = Counter((gain, low) for gain, low, _ in groups)
    for gain, low, frames in groups:
        high = max(frame["cmd_x_m"] for frame in frames.values())
        position = f"{low:.9g}" if low == high else f"{low:.9g}–{high:.9g}"
        label = f"K={gain:g}, x={position} m"
        if counts[gain, low] > 1:
            label += f", t={next(iter(frames.values()))['t_s']:.9g} s"
        for frame in frames.values():
            frame["command_label"] = label
    return aligned


def items_by_id(result):
    if result is None:
        return {}
    rows = {}
    for row in result["laws"] + result["checks"]:
        label = row["id"]
        match = re.fullmatch(r"(.+)_(\d+)", label)
        if match:
            metric, index = match.groups()
            parameters = case_parameters(result, metric, int(index))
            if parameters is not None:
                label = f"{metric} · {parameters}"
        if (result["engine"] == "gazebo" and result["item"] == "C-221" and
                label.startswith(("loop_static ·", "tree_static ·", "tree_motion ·")) and row["observed"] < 1e-6):
            row = {**row, "observed": "< 1e-6 m (readback floor)"}
        if label in rows:
            raise ValueError(f"Duplicate {result['item']} measurement for {result['engine']}: {label}")
        rows[label] = row
    return rows


def carry_rows(gazebo, isaac):
    content = ["| μ | Predicted critical speed (m/s) | Isaac bracket (m/s) | Gazebo bracket (m/s) |",
               "|---|---|---|---|"]
    gz_points, ix_points = ({p["mu"]: p for p in result["measurements"]["thresholds"]}
                            for result in (gazebo, isaac))
    for mu in sorted(gz_points.keys() | ix_points.keys()):
        gz, ix = gz_points.get(mu), ix_points.get(mu)
        if mu >= 1:
            ix_status = "N/A (orientation unavailable)" if ix else "missing"
            gz_status = "See pitch cases above" if gz else "missing"
            content.append(f"| {mu} | N/A (tipping regime) | {ix_status} | {gz_status} |")
            continue
        prediction = (gz or ix)["predicted_v_crit_mps"]

        def bracket(point):
            if point is None:
                return "missing"
            values = [point["carried_max_v"], point["failed_min_v"]]
            delta = [(value / prediction - 1) * 100 for value in values]
            return f"{format_value(values)} ({delta[0]:+.1f}%, {delta[1]:+.1f}%)"

        content.append(f"| {mu} | {prediction:.5f} | {bracket(ix)} | {bracket(gz)} |")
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


def recording(directory, item):
    path = directory / f"{item}.json"
    if not path.exists():
        # Engines may use filesystem-friendly names for issue IDs.
        path = directory / f"{item.lstrip('#')}.json"
    if not path.exists():
        return None
    result = json.loads(path.read_text())
    validate(result)
    if "isaac-matched" not in directory.parts:
        data = result["measurements"]
        if "video_requested" in result.get("run_env", {}):
            data = dict(data, video_requested=result["run_env"]["video_requested"])
        result["laws"] = laws.grade(item, result["params"], data, result["engine"])
        result["pass"] = passes(result)
    return result


def matched_rows(item, directory, peer, isaac):
    matched = directory / "isaac-matched"
    labels = ("Gazebo native spring", "Gazebo explicit PD")
    gazebo = {label: result for label, mode in zip(labels, MATCHED_DRIVES, strict=True)
              if (result := recording(matched / mode, item)) is not None}
    if not gazebo and (legacy := recording(matched, item)) is not None:
        gazebo["Gazebo"] = legacy
    mujoco = recording(peer / "isaac-matched", item) if peer else None
    lines = []
    _matched_table(lines, isaac, mujoco, gazebo, item)
    return lines


def peer_matched_tables(directory, peer):
    # The frozen MuJoCo checkout supplies the canonical Isaac normalization.
    peer = peer.resolve()
    command = peer.parents[1] / "tools/compare.py"
    if not command.is_file():
        return None
    return json.loads(subprocess.check_output(
        [sys.executable, str(command), "--matched-json", "--results", str(peer),
         "--peer", str(directory)], cwd=peer.parents[1], text=True))


def push_teleport_report(evidence):
    if evidence is None:
        return [], None
    trials = evidence["trials"]
    reference = evidence["isaac_displacement_m"]
    lines = [
        "### B-220 pose-only teleport attempts", "",
        f"Isaac's reference displacement is {reference:.6f} m. Both carriers receive only pose commands.",
        "The non-static carrier has a mass of 10⁶ kg. Cube travel is measured from its settled position.",
        "[Gazebo measurements](../test/results/B-220-teleport.json)", "",
        "| Configuration | Step (ms) | Static carrier: cube travel (m) | Non-static carrier: cube travel (m) |",
        "|---|---:|---:|---:|",
    ]
    matches = []
    for trial in trials:
        static, dynamic = trial["lanes"]
        dt = trial["dt_s"]
        lines.append(f"| {trial['configuration']} | {dt * 1000:.6g} | "
                     f"{static['cube_displacement_m']:.6g} | {dynamic['cube_displacement_m']:.6g} |")
        matches.extend((trial, lane) for lane in trial["lanes"] if lane["within_5_percent"])
    lines.append("")
    if not matches:
        return lines, None
    trial, lane = min(matches, key=lambda match: abs(match[1]["relative_displacement_error"]))
    name = "Bullet Featherstone" if trial["configuration"].startswith("bullet-featherstone") else "DART"
    agreement = (f"Gazebo {name} {lane['carrier']} pose-only teleport matches Isaac displacement "
                 f"within 5% at {trial['dt_s'] * 1000:.6g} ms.")
    dart = next((entry for entry in trials if entry["configuration"] == "dart-1ms"), None)
    if dart:
        static = next(lane for lane in dart["lanes"] if lane["carrier"] == "static")
        displacement_um = static["cube_displacement_m"] * 1e6
        agreement += (f" The default DART pose-only lane moves the cube ~{displacement_um:.0f} µm "
                      "(engine/solver dependent).")
    if any(entry["configuration"].endswith("-60hz") for entry in trials) and not any(
        entry["configuration"].endswith("-60hz") for entry, _ in matches
    ):
        agreement += " The 60 Hz trials do not agree."
    lines.extend([agreement, ""])
    return lines, agreement


def render(peer=None, peer_sha=None):
    directory = ROOT / "test/results"
    engines = ("Isaac", "Gazebo", "MuJoCo")
    lines = ["# Physics comparison", "",
             "Simulator differences · [Isaac Sim](https://github.com/ycpss91255-lab/isaac_physics_test/blob/main/doc/SIM_DIFFERENCES.md) · [Gazebo](SIM_DIFFERENCES.md) · [MuJoCo](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/main/doc/SIM_DIFFERENCES.md)", "",
             f"Isaac recording revision `{(ROOT / 'test/isaac_ref/SHA').read_text().splitlines()[0]}`.",
             f"MuJoCo peer revision `{peer_sha or 'unavailable'}`.",
             "Gazebo and MuJoCo recording versions, source revisions, images and UTC dates appear below.",
             "Gazebo recording host AMD Ryzen 9 5950X, x86-64 Linux.", ""]
    matched_tables = peer_matched_tables(directory, peer) if peer else None
    rollup = []
    for item, (name, law) in ITEMS.items():
        gazebo = recording(directory, item)
        isaac = adapt(item) if item in FILES else None
        mujoco = recording(peer, item) if peer else None
        recordings = [isaac, gazebo, mujoco]
        rows = [items_by_id(result) for result in align_viz_frames(recordings)]
        lines.extend([f"## {item} · {name}", "", law, ""])
        for engine, result in zip(engines, recordings):
            if result:
                version = ", ".join(f"{key} {value}" for key, value in result["engine_version"].items())
                provenance = [f"revision `{result['git_sha']}`"]
                image = result.get("run_env", {}).get("image", result.get("image"))
                if image:
                    provenance.append(f"image `{image}`")
                if result["timestamp_utc"]:
                    provenance.append(result["timestamp_utc"])
                lines.append(f"{engine} {version}, {', '.join(provenance)}.")
        lines.append("")
        if gazebo:
            lines.append(f"[Gazebo result](../test/results/{item.lstrip('#')}.json)")
        if isaac:
            lines.append(f"[Isaac recording](../{isaac['params']['source_json']})")
        if mujoco:
            name = item if (peer / f"{item}.json").exists() else item.lstrip("#")
            base = f"https://github.com/ycpss91255-lab/mujoco_physics_test/blob/{peer_sha}"
            lines.append(f"[MuJoCo result]({base}/test/results/{name}.json)")
            images = mujoco["artifacts"].get("png", [])
            video = mujoco["artifacts"].get("mp4")
            if images:
                lines.append(f"[MuJoCo frame]({base}/{images[0]})")
            if video:
                lines.append(f"[MuJoCo video]({base}/{video})")
        if gazebo:
            for artifact in gazebo["artifacts"].get("png", []):
                lines.append(f"[Gazebo frame](../{artifact})")
            video = gazebo["artifacts"].get("mp4")
            if video:
                lines.append(f"[Gazebo video](../{video})")
        lines.extend(["", "| Check | Predicted · tolerance | Isaac | Gazebo | MuJoCo |", "|---|---|---|---|---|"])
        for key in dict.fromkeys(key for group in rows for key in group):
            entries = [group.get(key) for group in rows]
            reference = entries[1] or entries[2] or entries[0]
            prediction = f"{format_value(reference['predicted'])} · {reference['tolerance']}"
            cells = [observed(row) if row else "missing" for row in entries]
            lines.append("| " + " | ".join([key, prediction, *cells]) + " |")
        statuses = [status(result) for result in recordings]
        lines.extend(["| **Law pass** | | " + " | ".join(f"**{value}**" for value in statuses) + " |", ""])
        if item == "A-189" and isaac and gazebo:
            lines.extend(gain_rows(gazebo, isaac))
        if item == "B-218" and isaac and gazebo:
            lines.extend(carry_rows(gazebo, isaac))
            lines.extend(teleport_investigation(gazebo))
        if item in NOTES:
            lines.extend([NOTES[item], ""])
        agreement = laws.agreement_with_isaac(item, bool(gazebo), bool(mujoco))
        if item == "B-220":
            lines.extend([PUSH_INVESTIGATION, ""])
            if gazebo and "nonstatic_teleport" in gazebo["measurements"]:
                data = gazebo["measurements"]
                lines.extend(["| Gazebo recipe | Payload damping (1/s) | Cube travel (m) | Contact-normal impulse magnitude (N·s) | Peak x overlap (m) |",
                              "|---|---:|---:|---:|---:|"])
                for lane in (*data["lanes"], *data["damping_control"], data["nonstatic_teleport"], data["servo_control"]):
                    cells = (lane["recipe"], lane["payload_damping_per_s"], lane["cube"]["displacement_m"],
                             lane["normal_contact_impulse_Ns"], lane["max_geometric_overlap_m"])
                    lines.append("| " + " | ".join(map(format_value, cells)) + " |")
                lines.append("")
            attempts = directory / "B-220-teleport.json"
            evidence = json.loads(attempts.read_text())
            extra_rows, measured_agreement = push_teleport_report(evidence)
            lines.extend(extra_rows)
            agreement = measured_agreement or agreement
        if matched_tables is None:
            lines.extend(matched_rows(item, directory, peer, isaac))
        else:
            lines.extend(scope_matched_notes(item, matched_tables.get(item, [])))
        rollup.append("| " + " | ".join([item, *statuses, agreement]) + " |")
    return "\n".join([*lines, "## Roll-up", "", laws.ROLLUP_HEADER,
                      "|---|---|---|---|---|", *rollup, ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "doc/COMPARISON.md")
    parser.add_argument("--peer", type=Path)
    parser.add_argument("--peer-sha", help="Override the revision inferred from the peer checkout")
    args = parser.parse_args()
    peer_sha = args.peer_sha
    if args.peer and not peer_sha:
        peer_sha = subprocess.check_output(["git", "-C", str(args.peer), "rev-parse", "HEAD"], text=True).strip()
    args.out.write_text(render(args.peer, peer_sha))
