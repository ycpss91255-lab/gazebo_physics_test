"""Render one measured pose pair per command tick and verify the encoded video."""

import hashlib
import json
import math
from pathlib import Path
import struct
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont


RESULTS = Path("test/results")
ARTIFACTS = RESULTS / "artifacts"
COLORS = ("#1966ab", "#c14f17")
INK = "#182e46"
TITLE = ImageFont.truetype("DejaVuSans-Bold.ttf", 21)
LABEL = ImageFont.truetype("DejaVuSans.ttf", 16)


def frames(result, route):
    traces = [next(g["trace_xy_yaw"] for g in result["groups"]
                   if g["engine"] == engine and g["route"] == route
                   and g["damping_usd_per_degree"] == 1 and g["substeps"] == 10)
              for engine in ("dart", "bullet-featherstone")]
    straight = route == "straight"

    def pixel(i, pose):
        return (round(65 + 384 * i + 250 * pose[0]), round((226 if straight else 351) - 250 * pose[1]))

    canvas = Image.new("RGB", (768, 432), "#eff4f8")
    draw = ImageDraw.Draw(canvas)
    name = "Straight · 1 m" if straight else "Square · 3 laps"
    draw.text((22, 12), f"TurtleBot3   /   {name}", INK, TITLE)
    draw.text((22, 398), "Pose replay    ·    D = 1    ·    600 Hz physics    ·    60 Hz commands", INK, LABEL)
    for i, engine in enumerate(("DART", "Bullet Featherstone")):
        x = 14 + 384 * i
        draw.rounded_rectangle((x, 52, x + 355, 388), 12, "white")
        draw.text((x + 15, 61), engine, COLORS[i], LABEL)
        ideal = result["law"]["trace_xy_yaw"][route]
        draw.line([pixel(i, pose) for pose in ideal], "#c1cbd5", 6)
    for tick, poses in enumerate(zip(*traces, strict=True)):
        if tick == 0:
            continue
        for i, pose in enumerate(poses):
            draw.line([pixel(i, traces[i][tick - 1]), pixel(i, pose)], COLORS[i], 3)
        frame = canvas.copy()
        overlay = ImageDraw.Draw(frame)
        overlay.text((632, 16), f"{tick / 60:6.2f} s", INK, LABEL)
        for i, pose in enumerate(poses):
            x, y = pixel(i, pose)
            overlay.ellipse((x - 11, y - 11, x + 11, y + 11), COLORS[i], "white", 2)
            overlay.line((x, y, x + 17 * math.cos(pose[2]), y - 17 * math.sin(pose[2])), INK, 4)
        yield frame.tobytes(), struct.pack("<6d", *poses[0], *poses[1])


def main(video):
    result = json.loads((RESULTS / "132.json").read_text())
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "768x432", "-r", "60", "-i", "-", "-filter_threads", "1",
               "-c:v", "libx264", "-threads", "2", "-crf", "15", "-pix_fmt", "yuv420p", video]
    rgb, poses, counts = [], [], {}
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for route in ("straight", "square"):
            start = len(poses)
            for pixels, state in frames(result, route):
                rgb.append(hashlib.sha256(pixels).hexdigest())
                poses.append(hashlib.sha256(state).hexdigest())
                encoder.stdin.write(pixels)
            counts[route] = len(set(poses[start:]))
    if encoder.returncode:
        raise RuntimeError("Video encoding failed")
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "stream=width,height,r_frame_rate,avg_frame_rate,duration,nb_frames", "-of", "json", video
    ]))["streams"][0]
    decimate = "mpdecimate=hi=0:lo=0:frac=0"
    progress = subprocess.check_output([
        "ffmpeg", "-v", "error", "-threads", "1", "-filter_threads", "1", "-i", video,
        "-vf", decimate, "-fps_mode", "passthrough", "-progress", "pipe:1", "-f", "null", "-"
    ], text=True)
    retained = int(progress.rsplit("frame=", 1)[1].splitlines()[0])
    if not (info["avg_frame_rate"] == info["r_frame_rate"] == "60/1"
            and int(info["nb_frames"]) == retained == len(rgb) == len(set(rgb)) == 5860
            and counts == {"straight": 364, "square": 5496}):
        raise ValueError("Unexpected cadence or duplicate frames")
    info.update(unique_pose_sha256_by_route=counts, source_frames=len(rgb), unique_rgb_sha256=len(set(rgb)),
                mpdecimate_filter=decimate, mpdecimate_retained_frames=retained,
                pose_sha256_source="Little-endian float64 x, y, yaw for DART then Bullet Featherstone",
                sha256_source="RGB pixel bytes before encoding")
    for filename, values, suffix in (("132.frames", rgb, "rgb"), ("132-poses", poses, "pose")):
        (ARTIFACTS / f"{filename}.sha256").write_text("".join(
            f"{value}  {index:05d}.{suffix}\n" for index, value in enumerate(values, 1)))
    (ARTIFACTS / "132-video-fps.json").write_text(json.dumps(info, indent=2) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
