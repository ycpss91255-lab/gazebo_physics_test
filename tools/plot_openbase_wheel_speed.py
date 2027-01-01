import argparse
import hashlib
import json
from pathlib import Path
import re
from statistics import mean
import subprocess

from PIL import Image, ImageDraw, ImageFont

ENGINES = {"dart": "DART", "bullet-featherstone": "Bullet Featherstone"}
FIXTURES = {"fixed_combined": "Fixed", "combined": "Grounded"}
INK = "#17314b"
MUTED = "#496782"


def plot(data, output, yaw):
    names = ["left", "back", "right", "combined"]
    if yaw:
        title = "Body yaw and rolling predictions"
        legend = [("Chassis", "#008074"), ("Readback", "#b03b83"), ("Nominal", INK)]
    else:
        names.append("fixed_combined")
        title = "Rim speed and command"
        legend = [("Left", "#bf431f"), ("Back", "#3456bd"), ("Right", "#008074"), ("Target", INK)]
    canvas = Image.new("RGB", (1500, 180+len(names)*222), "white")
    draw = ImageDraw.Draw(canvas)

    def label(x, y, text, size=20, color=INK, bold=False, anchor="lm"):
        font = ImageFont.truetype("DejaVuSans"+("-Bold" if bold else "")+".ttf", size)
        draw.text((x, y), text, fill=color, font=font, anchor=anchor)

    label(32, 38, "OpenBase    /    "+title, 31, bold=True)
    label(32, 86, "rad/s   •   20-step means   •   shaded final second", 21, MUTED)
    for k, (name, color) in enumerate(legend):
        x = 785+175*k
        draw.line((x, 83, x+35, 83), fill=color, width=4)
        label(x+45, 83, name, 19, color, True)
    params = data["params"]
    scale = params["radius_m"]/(3*params["arm_m"])
    width = 590
    for j, (engine, title) in enumerate(ENGINES.items()):
        left = 210+j*650
        label(left, 132, title, 23, bold=True)
        for i, name in enumerate(names):
            top = 165+222*i
            case = data["engines"][engine]["cases"][name]
            rows = case["trace"]
            if not j:
                label(30, top+62, "All rims" if name in FIXTURES else name.title(), 22, bold=True)
                label(30, top+94, FIXTURES.get(name, "Grounded"), 18, MUTED)
            bins = [[mean(col) for col in zip(*rows[k:k+20])] for k in range(0, len(rows), 20)]
            if yaw:
                series = [[row[5] for row in bins], [sum(row[:3])*scale for row in bins]]
                target = case["laws"]["nominal"]["prediction"][2]
            else:
                series = list(zip(*bins))[:3]
                target = max(case["target_radps"])
            low = min(-.25 if yaw else -.5, min(map(min, series)))
            high = max(2.75 if yaw else 5.5, max(map(max, series)))

            def y(value):
                return top+162*(high-value)/(high-low)

            draw.rectangle((left, top, left+width, top+162), fill="#f6f9fc")
            draw.rectangle((left+.85*width, top, left+width, top+162), fill="#e1ebf4")
            for t in (0, 2, 4, 6):
                x = left+t*width*.15
                draw.line((x, top, x, top+162), fill="#d3dfeb")
                label(x, top+181, f"{t} s", 16, MUTED, anchor="mm")
            for v in ([0, 1, 2] if yaw else [0, 2.5, 5]):
                draw.line((left, y(v), left+width, y(v)), fill="#b5c7d6")
                label(left-11, y(v), str(v), 18, MUTED, anchor="rm")
            for col, values in enumerate(series):
                points = [(left+width*(t+.5)/len(values), y(v)) for t, v in enumerate(values)]
                draw.line(points, fill=legend[col][1], width=6-2*col, joint="curve")
            for start in range(left, left+width, 16):
                draw.line((start, y(target), start+8, y(target)), fill=INK, width=2)
    canvas.save(output)


