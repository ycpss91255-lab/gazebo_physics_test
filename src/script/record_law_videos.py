"""Record representative Gazebo law cases with ogre2 and timestamped probe telemetry."""

import argparse
from bisect import bisect_left
from dataclasses import dataclass
from fractions import Fraction
from functools import partial
from hashlib import sha256
import json
import math
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import patch
import xml.etree.ElementTree as ET

import exp_drive_precision_load as loaded_drive
import exp_planar_drive as planar
import exp_planar_cmd_vel as planar_cmd_vel

from common import attachments, b220_teleport, drive, interaction, kinematic, modela, schema, visual
from common.l2 import target
from common.probe import ROOT, World, box

ITEMS = ("P0", "A-212", "A-227", "A-216", "A-219", "A-189", "B-215", "B-218",
         "B-220", "B-220-engines", "C-221", "C-221-artic", "C-229", "D1", "D2", "D1-viz", "209", "94", "A-212-load", "planar-drive", "planar-cmd-vel")
FPS = 60
SIZE = (864, 486)
PALETTE = (".08 .44 .95 1", "1 .34 .06 1", ".2 .82 .62 1")


@dataclass(frozen=True)
class Shot:
    run: object
    aim: tuple
    offset: tuple
    metrics: tuple
    telemetry: object
    run_index: int = 0
    title: str = ""
    window: tuple | None = None
    camera_rate: int = 2 * FPS


def sample_for_stamp(rows, stamp, dt):
    step = round(stamp / (1e9 * dt))
    if not 1 <= step <= len(rows) or rows[step - 1][0] != step:
        raise ValueError(f"camera stamp {stamp} ns has no physics sample at step {step}")
    return rows[step - 1]


def frame_times(start, end):
    start, end = Fraction(str(start)), Fraction(str(end))
    return [start + Fraction(index, FPS) for index in range(int((end - start) * FPS))]


def camera_frames(paths, start, end):
    stamps = [int(path.stem) for path in paths]
    if not stamps:
        raise ValueError("camera produced no frames")
    last = None
    for time in frame_times(start, end):
        target = round(time * 1_000_000_000)
        index = min(bisect_left(stamps, target), len(stamps) - 1)
        if index > 0 and target - stamps[index - 1] <= abs(stamps[index] - target):
            index -= 1
        stamp = stamps[index]
        if stamp == last or abs(stamp - target) > 1_000_000_000 / FPS:
            raise ValueError(f"missing camera frame at {float(time):.6f} s (nearest {stamp} ns)")
        last = stamp
        yield paths[index], float(time)


def metric(label, path, unit):
    return label, path.split("."), unit


def lookup(data, path):
    for key in path:
        data = data[int(key)] if isinstance(data, list) else data[key]
    return data


def result_hud(metrics, actual, reference):
    captions, comparisons = [], {}
    for label, path, unit in metrics:
        value, expected = lookup(actual, path), lookup(reference, path)
        matches = math.isclose(value, expected, rel_tol=1e-3, abs_tol=1e-6)
        captions.append(f"{label} {value:.5g} {unit}")
        comparisons[label] = dict(run=value, json=expected, unit=unit, matches=matches)
    return "   |   ".join(captions), comparisons


def decorate(world):
    """Add visual-only color and fixture glyphs without changing collisions or inertias."""
    for index, text in enumerate(world.models):
        model = ET.fromstring(text)
        name = model.attrib["name"]
        for link_index, link in enumerate(model.iter("link")):
            color = PALETTE[link_index % len(PALETTE)]
            if name.startswith(("cube", "payload", "child", "pusher")):
                color = PALETTE[1]
            if name == "ground":
                color = ".38 .43 .52 1"
            if link.find("visual") is None and link.attrib["name"] not in {"axis_x", "axis_y"}:
                glyph = ET.fromstring('<visual name="recorder_glyph"><geometry>' +
                                      box(".14 .14 .12") + "</geometry></visual>")
                link.append(glyph)
            for appearance in link.findall("visual"):
                if appearance.find("material") is None:
                    mat = ET.SubElement(appearance, "material")
                    ET.SubElement(mat, "ambient").text = color
                    ET.SubElement(mat, "diffuse").text = color
        world.models[index] = ET.tostring(model, encoding="unicode")


