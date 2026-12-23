import argparse
from contextlib import ExitStack
from hashlib import sha256
import json
import math
import os
from pathlib import Path
from queue import Queue
import re
import subprocess
import tempfile
import threading
import time
from xml.etree import ElementTree as ET

from common.engine_version import gazebo_version
from exp_vlp16_lidar_cost import (PROFILE, host_loadavg, isolated_env, launched, read_profile,
                                  relay, renderers, world_sdf)

WIDTH, HEIGHT = 960, 540
FPS = 60
STEP_NS = 10**9 // FPS
FRAMES = 6 * FPS
OMEGA = math.tau / 6


def camera_world(profile):
    root = ET.fromstring(world_sdf(profile, 1))
    world = root.find("world")
    world.find("physics/real_time_factor").text = "0.25"
    world.append(ET.fromstring(f"""
      <model name="pan">
        <pose>0 0 1.5 0 0 0</pose>
        <link name="body">
          <gravity>false</gravity>
          <sensor name="camera" type="camera">
            <topic>/orbit</topic><always_on>true</always_on><update_rate>0</update_rate>
            <camera><horizontal_fov>{math.pi/2}</horizontal_fov>
              <image><width>{WIDTH}</width><height>{HEIGHT}</height><format>R8G8B8</format></image>
              <clip><near>0.1</near><far>100</far></clip>
            </camera>
          </sensor>
        </link>
        <plugin filename="gz-sim-velocity-control-system" name="gz::sim::systems::VelocityControl">
          <initial_angular>0 0 {OMEGA}</initial_angular>
        </plugin>
      </model>"""))
    world.append(ET.fromstring("<scene><background>0.04 0.08 0.15 1</background></scene>"))
    for model in world.findall("model"):
        visual = model.find("link/visual")
        if visual is None:
            continue
        color = {"box": ".84 .32 .09", "ground": ".08 .14 .19",
                 "east_wall": ".20 .33 .43", "west_wall": ".11 .31 .30",
                 "north_wall": ".19 .18 .34"}.get(
                     model.get("name"), ".13 .23 .33")
        visual.append(ET.fromstring(f"<material><emissive>{color} 1</emissive></material>"))
    return ET.tostring(root, encoding="unicode")


def collect(events):
    frames = []
    scan = None
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        event = events.get(timeout=15)
        if not event:
            raise RuntimeError("Observer stopped")
        if event[0] == "scan" and event[6:]:
            scan = (int(event[2]), event[3], list(map(float, event[6:])))
        if event[0] != "camera" or not scan:
            continue
        stamp = int(event[1])
        if frames and stamp - frames[-1][0] != STEP_NS:
            frames.clear()
        if 0 <= stamp - scan[0] <= 7 * STEP_NS:
            frames.append((stamp, scan))
        if len(frames) == FRAMES:
            return frames
    raise RuntimeError("No contiguous six-second camera sequence")


def display(frames, work, out):
    import tkinter as tk
    from PIL import Image, ImageDraw, ImageFont, ImageGrab, ImageTk

    window = tk.Tk()
    window.overrideredirect(True)
    window.geometry(f"{WIDTH}x{HEIGHT}+0+0")
    label = tk.Label(window, borderwidth=0, highlightthickness=0)
    label.pack()
    font = ImageFont.truetype("DejaVuSans.ttf", 18)
    command = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{WIDTH}x{HEIGHT}", "-r", "60", "-i", "-", "-c:v", "libx264",
               "-threads", "2", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    sources = set()
    with out.with_suffix(".tsv").open("w") as manifest, subprocess.Popen(
            command, stdin=subprocess.PIPE) as encoder:
        print("frame", "sim_ns", "scan_ns", "ranges_sha256", "camera_sha256", "screen_sha256",
              sep="\t", file=manifest)
        for index, (stamp, (scan_ns, digest, points)) in enumerate(frames):
            raw = (work / str(stamp)).read_bytes()
            camera = sha256(raw).hexdigest()
            sources.add(camera)
            image = Image.frombytes("RGB", (WIDTH, HEIGHT), raw)
            draw = ImageDraw.Draw(image)
            angle = OMEGA * stamp / 1e9
            c, s = math.cos(angle), math.sin(angle)
            for x, y, z in zip(*[iter(points)] * 3):
                depth = x*c + y*s
                if depth > 0.1:
                    u = WIDTH/2 * (1 + (x*s - y*c)/depth)
                    v = HEIGHT/2 - WIDTH/2 * z/depth
                    draw.ellipse((u-1, v-1, u+1, v+1), fill="#64ffda")
            draw.rectangle((0, 0, WIDTH, 52), fill="#091422")
            draw.text((22, 14), "GAZEBO    /    VLP-16     •     16 beams    /    10 Hz",
                      font=font, fill="#64ffda")
            draw.text((565, 14), f"Sim   {stamp / 1e9:6.3f} s       Sweep   {scan_ns / 1e9:6.3f} s",
                      font=font, fill="white")
            label.image = ImageTk.PhotoImage(image)
            label.configure(image=label.image)
            window.update()
            screen = ImageGrab.grab((0, 0, WIDTH, HEIGHT)).convert("RGB").tobytes()
            if screen != image.tobytes():
                raise ValueError("X11 framebuffer mismatch")
            encoder.stdin.write(screen)
            print(index, stamp, scan_ns, digest, camera, sha256(screen).hexdigest(),
                  sep="\t", file=manifest)
    window.destroy()
    if encoder.returncode or len(sources) != FRAMES:
        raise ValueError(f"Encoding failed or repeated camera frames ({len(sources)} unique)")


