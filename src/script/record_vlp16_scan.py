import argparse
from contextlib import ExitStack
import hashlib
import json
import math
import os
from pathlib import Path
from queue import Queue
import secrets
import subprocess
import tempfile
import threading
import time
import tkinter as tk

from mss import mss
from PIL import Image, ImageDraw, ImageFont, ImageTk

from exp_vlp16_lidar_cost import PROFILE, isolated_env, launched, read_profile, relay, world_sdf

WIDTH = 512
HEIGHT = 320
FPS = 60
TITLE_FONT = ImageFont.load_default(size=19)
LABEL_FONT = ImageFont.load_default(size=12)


def draw_scan(points, stamp, angle):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#091422")
    draw = ImageDraw.Draw(image)
    cosine, sine = math.cos(angle), math.sin(angle)

    def project(x, y, z):
        return (256 + 14 * (cosine * x - sine * y),
                178 + 7 * (sine * x + cosine * y) - 15 * z)

    for coordinate in range(-10, 11, 2):
        draw.line([project(coordinate, -10, -1.5), project(coordinate, 10, -1.5)],
                  fill="#213649")
        draw.line([project(-10, coordinate, -1.5), project(10, coordinate, -1.5)],
                  fill="#213649")
    for surface, color in zip(points, ("#6ff6d2", "#718da8")):
        draw.point([project(x, y, z) for x, y, z in surface], fill=color)
    px, py = project(0, 0, 0)
    draw.ellipse((px - 4, py - 4, px + 4, py + 4), fill="#ffb256")
    draw.rectangle((0, 0, WIDTH, 75), fill="#091422")
    draw.text((24, 15), "GAZEBO  /  VLP-16 WALL SCAN", fill="#e7f5ff", font=TITLE_FONT)
    draw.text((25, 48), "Live ogre2 returns   /   16 beams   /   1,810 columns   /   10 Hz",
              fill="#90b8d0", font=LABEL_FONT)
    draw.rectangle((0, HEIGHT - 43, WIDTH, HEIGHT), fill="#091422")
    draw.text((25, HEIGHT - 30), f"Scan sim time {stamp / 1e9:.3f} s",
              fill="#a4c5db", font=LABEL_FONT)
    draw.text((304, HEIGHT - 30), "Orbiting view of the latest sweep",
              fill="#a4c5db", font=LABEL_FONT)
    return image


def capture(observer, out, seconds, software):
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    if not (root / PROFILE).is_file():
        raise SystemExit("needs local models: staged Isaac VLP-16 profile")
    profile = read_profile(root / PROFILE)
    domain = secrets.randbelow(18) + 215
    env = isolated_env(domain, software)
    env.pop("DISPLAY", None)
    events = Queue()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="vlp16-video-") as temp, ExitStack() as stack:
        world = Path(temp) / "world.sdf"
        world.write_text(world_sdf(profile, 1))
        log = stack.enter_context(out.with_suffix(".log").open("w"))
        reader = stack.enter_context(launched([str(observer), "1", "display"], env=env,
                                              stdout=subprocess.PIPE, stderr=log, text=True))
        threading.Thread(target=relay, args=(reader.stdout, events), daemon=True).start()
        if events.get(timeout=10) != ["ready"]:
            raise RuntimeError("Scan observer did not subscribe")
        stack.enter_context(launched(
            ["gz", "sim", "-s", "-r", "--headless-rendering", str(world)], env=env,
            stdout=log, stderr=subprocess.STDOUT))
        scan = None
        deadline = time.monotonic() + 30
        while scan is None and time.monotonic() < deadline:
            event = events.get(timeout=10)
            if event and event[0] == "scan" and event[6:]:
                scan = event
        if scan is None:
            raise RuntimeError("No live scan received")
        window = tk.Tk()
        stack.callback(window.destroy)
        window.overrideredirect(True)
        window.geometry(f"{WIDTH}x{HEIGHT}+0+0")
        label = tk.Label(window, borderwidth=0, highlightthickness=0)
        label.pack()
        screen = stack.enter_context(mss())
        area = {"left": 0, "top": 0, "width": WIDTH, "height": HEIGHT}
        raw = Path(temp) / "screen.rgb"
        pixels_out = stack.enter_context(raw.open("wb"))
        frame_log = stack.enter_context(out.with_suffix(".source.tsv").open("w"))
        frame_log.write("frame\tmonotonic_offset_ns\tsha256_screen_rgb\tscan_stamp_ns\tscan_ranges_sha256\n")
        first = time.monotonic_ns() + 100_000_000
        frames = round(seconds * FPS)
        stamp = None
        for index in range(frames):
            while not events.empty():
                event = events.get_nowait()
                if event is None:
                    raise RuntimeError("Scan observer stopped during capture")
                if event[0] == "scan" and event[6:]:
                    scan = event
            if stamp != int(scan[2]):
                stamp = int(scan[2])
                coordinates = iter(map(float, scan[6:]))
                surfaces = ([], [])
                for x, y, z in zip(coordinates, coordinates, coordinates):
                    if x * x + y * y <= 15 ** 2:
                        surfaces[z <= -1.2].append((x, y, z))
                points = surfaces
            view = ImageTk.PhotoImage(draw_scan(points, stamp, index / FPS * 0.85))
            label.configure(image=view)
            window.update()
            due = first + round(index * 1e9 / FPS)
            time.sleep(max(0, (due - time.monotonic_ns()) / 1e9))
            pixels = screen.grab(area).rgb
            elapsed = time.monotonic_ns() - first
            pixels_out.write(pixels)
            frame_log.write(f"{index}\t{elapsed}\t{hashlib.sha256(pixels).hexdigest()}"
                            f"\t{stamp}\t{scan[3]}\n")
        pixels_out.close()
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pixel_format", "rgb24",
             "-video_size", f"{WIDTH}x{HEIGHT}", "-framerate", str(FPS), "-i", str(raw),
             "-c:v", "libx264", "-threads", "2", "-preset", "fast", "-crf", "17",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)],
            stderr=log, check=True)
        out.with_suffix(".capture.json").write_text(json.dumps({
            "ros_domain_id": domain, "gz_partition": env["GZ_PARTITION"],
            "discovery": "LOCALHOST", "capture": "X11 screen pixels from the live scan window",
            "software_requested": software, "fps": FPS, "frames": frames,
        }, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--observer", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--seconds", default=6, type=float)
    parser.add_argument("--software", action="store_true")
    args = parser.parse_args()
    if args.seconds < 1:
        parser.error("--seconds must be at least 1")
    capture(args.observer.resolve(), args.out, args.seconds, args.software)


if __name__ == "__main__":
    main()