def bodies_x(indices, origins, bodies):
    return "   |   ".join(f"{label} dx={bodies[i][0] - origin:+.3f} m"
                         for (i, label), origin in zip(indices, origins))


def joint_hud(*labels):
    return lambda _, joints, bodies: "   |   ".join(
        f"{label}={joints[i][0]:+.5f} {unit}" for i, label, unit in labels)


def body_hud(*entries):
    return lambda _, joints, bodies: bodies_x([(i, label) for i, label, _ in entries],
                                            [origin for _, _, origin in entries], bodies)


def planar_contact_hud(_, joints, bodies):
    x, y, z = bodies[0][:3]
    contact = "contact" if bodies[0][8] else "airborne"
    return f"x={x:+.3f} m   y={y:+.3f} m   center z={z * 1000:.1f} mm   |   {contact}"


def carry_hud(warmup, time, joints, bodies):
    return (f"Motion clock {max(0, time-warmup):.3f} s"
            f"   |   Payload x={bodies[1][0]:.3f} m   z={bodies[1][2]:.3f} m")


def tracking_hud(time, joints, bodies):
    command = .5 if time < 3 else .5 * math.sin(math.pi * (time - 3.5)) if time >= 3.5 else 0
    return f"Step/sine command {command:+.4f} rad   |   Joint angle {joints[0][0]:+.4f} rad"


def carry_case(recipe, mu, speed, duration):
    return kinematic.carry_measure([(recipe, mu, speed)], 1, duration)[0]


def carry_shots(item, reference, event_clock):
    if item == "P0":
        cases = [(reference["pairs"][i], 2) for i in (2, 6)]
    else:
        bracket = reference["thresholds"][1]
        speeds = (bracket["carried_max_v"], bracket["failed_min_v"])
        cases = [(next(point for point in reference["pairs"]
                       if point["mu"] == .5 and point["commanded_velocity_mps"] == speed), 5)
                 for speed in speeds]
        if event_clock:
            cases = cases[1:]
    for ref, duration in cases:
        speed, recipe = ref["commanded_velocity_mps"], ref["recipe"]
        metrics = (metric("Final payload travel", "payload_travel_m", "m"),
                   metric("Final payload height", "payload_final_z_m", "m"))
        if event_clock:
            metrics = (metric("Footprint loss", "travel_history.full_footprint_loss.time_s", "s"),
                       metric("Contact loss", "travel_history.top_contact_loss.time_s", "s"),
                       metric("First fall", "travel_history.first_fall.time_s", "s"))
        title = f"{recipe} carrier   |   friction {ref['mu']}   |   speed {speed:.4g} m/s"
        aim = (1.4, 0, .55) if duration == 5 else (.5, 0, .55)
        offset = (0, -5.5, 2.3) if duration == 5 else (1.3, -3.8, 1.9)
        window = (0, 2.75) if duration == 5 else None
        yield Shot(partial(carry_case, recipe, ref["mu"], speed, duration), aim, offset, metrics,
                   partial(carry_hud, 1), title=title, window=window), ref


def teleport_case(configuration, ref):
    world = b220_teleport.TeleportWorld(**b220_teleport.CONFIGURATIONS[configuration])
    return b220_teleport.summarize(world, world.run(), isaac_displacement=ref)[0]


def interaction_case(mode, stiffness=10000):
    world, command, points = interaction.setup(stiffness, mode, lanes=("noFF",))
    samples = world.run()
    commands = [target(command, step * world.dt) for step, _, _ in samples]
    if mode == "push":
        result = interaction.push_points(samples, commands, points, stiffness, world.dt, interaction.WARMUP)
    else:
        result = interaction.carry_points(samples, commands, points, stiffness, world.dt, False)
    return {"points": result}


