import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from common.visual import camera, material
from exp_convex_pocket import DT, STEPS, build_world
from record_law_videos import FPS, sample_for_stamp

SIZE = (1280, 720)
LABELS = ("Convex hull", "Decomposition, cap 8", "Decomposition, cap 64")
COLORS = {"ground": ".36 .41 .48 1", "pocket": ".25 .5 .75 1", "probe": ".94 .37 .08 1"}


def capture(directory):
    raw = directory / "raw"
    raw.mkdir()
    world = build_world(directory)
    for index, model in enumerate(world.models):
        name = model.split('"')[1].split('_')[0]
        world.models[index] = material(model, COLORS[name])
    camera(world, raw, (8.5, 2.6, 4.5), (0, 3, .42), SIZE, .93, FPS, stamped=True)
    world.real_time_factor = .20
    world.camera_output = raw
    world.partition = os.environ.get("GZ_PARTITION")
    return world.run(headless_rendering=True), sorted(raw.glob("*.ppm"), key=lambda path: int(path.stem))


def annotate(frame, stamp, probes, font, small):
    from PIL import ImageDraw

    draw = ImageDraw.Draw(frame)
    width, height = SIZE
    draw.rectangle((0, 0, width, 85), fill="#162337")
    draw.text((30, 9), "Gazebo Harmonic · Native convex pocket drop", font=font, fill="white")
    draw.text((1035, 14), f"Sim time {stamp / 1e9:.3f} s", font=small, fill="white")
    draw.rectangle((0, 635, width, height), fill="#162337")
    for index, (label, probe) in enumerate(zip(LABELS, probes, strict=True)):
        x = 42 + 425 * index
        draw.text((x, 647), label, font=small, fill="white")
        draw.text((x, 675), f"Probe center {probe[2]:.4f} m", font=small, fill="#bbdbfe")


def record(result, output):
    references = json.loads(result.read_text())["measurements"]["lanes"]
    with TemporaryDirectory(prefix="gz-pocket-record-") as directory:
        rows, images = capture(Path(directory))
        traces = [[probe[2] for probe in row[2]] for row in rows]
        if list(zip(*traces, strict=True)) != [tuple(lane["trace_z_m"]) for lane in references]:
            raise ValueError("Camera run probe heights differ from the 60 Hz result")
        stamps = [int(path.stem) for path in images]
        steps = [sample_for_stamp(rows, stamp, DT)[0] for stamp in stamps]
        if steps != list(range(2, STEPS + 1)) or any(
            abs((end - start) / 1e9 - DT) > 1e-8 for start, end in zip(stamps, stamps[1:])
        ):
            raise ValueError(f"Expected consecutive 60 Hz camera frames from steps 2–{STEPS}, got {len(stamps)}")
        from PIL import Image, ImageFont

        frames = output / "frames"
        frames.mkdir(parents=True)
        font = ImageFont.truetype("DejaVuSans.ttf", 26)
        small = ImageFont.truetype("DejaVuSans.ttf", 20)
        hashes = []
        for index, (path, stamp, step) in enumerate(zip(images, stamps, steps, strict=True)):
            with Image.open(path) as source:
                frame = source.convert("RGB")
            source_hash = sha256(frame.tobytes()).hexdigest()
            annotate(frame, stamp, rows[step - 1][2], font, small)
            hashes.append(dict(frame=index, step=step, stamp_ns=stamp, sha256=source_hash,
                               annotated_sha256=sha256(frame.tobytes()).hexdigest()))
            frame.save(frames / f"{index:04}.png")
    (output / "convex-pocket-source-frame-hashes.json").write_text(json.dumps(hashes, indent=2) + "\n")
    print(f"{len(hashes)} frames, {len({entry['sha256'] for entry in hashes})} distinct source hashes")


def main():
    parser = argparse.ArgumentParser(description="Record the 60 Hz convex pocket experiment")
    parser.add_argument("--result", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    record(args.result, args.out)


if __name__ == "__main__":
    main()
