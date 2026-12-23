import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont


RESULTS = Path("test/results")
ARTIFACTS = RESULTS / "artifacts"
HASHES = ARTIFACTS / "cartpole-source-frame-sha256.txt"
COLORS = ("#006ca8", "#c34a12")
INK = "#172e44"
TITLE = ImageFont.truetype("DejaVuSans-Bold.ttf", 26)
LABEL = ImageFont.truetype("DejaVuSans.ttf", 18)
FPS = 60


def chart(result):
    canvas = Image.new("RGB", (1200, 1060), "white")
    draw = ImageDraw.Draw(canvas)
    draw.text((32, 20), "Passive cartpole   /   10 s from rest", INK, TITLE)
    for i, lane in enumerate(result["gazebo"]):
        def verdict(key):
            return "PASS" if lane[key] else "FAIL"

        draw.text((34, 64 + 26*i), f'{lane["engine"]}   ·   energy {verdict("energy_pass")}   ·   '
                  f'CM {verdict("cm_pass")}   ·   peak drift {lane["max_cm_drift_m"]:.4f} m '
                  f'vs bound {lane["cm_drift_bound_m"]:.4f} m', COLORS[i], LABEL)
    for panel, (name, low, high) in enumerate([
        ("Hinge (rad)", 0, 6), ("Cart (m)", -1, 0.2), ("Energy (J)", 0, 26), ("CM (m)", -1, 0.2)
    ]):
        top = 140 + 202*panel

        def y(value):
            return top + 160 * (high - value) / (high - low)

        draw.text((20, top+62), name, INK, LABEL)
        for value in (low, (low+high)/2, high):
            draw.text((176, y(value)), f"{value:g}", INK, LABEL, anchor="rm")
            draw.line((190, y(value), 1150, y(value)), "#cbd6df")
        for sec in range(11):
            x = 190 + 96*sec
            draw.line((x, top, x, top+160), "#e4ebf0")
            if panel == 3:
                draw.text((x, top+170), str(sec), INK, LABEL, anchor="mt")
        for color, lane in zip(COLORS, result["gazebo"], strict=True):
            points = []
            for t, angle, cart, energy in lane["trace"]:
                cm = cart + lane["cm_offset_m"] * math.sin(angle)
                points.append((190 + 96*t, y((angle, cart, energy, cm)[panel])))
            draw.line(points, color, 3)
    draw.text((32, 970), "Time (s)    ·    Failed CM bounds indicate numerical drift in cart travel.", INK, LABEL)
    draw.text((32, 1002), "Isaac traces, cart and energy    ·    " + result["isaac_trace_cart_and_energy"], INK, LABEL)
    canvas.save(ARTIFACTS / "cartpole-engine-pair.png")


def frames(lanes):
    for tick in range(600):
        frame = Image.new("RGB", (960, 540), "#f2f6fa")
        draw = ImageDraw.Draw(frame)
        draw.text((24, 18), "Cartpole    /    telemetry replay", INK, TITLE)
        draw.text((805, 20), f"{tick/FPS:5.2f} s", INK, TITLE)
        for i, lane in enumerate(lanes):
            step, remainder = divmod(tick * lane["physics_steps"], 600)
            a, b = lane["trace"][step:step+2]
            angle, cart = (a[j] + (b[j]-a[j])*remainder/600 for j in (1, 2))
            left = 480*i
            color = COLORS[i]
            draw.rounded_rectangle((left+10, 70, left+470, 470), 16, "white")
            draw.text((left+30, 92), lane["engine"], color, TITLE)
            draw.line((left+35, 278, left+445, 278), "#b6c7d5", 4)
            x = left + 240 + round(145*cart)
            draw.rounded_rectangle((x-24, 263, x+24, 293), 5, INK)
            draw.line((x, 278, x+87*math.sin(angle), 278-87*math.cos(angle)), color, 12)
            draw.ellipse((x-5, 273, x+5, 283), "white")
            draw.text((left+30, 417), f"Hinge {angle:.3f} rad     Cart {cart:+.3f} m", INK, LABEL)
        draw.text((25, 495), "Measured joint coordinates   ·   cart positions include numerical drift", INK, LABEL)
        yield frame.tobytes()


def replay(lanes, video, check):
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "960x540", "-r", str(FPS), "-i", "-", "-filter_threads", "1",
               "-c:v", "libx264", "-threads", "2", "-crf", "15", "-pix_fmt", "yuv420p", video]
    hashes = []
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for pixels in frames(lanes):
            hashes.append(hashlib.sha256(pixels).hexdigest())
            encoder.stdin.write(pixels)
    if encoder.returncode:
        raise RuntimeError("Video encoding failed")
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_entries",
        "stream=r_frame_rate,avg_frame_rate,duration,nb_read_frames", "-of", "json", video
    ]))["streams"][0]
    progress = subprocess.check_output([
        "ffmpeg", "-v", "error", "-threads", "1", "-filter_threads", "1", "-i", video,
        "-vf", "mpdecimate=hi=0:lo=0:frac=0", "-fps_mode", "passthrough", "-progress", "pipe:1",
        "-f", "null", "-"
    ], text=True)
    retained = int(progress.rsplit("frame=", 1)[1].splitlines()[0])
    print(info, "retained", retained, "distinct RGB frames", len(set(hashes)))
    if not (info["avg_frame_rate"] == info["r_frame_rate"] == "60/1"
            and float(info["duration"]) == 10
            and int(info["nb_read_frames"]) == retained == len(set(hashes)) == 600):
        raise ValueError("Unexpected cadence or duplicate frames")
    manifest = "".join(f"{digest}  {i:04d}.rgb\n" for i, digest in enumerate(hashes))
    if check:
        if manifest != HASHES.read_text():
            raise ValueError("Source frame hashes differ")
    else:
        HASHES.write_text(manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("video")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = json.loads((RESULTS / "cartpole-engine-pair.json").read_text())
    if not args.check:
        chart(result)
    replay(result["gazebo"], args.video, args.check)