def record_load_precision():
    return {"points": loaded_drive.data(loaded_drive.build_world().run())}


def load_gap_hud(time, joints, bodies):
    stiff = loaded_drive.payload_gap_mm(*bodies[:2])
    soft = loaded_drive.payload_gap_mm(*bodies[2:4])
    return f"Payload gap   |   100 kN/m {stiff:+.3f} mm   |   5 kN/m {soft:+.3f} mm"


def record_planar_drive():
    world, targets = planar.build_world()
    return {"cases": planar.summarize(world.run(), targets)}


def regular_shot(item):
    choices = {
        "A-212": Shot(lambda: drive.a212()[1], (0, 0, .34), (1.1, -2.2, .8),
                      (metric("Settled droop", "points.0.droop_mm", "mm"),
                       metric("mg/k", "points.0.predicted_mm", "mm")),
                      joint_hud((0, "Lift position", "m")), title="10 kg lift  |  5000 N/m"),
        "A-227": Shot(lambda: drive.a227()[1], (0, 0, .5), (1.2, -3.0, 1.2),
                      (metric("Tip sag", "chain.cumulative_tip_error_mm", "mm"),
                       metric("Sum of mg/k", "chain.sum_of_predicted_mm", "mm")),
                      joint_hud((0, "Lower joint", "m"), (1, "Middle joint", "m"), (2, "Upper joint", "m")),
                      title="Three linked 5 kg masses", window=(11.5, 16)),
        "A-216": Shot(lambda: drive.tracking_run(500), (0, 0, .2), (.55, -.8, 1.6),
                      (metric("Sine RMS error", "sine.rms_tracking_error_mrad", "mrad"),
                       metric("ODE reference", "ref.rms_mrad", "mrad")),
                      tracking_hud, title="500 N m/rad hinge"),
        "A-219": Shot(lambda: drive.a219()[1], (0, 4, -.55), (9.7, -1.2, 3.8),
                      (metric("49.05 N cap settles at", "effort_clamp.points.2.settled_position_m", "m"),
                       metric("Inferred force", "effort_clamp.points.2.applied_drive_force_N", "N")),
                      joint_hud((0, "High cap", "m"), (1, "117.72 N", "m"), (2, "49.05 N", "m")),
                      title="Effort caps under a 98.1 N load", window=(0, 5)),
        "A-189": Shot(lambda: drive.a189()[1], (0, 2, .2), (6.0, -.5, 2.8),
                      (metric("K effective / configured", "dynamic.1.ratio_K_eff", ""),
                       metric("Effective angular stiffness", "dynamic.1.K_eff", "N m/rad")),
                      joint_hud((0, "800 N m/rad", "rad"), (1, "180 N m/rad", "rad")),
                      title="1 N m load on revolute joints", window=(0, 3)),
        "B-215": Shot(lambda: kinematic.b215()[1], (4.5, 0, 1), (0, -8.5, 4),
                      (metric("Leaf maximum pose error", "lanes.0.shapes.0.max_position_error_m", "m"),
                       metric("Leaf maximum angle error", "lanes.0.shapes.0.max_angle_error_deg", "deg")),
                      body_hud((0, "Leaf", 0), (4, "Base", 6), (6, "Cylinder", 9)),
                      title="G2 velocity-bearing carriers under contact"),
        "B-220": Shot(lambda: kinematic.b220()[1], (1.2, 2, .35), (4.7, -6.8, 5),
                      (metric("Velocity cube travel", "lanes.0.cube.displacement_m", "m"),
                       metric("Teleport cube travel", "lanes.1.cube.displacement_m", "m")),
                      body_hud((1, "G2 cube", 1), (3, "Teleport cube", 1)),
                      title="DART · G2 velocity vs static pose command"),
        "C-229": Shot(lambda: attachments.arm()[1], (1.15, 4, .3), (0, -4.8, 1.6),
                      (metric("Peak deflection", "revolute.1.peak_dev_accel_rad", "rad"),
                       metric("Base / arm follow ratio", "revolute.1.follow_ratio", "")),
                      joint_hud((2, "Base travel", "m"), (3, "Hinge angle", "rad")),
                      title="5 m/s² accelerating base  |  1000 N m/rad hinge"),
        "D2": Shot(partial(interaction_case, "carry"), (2.3, 0, .45), (0, -7.6, 3.2),
                   (metric("Payload travel", "points.0.payload.travel_m", "m"),
                    metric("Final lag", "points.0.payload.lag_mm", "mm"),
                    metric("Peak carrier error", "points.0.carrier.err_max_mm", "mm")),
                   body_hud((0, "Carrier", 0), (1, "Payload", 0)), title="10 kN/m · no feed-forward"),
        "A-212-load": Shot(record_load_precision, (0, .45, .32), (2.1, -1.65, 1.2),
                           (metric("100 kN/m steady gap", "points.0.payload_gap_mm", "mm"),
                            metric("5 kN/m steady gap", "points.1.payload_gap_mm", "mm")),
                           load_gap_hud,
                           title="10 kg payload on each lift", window=(0, 4), camera_rate=FPS),
        "planar-drive": Shot(record_planar_drive, (1, 1.5, 0), (2, -3.8, 5),
                             (metric("Straight error", "cases.0.position_error_m", "m"),
                              metric("Arc error", "cases.1.position_error_m", "m")),
                             joint_hud((0, "Straight x", "m"), (3, "Arc x", "m"), (5, "Arc yaw", "rad")),
                             title="Straight translation and body-frame arc", window=(.05, 4)),
        "94": Shot(lambda: modela.measure()[1], (4.2, .3, .2), (0, -10, 10),
                   (metric("Pallet travel", "pallet_displacement_m", "m"),
                    metric("Chassis tracking error (joints)", "chassis.track_pos_max_m", "m")),
                   body_hud((0, "Forklift", 0), (-1, "Pallet", 3.5)), title="Model A forklift primitive scene", window=(2, 30), camera_rate=FPS),
    }
    return choices[item]