def proof(out):
    stream, = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_entries",
        "stream=r_frame_rate,avg_frame_rate,nb_read_frames,duration", "-of", "json", out]))["streams"]
    check = "mpdecimate=hi=0:lo=0:frac=0"
    progress = subprocess.check_output(["ffmpeg", "-v", "error", "-progress", "pipe:1", "-i", out,
                                        "-vf", check, "-fps_mode", "vfr", "-f", "null", "-"], text=True)
    retained = int(re.findall(r"^frame=(\d+)", progress, re.M)[-1])
    if not (retained == int(stream["nb_read_frames"]) == FRAMES
            and stream["avg_frame_rate"] == stream["r_frame_rate"] == "60/1"
            and float(stream["duration"]) == FRAMES / FPS):
        raise ValueError("Video cadence verification failed")
    return dict(ffprobe=stream, mpdecimate=dict(filter=check, frames_retained=retained),
                video_sha256=sha256(out.read_bytes()).hexdigest())


def capture(observer, out):
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    if not (root / PROFILE).is_file():
        raise SystemExit("needs local models: staged Isaac VLP-16 profile")
    domain = int(os.environ["ROS_DOMAIN_ID"])
    if domain in (0, 73):
        raise ValueError("Choose an unused ROS domain")
    env = isolated_env(domain, False)
    env.pop("DISPLAY", None)
    events = Queue()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp, ExitStack() as stack:
        work = Path(temp)
        env["HOME"] = temp
        world = work / "world.sdf"
        world.write_text(camera_world(read_profile(root / PROFILE)))
        log = stack.enter_context(out.with_suffix(".log").open("w"))
        before = host_loadavg()[0]
        reader = stack.enter_context(launched([observer, "1", temp], env=env,
                                              stdout=subprocess.PIPE, stderr=log, text=True))
        threading.Thread(target=relay, args=(reader.stdout, events), daemon=True).start()
        if events.get(timeout=10) != ["ready"]:
            raise RuntimeError("Scan observer did not subscribe")
        server = stack.enter_context(launched(
            ["gz", "sim", "-s", "-r", "--headless-rendering", str(world)], env=env,
            stdout=log, stderr=subprocess.STDOUT))
        frames = collect(events)
        stack.close()
        after = host_loadavg()[0]
        renderer, = renderers(work, 1, env, False)
        if server.returncode:
            raise RuntimeError(f"Server exit {server.returncode}")
        display(frames, work, out)
        result = proof(out)
        result.update(capture="X11 playback of consecutive OGRE2 frames with projected LiDAR returns",
                      step_ns=STEP_NS, unique_camera_frames=FRAMES,
                      scan_stamps=len({scan[0] for _, scan in frames}),
                      run_env=dict(gazebo_version(), renderer=renderer, host="local-workstation",
                                   host_gpu=os.environ["HOST_GPU"], ros_domain_id=domain,
                                   gz_partition=env["GZ_PARTITION"], ros_discovery="LOCALHOST",
                                   exit_code=server.returncode, load_avg_1m_before=before,
                                   load_avg_1m_after=after, load_avg_1m_after_capture=host_loadavg()[0]))
        out.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--observer", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    capture(args.observer, args.out)