def compose(panels, step, font, bold):
    frame = Image.new("RGB", (1280, 1080), "#102239")
    draw = ImageDraw.Draw(frame)
    row = dict(command_step=step, stamp_ns=[], ppm_sha256=[])
    for i, (title, sources, trace, warmup) in enumerate(panels.values()):
        stamp = (step+warmup)*1666666
        source = sources[stamp]
        x, y = (i%2)*640, (i//2)*540
        row["stamp_ns"].append(stamp)
        row["ppm_sha256"].append(hashlib.sha256(source.read_bytes()).hexdigest())
        with Image.open(source) as image:
            frame.paste(image, (x, y+60))
        draw.text((x+18, y+3), title, font=bold, fill="white")
        draw.text((x+525, y+3), f"{step / 600:5.3f} s", font=font, fill="#9dcee8")
        values = "    ".join(f"{v:+.3f}" for v in trace[step-1][:3])
        draw.text((x+18, y+30), "5 rad/s each     L / B / R    "+values, font=font, fill="#84edce")
    pixels = frame.tobytes()
    row["rgb_sha256"] = hashlib.sha256(pixels).hexdigest()
    return pixels, row


def encode(data, frames, video):
    panels = {}
    for name, fixture in FIXTURES.items():
        warmup = data["params"]["grounded_warmup_steps"] if name == "combined" else 0
        for engine, label in ENGINES.items():
            key = engine+"-"+name
            if engine == "bullet-featherstone" and name == "combined":
                label += " (wide)"
            sources = {int(path.stem): path for path in (frames/key).glob("*.ppm")}
            trace = data["engines"][engine]["cases"][name]["trace"]
            panels[key] = (label+"   /   "+fixture, sources, trace, warmup)
    font = ImageFont.truetype("DejaVuSans.ttf", 20)
    bold = ImageFont.truetype("DejaVuSans-Bold.ttf", 21)
    hashes = []
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "1280x1080", "-r", "60", "-i", "-", "-c:v", "libx264", "-threads", "3",
               "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(video)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for step in range(11, data["params"]["steps"]+1, 10):
            pixels, row = compose(panels, step, font, bold)
            hashes.append(row)
            encoder.stdin.write(pixels)
    if encoder.returncode:
        raise subprocess.CalledProcessError(encoder.returncode, command)
    fields = "codec_name,width,height,r_frame_rate,avg_frame_rate,duration,nb_read_frames"
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream="+fields,
        "-of", "json", str(video)]))["streams"][0]
    spec = "mpdecimate=hi=0:lo=0:frac=0"
    log = subprocess.check_output(["ffmpeg", "-nostdin", "-v", "error", "-i", str(video), "-vf", spec,
                                   "-fps_mode", "vfr", "-progress", "-", "-f", "null", "-"], text=True)
    count = int(re.findall(r"^frame=(\d+)", log, re.M)[-1])
    unique = [len({r["ppm_sha256"][i] for r in hashes}) for i in range(len(panels))]
    if min(unique) != len(hashes):
        raise ValueError(f"Duplicate source frames per panel, distinct counts {unique}")
    if not count == int(info["nb_read_frames"]) == len(hashes) == len({r["rgb_sha256"] for r in hashes}):
        raise ValueError("Missing or duplicate composite frames")
    return dict(ffprobe=info, mpdecimate_filter=spec, retained=count, unique_ppm=unique,
                panel_order=list(panels), video_sha256=hashlib.sha256(video.read_bytes()).hexdigest(),
                frames=hashes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("result", type=Path)
    parser.add_argument("--frames", type=Path)
    args = parser.parse_args()
    data = json.loads(args.result.read_text())
    plot(data, args.result.with_suffix(".png"), False)
    plot(data, args.result.with_name(args.result.stem+"-yaw.png"), True)
    if args.frames:
        proof = encode(data, args.frames, args.frames/args.result.with_suffix(".mp4").name)
        proof["result_sha256"] = hashlib.sha256(args.result.read_bytes()).hexdigest()
        output = args.result.parent/"artifacts"/(args.result.stem+"-video.json")
        output.parent.mkdir(exist_ok=True)
        output.write_text(json.dumps(proof, indent=2)+"\n")