def capture(shot, directory):
    run = World.run
    recorded = []
    calls = 0

    def capture_run(world, **kwargs):
        nonlocal calls
        index = calls
        calls += 1
        if index != shot.run_index:
            return run(world, **kwargs)
        decorate(world)
        eye = tuple(a + b for a, b in zip(shot.aim, shot.offset))
        visual.camera(world, directory, eye, shot.aim, SIZE, .85,
                      0 if world.dt >= 1 / FPS else shot.camera_rate, stamped=True)
        world.camera_output = directory
        kwargs.update(headless_rendering=True, timeout=900)
        rows = run(world, **kwargs)
        recorded.append((world.dt, rows))
        return rows

    with patch.object(World, "run", capture_run):
        record = shot.run()
    (dt, rows), = recorded
    paths = sorted(directory.glob("*.ppm"), key=lambda path: int(path.stem))
    start, end = shot.window or (0, len(rows) * dt)
    if "command_start_sim_s" in record:
        end = record["command_start_sim_s"] + planar_cmd_vel.DURATION
    end = min(end, len(rows) * dt)
    frames = []
    for path, time in camera_frames(paths, start, end):
        stamp = int(path.stem)
        _, joints, bodies = sample_for_stamp(rows, stamp, dt)
        frames.append((path, time, shot.telemetry(stamp / 1e9, joints, bodies)))
    return record, frames


def encode(frames, movie):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS),
                    "-i", str(frames / "%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", str(movie)], check=True)


