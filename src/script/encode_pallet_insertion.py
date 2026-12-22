import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
LABELS = ("Raw mesh", "V-HACD", "Convex hull", "Bounding box", "Free coast")


def camera_frames(directory):
    even = (path for path in directory.glob("*.ppm") if round(int(path.stem) * 120 / 1e9) % 2 == 0)
    return sorted(even, key=lambda path: int(path.stem))


def encode(directory, output):
    paths = camera_frames(directory)
    stamps = [int(path.stem) for path in paths]
    if len(stamps) < 310 or any(abs((b - a) * 60 - 10**9) > 100 for a, b in zip(stamps, stamps[1:])):
        raise ValueError("Expected consecutive 60 Hz Gazebo camera frames")
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 23)
    small = ImageFont.truetype("DejaVuSans.ttf", 20)
    hashes = []
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24",
               "-video_size", "1280x720", "-framerate", "60", "-i", "-", "-c:v", "libx264",
               "-threads", "4", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        for path, stamp in zip(paths, stamps, strict=True):
            with Image.open(path) as frame:
                hashes.append(dict(stamp_ns=stamp, sha256=sha256(frame.tobytes()).hexdigest()))
                draw = ImageDraw.Draw(frame)
                draw.rectangle((0, 0, 1280, 60), fill="#15283a")
                draw.text((35, 15), "Pallet insertion   /   Gazebo collision geometry", font=font)
                draw.text((1240, 18), f"Simulation time   {stamp / 1e9:.3f} s", font=small, anchor="ra")
                draw.rectangle((0, 645, 1280, 720), fill="#15283a")
                for index, name in enumerate(LABELS):
                    draw.text((145 + 247 * index, 680), name, font=font, anchor="mm")
                process.stdin.write(frame.tobytes())
    if process.returncode or len({item["sha256"] for item in hashes}) != len(paths):
        raise RuntimeError("Video encoding failed or repeated camera frames detected")
    proof = ROOT / "test/results/artifacts/pallet-insertion-source-frame-hashes.json"
    proof.write_text(json.dumps(hashes, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("frames", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    encode(args.frames, args.output)
