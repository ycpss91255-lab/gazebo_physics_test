"""Capture stamped Gazebo frames and compose a six-panel comparison."""

import argparse
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
from uuid import uuid4
import xml.etree.ElementTree as ET

from common.schema import run_env
from common.visual import camera
from record_law_videos import camera_frames
from exp_tb3_wheel_colliders import (DRIVE_S, ENGINES, HZ, MODEL_DIRECTORY, RADIUS,
                                    SETTLE_S, VARIANTS, WIDTH, make_world, summarize)

CASES = [(engine, variant) for variant in VARIANTS for engine in ENGINES]
COUNT = DRIVE_S * HZ
SIZE = (640, 208)


def capture(directory, engine, variant, domain):
    directory.mkdir(parents=True)
    os.environ.update(ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST")
    partition = "tb3-camera-" + uuid4().hex
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    world = make_world(root / MODEL_DIRECTORY / f"{variant}.sdf", engine, partition)
    robot = ET.fromstring(world.models[-1])
    for part in robot.findall("link"):
        for i, collision in enumerate(part.findall("collision")):
            visual = ET.SubElement(part, "visual", name=f"part{i}")
            visual.append(deepcopy(collision.find("pose")))
            geometry = deepcopy(collision.find("geometry"))
            color = "0.02 0.06 0.12 1"
            if part.get("name").startswith("wheel"):
                geometry = ET.fromstring(f"<geometry><cylinder><radius>{RADIUS}</radius>"
                                         f"<length>{WIDTH}</length></cylinder></geometry>")
            elif i == 0:
                color = "0.9 0.28 0.04 1"
            visual.append(geometry)
            visual.append(ET.fromstring(f"<material><ambient>{color}</ambient>"
                                        f"<diffuse>{color}</diffuse></material>"))
    world.models[-1] = ET.tostring(robot, encoding="unicode")
    camera(world, directory, (.73, -1.25, 1.55), (.73, 0, 0), SIZE, 1.07, 75, stamped=True)
    world.camera_output = directory.resolve()
    world.real_time_factor = 0.65
    metrics, _ = summarize(world.run(headless_rendering=True))
    data = dict(engine=engine, variant=variant, ros_domain_id=domain, gz_partition=partition,
                travel_m=metrics["travel_m"])
    (directory / "run.json").write_text(json.dumps(data))


def select(directory):
    frames = sorted(directory.glob("*.ppm"), key=lambda path: int(path.stem))
    chosen = []
    for path, target in camera_frames(frames, SETTLE_S, SETTLE_S + DRIVE_S):
        if abs(int(path.stem) - target * 1e9) > 0.5e9 / HZ:
            raise ValueError(f"missing camera sample at {target} in {directory}")
        chosen.append(path)
    return chosen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--compose", type=Path)
    args = parser.parse_args()
    panels = [args.directory / f"{engine}-{variant}" for engine, variant in CASES]
    if args.compose:
        compose(panels, args.compose)
    else:
        args.directory.mkdir(parents=True, exist_ok=True)
        (args.directory / "environment.json").write_text(json.dumps(run_env()))
        domains = secrets.SystemRandom().sample(range(150, 220), len(CASES))
        for panel, case, domain in zip(panels, CASES, domains):
            print(panel, flush=True)
            capture(panel, *case, domain)
            select(panel)


def compose(panels, output):
    from PIL import Image, ImageDraw, ImageFont

    sources = [select(panel) for panel in panels]
    runs = [json.loads((panel / "run.json").read_text()) for panel in panels]
    hashes = []
    width, height = SIZE
    font = ImageFont.truetype("DejaVuSans.ttf", 21)
    command = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{2 * width}x{3 * (height + 40)}", "-r", str(HZ), "-i", "-",
               "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for paths in zip(*sources):
            frame = Image.new("RGB", (2 * width, 3 * (height + 40)), "#10243a")
            draw = ImageDraw.Draw(frame)
            raw = []
            for index, (path, (engine, variant)) in enumerate(zip(paths, CASES)):
                x, y = index % 2 * width, index // 2 * (height + 40)
                with Image.open(path) as panel:
                    raw.append(hashlib.sha256(panel.tobytes()).hexdigest())
                    frame.paste(panel, (x, y + 40))
                label = "DART" if engine == "dart" else "Bullet Featherstone"
                draw.text((x + 16, y + 6), f"{label}   /   {variant}", font=font, fill="white")
            pixels = frame.tobytes()
            hashes.append(dict(time_ns=[int(p.stem) for p in paths], camera_rgb=raw,
                               composite_rgb=hashlib.sha256(pixels).hexdigest()))
            encoder.stdin.write(pixels)
    if encoder.returncode:
        raise RuntimeError("encoding failed")
    fields = "r_frame_rate,avg_frame_rate,duration,nb_read_frames"
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_entries", f"stream={fields}",
        "-of", "json", str(output)]))["streams"][0]
    filter_spec = "mpdecimate=hi=0:lo=0:frac=0"
    log = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(output), "-vf", filter_spec,
                                   "-fps_mode", "vfr", "-progress", "-", "-f", "null", "-"], text=True)
    retained = int(re.findall(r"^frame=(\d+)", log, re.M)[-1])
    unique = len({row["composite_rgb"] for row in hashes})
    counts = [len({row["camera_rgb"][i] for row in hashes}) for i in range(len(panels))]
    if (any(n != COUNT for n in [unique, retained, int(info["nb_read_frames"]), *counts])
            or float(info["duration"]) != DRIVE_S or info["avg_frame_rate"] != f"{HZ}/1"):
        raise ValueError((info, retained, unique, counts))
    environment = json.loads((panels[0].parent / "environment.json").read_text())
    environment["cases"] = {
        panel.name: {key: run.pop(key) for key in ("ros_domain_id", "gz_partition")}
        for panel, run in zip(panels, runs)
    }
    proof = dict(run_env=environment, video_sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
                 ffprobe=info, mpdecimate_filter=filter_spec, frames_retained=retained,
                 source_composite_unique_sha256=unique, unique_raw_camera_sha256=counts, panels=runs)
    result = Path("test/results/artifacts")
    (result / "tb3-video-fps.json").write_text(json.dumps(proof, indent=2) + "\n")
    (result / "tb3-video-source-hashes.json").write_text(
        "[\n" + ",\n".join(map(json.dumps, hashes)) + "\n]\n")


if __name__ == "__main__":
    main()