def footage(item, shots, temp, movie):
    from PIL import Image, ImageDraw, ImageFont

    font_dir = Path("/usr/share/fonts/truetype/dejavu")
    font = ImageFont.truetype(str(font_dir / "DejaVuSans.ttf"), 17)
    heading = ImageFont.truetype(str(font_dir / "DejaVuSans-Bold.ttf"), 22)
    comparisons = {}
    environments = {}
    capture_dirs = [temp / f"camera-{i}" for i in range(len(shots))]
    for folder in capture_dirs:
        folder.mkdir()
    tracks = []
    for (shot, reference), folder in zip(shots, capture_dirs):
        actual, frames = capture(shot, folder)
        caption, metrics = result_hud(shot.metrics, actual, reference)
        if item == "planar-cmd-vel":
            environments[shot.title] = actual["run_env"]
            metrics.update(command_start_sim_s=actual["command_start_sim_s"],
                           command_contact_samples=actual["command_contact_samples"],
                           source_frames=[dict(stamp_ns=int(path.stem), sha256=sha256(path.read_bytes()).hexdigest())
                                          for path, _, _ in frames])
        comparisons[shot.title] = metrics
        tracks.append((shot, caption, frames))
    index = 0
    sources = []
    for shot, caption, frames in tracks:
        for path, time, telemetry in frames:
            if item == "D1":
                sources.append(dict(frame=index, case=shot.title, display_time_s=time,
                                    source_stamp_ns=int(path.stem), sha256=sha256(path.read_bytes()).hexdigest()))
            with Image.open(path) as source:
                image = source.convert("RGB")
            if visual.statistics(image)["lum_span"] < 20:
                raise RuntimeError(f"camera image is blank: {path}")
            canvas = Image.new("RGB", (SIZE[0], SIZE[1] + 112), "#152238")
            canvas.paste(image, (0, 48))
            draw = ImageDraw.Draw(canvas)
            draw.text((18, 10), f"{item}  |  {shot.title}", font=heading, fill="white")
            draw.text((18, SIZE[1] + 54), f"Sim {time:.3f} s   |   {telemetry}", font=font, fill="white")
            draw.text((18, SIZE[1] + 80), caption, font=font, fill="#ace6ff")
            canvas.save(temp / f"{index:04}.png")
            index += 1
    if sources:
        if len({frame["sha256"] for frame in sources}) != len(sources):
            raise RuntimeError("Duplicate D1 source camera frames")
        comparisons["source_frames"] = sources
    encode(temp, movie)
    return comparisons, environments


def visual_footage(item, reference, temporary, movie):
    if item == "D1-viz":
        from PIL import Image

        def record_ramp(k, directory):
            for index, (path, _) in enumerate(camera_frames(sorted(directory.glob("*.ppm"), key=lambda path: int(path.stem)), 1, 6)):
                with Image.open(path) as image:
                    image.resize((640, 360)).save(temporary / f"{int(k)}-{index:04}.png")

        with patch.object(visual, "artifact_directory", return_value=temporary), \
             patch.object(visual, "relative", side_effect=str):
            _, record, _, _ = visual.viz(record_ramp=record_ramp)
        actual = [row["gap_px"] for row in record["frames"] if row["k"] == 1e4 and row["steady"] and row["in_contact"]]
        expected = [row["gap_px"] for row in reference["frames"] if row["k"] == 1e4 and row["steady"] and row["in_contact"]]
        if not actual:
            raise RuntimeError("D1-viz has no steady contact images")
        gap = f"{min(actual):.2g}" if min(actual) == max(actual) else f"{min(actual):.2g}-{max(actual):.2g}"
        subprocess.run(["ffmpeg", "-v", "error", "-y",
                        "-framerate", str(FPS), "-i", str(temporary / "10000-%04d.png"),
                        "-framerate", str(FPS), "-i", str(temporary / "1000000-%04d.png"),
                        "-filter_complex", "hstack,pad=1280:416:0:56:0x152238,"
                        f"drawtext=font=DejaVu Sans:text='10 kN/m  |  {gap} native px contact gap':"
                        "fontcolor=white:fontsize=23:x=20:y=16,"
                        "drawtext=font=DejaVu Sans:text='1 MN/m  |  Near-flush command reference':"
                        "fontcolor=white:fontsize=23:x=660:y=16",
                        "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(movie)], check=True)
        return {"low-gain steady in-contact pixel gaps": dict(run=actual, json=expected,
                matches=len(actual) == len(expected) and bool(actual) and
                all(abs(a-b) <= .5 for a, b in zip(actual, expected)))}

    from PIL import Image, ImageDraw, ImageFont

    with patch.object(visual, "artifact_directory", return_value=temporary), \
         patch.object(visual, "relative", side_effect=str):
        _, record, _, _ = visual.visual_metric()
    caption, comparison = result_hud((metric("Scene boxes", "inventory.cubes", ""),
                                      metric("Camera", "inventory.cameras", ""),
                                      metric("Forklift pieces", "parts_count", "")),
                                     dict(record, parts_count=len(record["parts"])),
                                     dict(reference, parts_count=len(reference["parts"])))
    with Image.open(temporary / "209-frame.png") as source:
        image = source.convert("RGB")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, image.width, 86), fill="#152238")
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    draw.text((22, 12), "#209  |  Static forklift visual acceptance scene", font=font, fill="white")
    draw.text((22, 46), caption, font=font, fill="#ace6ff")
    image.save(temporary / "still.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(temporary / "still.png"),
                    "-t", "8", "-r", str(FPS), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", str(movie)], check=True)
    return comparison


def load_reference(item):
    if item == "B-220-engines":
        name = "B-220-teleport"
    else:
        name = item
    record = json.loads((ROOT / "test/results" / f"{name}.json").read_text())
    return record.get("measurements", record)


def seam_hud(index, time, joints, bodies):
    anchor, child = bodies[2 * index:2 * index + 2]
    return f"10 kg payload seam give {1000 * (anchor[2] - .6 - child[2]):.3f} mm"


def selected_shots(item, reference, event_clock=False):
    if item in ("P0", "B-218"):
        return list(carry_shots(item, reference, event_clock))
    if item == "D1":
        return [
            (Shot(partial(interaction_case, "push", stiffness), (1.2, .1, .35), (0, -4.4, 1.7),
                  (metric("Contact back-off", "points.0.cube.contact_backoff_mm", "mm"),
                   metric("Cube travel", "points.0.cube.displacement_m", "m")),
                  body_hud((0, "Loaded pusher", 0), (1, "Cube", 1)),
                  title=f"{stiffness:,.0f} N/m · no feed-forward", window=(1.05, 6)),
             {"points": [next(case for case in reference["points"]
                              if case["stiffness"] == stiffness and case["drive_lane"] == "noFF")]})
            for stiffness in (min(interaction.STIFFNESSES), max(interaction.STIFFNESSES))
        ]
    if item == "B-220-engines":
        shots = []
        for config in ("dart-1ms", "bullet-featherstone-1ms"):
            ref = next(trial["lanes"][0] for trial in reference["trials"] if trial["configuration"] == config)
            shot = Shot(partial(teleport_case, config, reference["isaac_displacement_m"]),
                        (1.25, 0, .35), (0, -4.3, 1.7),
                        (metric("Static teleport cube travel", "cube_displacement_m", "m"),),
                        body_hud((1, "Cube", 1)), title=config)
            shots.append((shot, ref))
        return shots
    if item == "C-221-artic":
        return [(Shot(lambda: attachments.weld(isaac_matched=True, artic=True)[1],
                      (1, 9, 1.7), (0, -4.4, 1.1),
                      (metric("Peak seam give", "lanes.3.motion_give_max_m", "m"),
                       metric("Follow ratio", "lanes.3.follow_ratio", "")),
                      partial(seam_hud, 3), title="1000 kg floating base and fixed child",
                      window=(.05, 5.5)), reference)]
    if item == "planar-cmd-vel":
        return [
            (Shot(lambda command=command: planar_cmd_vel.run_case(command),
                  (1, .75, .1), (.5, -4, 2),
                  (metric("Position error", "position_error_m", "m"),
                   metric("Heading error", "heading_error_rad", "rad")),
                  planar_contact_hud, title=f"{name} via ROS 2 /cmd_vel",
                  window=(.05, 5)), reference["cases"][index])
            for index, (name, command) in enumerate(planar_cmd_vel.CASES)
        ]
    if item == "C-221":
        return [
            (Shot(lambda: attachments.weld()[1], (1, 3 * lane, 1.7), (0, -4.3, 1.5),
                  (metric("Static seam give", f"lanes.{lane}.static_give_mean_m", "m"),
                   metric("Follow ratio", f"lanes.{lane}.follow_ratio", "")),
                  partial(seam_hud, lane), title=title), reference)
            for lane, title in ((1, "10 kg detachable fixed joint"),
                                (9, "10 kg spring control  |  10 kN/m  |  predicted give 9.81 mm"))
        ]
    if item == "A-216":
        reference = reference["stiffness_sweep"][0]
    return [(regular_shot(item), reference)]


def frame_review_times(item, duration, event_clock):
    if item in {"P0", "B-218", "B-220-engines", "C-221"} and not event_clock:
        return duration * 3 / 8, duration * 7 / 8
    return duration / 4, duration * 3 / 4


def record_item(item, output, event_clock=False):
    reference = load_reference(item)
    movie = output / (("gazebo_physics_test-6" if event_clock else item) + ".mp4")
    print(f"Recording {item}", flush=True)
    with TemporaryDirectory(prefix="law-video-") as path:
        temp = Path(path)
        environments = {}
        if item in ("D1-viz", "209"):
            checks = visual_footage(item, reference, temp, movie)
        else:
            checks, environments = footage(item, selected_shots(item, reference, event_clock), temp, movie)
    probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=codec_name,avg_frame_rate,nb_frames:format=duration", "-of", "json", str(movie)]))
    duration = float(probe["format"]["duration"])
    stream = probe["streams"][0]
    if (stream["codec_name"] != "h264" or Fraction(stream["avg_frame_rate"]) != FPS
            or int(stream["nb_frames"]) != round(duration * FPS) or movie.stat().st_size > 9_500_000):
        raise RuntimeError(f"invalid attachment: {movie}")
    for number, time in enumerate(frame_review_times(item, duration, event_clock), 1):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(time), "-i", str(movie), "-frames:v", "1",
                        str(output / f"{movie.stem}-{number}.png")], check=True)
    proof = dict(duration_s=duration, checks=checks, run_env=schema.run_env())
    if environments:
        proof["run_env"].update(cases=environments, ros_automatic_discovery_range="LOCALHOST")
    if item in ("planar-cmd-vel", "D1"):
        progress = subprocess.check_output([
            "ffmpeg", "-v", "error", "-nostats", "-progress", "pipe:1", "-i", str(movie),
            "-vf", "mpdecimate=hi=0:lo=0:frac=0", "-fps_mode", "passthrough", "-f", "null", "-",
        ], text=True)
        kept = int([line.partition("=")[2] for line in progress.splitlines() if line.startswith("frame=")][-1])
        if kept != int(stream["nb_frames"]):
            raise RuntimeError(f"duplicate encoded frames in {movie}")
        proof.update(ffprobe=probe, mpdecimate=dict(filter="hi=0:lo=0:frac=0", frames_kept=kept),
                     video_sha256=sha256(movie.read_bytes()).hexdigest())
    (output / f"{movie.stem}.json").write_text(json.dumps(proof, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--item", choices=ITEMS, action="append")
    parser.add_argument("--event-clock", action="store_true", help="Record the B-218 motion-origin event clock")
    args = parser.parse_args()
    if args.event_clock and args.item:
        parser.error("--event-clock selects B-218 by itself")
    for program in ("ffmpeg", "ffprobe"):
        if not shutil.which(program):
            parser.error(f"{program} is required")
    args.out.mkdir(parents=True, exist_ok=True)
    for item in (("B-218",) if args.event_clock else args.item or ITEMS):
        record_item(item, args.out, args.event_clock)


if __name__ == "__main__":
    main()
