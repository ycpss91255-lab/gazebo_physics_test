import argparse
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
import tempfile
import time
import uuid
from contextlib import contextmanager


SENSORS = {
    "depth": ("depth_camera", 1280, 720, 87, 58, 0.6, 6, "R_FLOAT32"),
    "rgb": ("camera", 1280, 800, 90, 65, 0.1, 20, "R8G8B8"),
}
TARGET_HZ = 30
SIM_STEP_NS = 16_666_667
ISAAC = {
    "issues": [
        "https://github.com/ycpss91255-lab/isaac_physics_test/issues/31",
        "https://github.com/ycpss91255-lab/isaac_physics_test/issues/35",
    ],
    "configuration": "S1, RTX 5090, four depth+RGB pairs",
    "peak_vram_mib": 4738,
    "first_pair_increment_mib": 2145.2,
    "app_wall_hz": 59.77,
    "distinct_wall_captures_hz_per_stream": 29.99,
}


def streams(mode, count):
    kinds = ("depth",) if mode == "depth" else ("depth", "rgb")
    return {f"/d455/{kind}_{index}": SENSORS[kind]
            for index in range(count) for kind in kinds}


def camera_rig(mode, count):
    sensors = []
    for topic, spec in streams(mode, count).items():
        kind, width, height, hfov, vfov, near, far, fmt = spec
        name = topic.rsplit("/", 1)[1]
        index = int(name.rsplit("_", 1)[1])
        x = (index - (count - 1) / 2) * 0.16
        if kind == "camera":
            x += 0.095
        fx = width / (2 * math.tan(math.radians(hfov / 2)))
        fy = height / (2 * math.tan(math.radians(vfov / 2)))
        sensors.append(f"""
          <sensor name="{name}" type="{kind}">
            <pose>{x} 0 1.25 0 0 {-math.pi / 2}</pose>
            <topic>{topic}</topic><update_rate>{TARGET_HZ}</update_rate>
            <camera>
              <horizontal_fov>{math.radians(hfov)}</horizontal_fov>
              <image><width>{width}</width><height>{height}</height><format>{fmt}</format></image>
              <clip><near>{near}</near><far>{far}</far></clip>
              <lens><intrinsics><fx>{fx}</fx><fy>{fy}</fy><cx>{width / 2}</cx>
                <cy>{height / 2}</cy><s>0</s></intrinsics></lens>
            </camera>
          </sensor>""")
    return '<model name="rig"><static>true</static><link name="mount">' + "".join(sensors) + "</link></model>"


def box(name, pose, size, color):
    return f"""
      <model name="{name}"><static>true</static><pose>{pose} 0 0 0</pose>
        <link name="body"><visual name="box">
          <geometry><box><size>{size}</size></box></geometry>
          <material><ambient>{color} 1</ambient><diffuse>{color} 1</diffuse></material>
        </visual></link>
      </model>"""


def world_sdf(mode, count):
    scene = "".join([
        box("ground", "0 -3 -0.05", "10 10 0.1", "0.4 0.4 0.4"),
        box("wall", "0 -4.8 1.6", "8 0.2 3.2", "0.5 0.55 0.65"),
        box("red", "-0.65 -2 0.5", "0.8 0.8 1", "0.8 0.15 0.1"),
        box("blue", "0.8 -3 0.65", "0.9 0.9 1.3", "0.1 0.3 0.8"),
    ])
    return f"""<sdf version="1.10"><world name="d455">
      <physics name="paced" type="ignored"><max_step_size>{SIM_STEP_NS / 1e9}</max_step_size>
        <real_time_factor>1</real_time_factor><real_time_update_rate>60</real_time_update_rate>
      </physics>
      <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
      <plugin filename="gz-sim-user-commands-system" name="gz::sim::systems::UserCommands"/>
      <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors">
        <render_engine>ogre2</render_engine>
      </plugin>
      <scene><ambient>0.4 0.4 0.4 1</ambient></scene>
      <light type="directional" name="sun"><direction>0 1 -1</direction>
        <diffuse>0.9 0.9 0.9 1</diffuse><cast_shadows>true</cast_shadows>
      </light>
      {scene}{camera_rig(mode, count)}
    </world></sdf>"""


def summarize_stream(frames, start, end, wall_seconds):
    in_window = {(stamp, digest) for stamp, digest in frames if start <= stamp < end}
    captures = len({stamp for stamp, _ in in_window})
    return {
        "distinct_captures": captures,
        "distinct_payloads": len({digest for _, digest in in_window}),
        "wall_capture_hz": captures / wall_seconds,
        "sim_capture_hz": captures * 1e9 / (end - start),
        "target_wall_captures": wall_seconds * TARGET_HZ,
        "target_sim_captures": (end - start) * TARGET_HZ / 1e9,
        "expected_wall_hz_at_measured_rtf": (end - start) * TARGET_HZ / 1e9 / wall_seconds,
    }


@contextmanager
def process(command, log, cwd=None):
    with log.open("w") as output:
        child = subprocess.Popen(command, stdout=output, stderr=subprocess.STDOUT,
                                 start_new_session=True, cwd=cwd)
        try:
            yield child
        finally:
            for sig in (signal.SIGINT, signal.SIGKILL):
                try:
                    os.killpg(child.pid, sig)
                except ProcessLookupError:
                    break
                try:
                    child.wait(timeout=5)
                    break
                except subprocess.TimeoutExpired:
                    continue


def group_telemetry(group):
    cpu = 0
    drm = {}
    for path in Path("/proc").glob("[0-9]*/stat"):
        try:
            fields = path.read_text().rsplit(")", 1)[1].split()
            if int(fields[2]) != group:
                continue
            cpu += int(fields[11]) + int(fields[12])
            for fd in path.parent.glob("fdinfo/*"):
                try:
                    info = fd.read_text()
                except OSError:
                    continue
                client = re.search(r"^drm-client-id:\s+(\d+)", info, re.M)
                memory = re.search(r"^drm-memory-vram:\s+(\d+) KiB", info, re.M)
                if client and memory:
                    drm[client[1]] = int(memory[1])
        except OSError:
            continue
    return cpu / os.sysconf("SC_CLK_TCK"), sum(drm.values()) / 1024 if drm else None


def run_case(mode, count, args, directory, domain):
    partition = f"d455-{uuid.uuid4().hex}"
    os.environ.update(ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
                      GZ_PARTITION=partition, GZ_IP="127.0.0.1")
    world = directory / f"{mode}-{count}.sdf"
    world.write_text(world_sdf(mode, count))
    frames = {topic: [] for topic in streams(mode, count)}
    clock = 0
    capture_log = directory / f"{world.stem}-capture.log"
    server_log = directory / f"{world.stem}-server.log"
    collector = [str(args.collector.resolve()), "preview" if args.preview else "measure", *frames]
    server = ["gz", "sim", "-s", "-r", "-v", "3", "--headless-rendering", str(world)]
    with (process(collector, capture_log, cwd=directory) as subscriber,
          process(server, server_log) as sim,
          capture_log.open() as records):
        timeout = time.monotonic() + args.timeout

        def tick():
            nonlocal clock
            if time.monotonic() > timeout or sim.poll() is not None or subscriber.poll() is not None:
                raise RuntimeError(f"{world.stem}: timed out or child exited. See {directory}")
            for line in records:
                fields = line.split()
                if not fields:
                    continue
                if fields[0] == "clock":
                    clock = int(fields[1])
                elif fields[0] in frames:
                    frames[fields[0]].append((int(fields[1]), fields[2]))
                elif fields[0] == "invalid":
                    raise RuntimeError(f"Invalid image metadata for {fields[1]}")
            time.sleep(0.002)

        while not clock or not all(frames.values()):
            tick()
        warmup_until = clock + args.warmup * SIM_STEP_NS
        while clock < warmup_until:
            tick()
        display = preview_window(directory) if args.preview else None
        start = clock
        end_target = start + args.steps * SIM_STEP_NS
        cpu_start, _ = group_telemetry(sim.pid)
        begin = time.monotonic()
        next_sample = begin
        memory = []
        while clock < end_target:
            tick()
            now = time.monotonic()
            if now >= next_sample:
                _, sample = group_telemetry(sim.pid)
                if sample is not None:
                    memory.append(sample)
                next_sample = now + 0.25
            if display is not None:
                display(frames, now - begin, clock)
        wall_seconds = time.monotonic() - begin
        end = clock
        cpu_end, _ = group_telemetry(sim.pid)
        drain_until = time.monotonic() + 0.35
        while time.monotonic() < drain_until:
            tick()
        captures = {topic: summarize_stream(values, start, end, wall_seconds)
                    for topic, values in frames.items()}
        if any(not stream["distinct_captures"] for stream in captures.values()):
            raise RuntimeError(f"{world.stem}: measured stream delivered no frames")
        seconds = (end - start) / 1e9
        return {
            "mode": mode, "pairs": count, "ros_domain_id": domain, "gz_partition": partition,
            "wall_s": wall_seconds, "sim_s": seconds, "rtf": seconds / wall_seconds,
            "physics_wall_hz": seconds * 1e9 / SIM_STEP_NS / wall_seconds,
            "gazebo_mean_cpu_cores": (cpu_end - cpu_start) / wall_seconds,
            "render_vram_peak_sample_mib": max(memory, default=None),
            "render_vram_samples": len(memory),
            "render_vram_na_reason": None if memory else (
                "No render client in the simulator" if count == 0 else "No per-client DRM VRAM counter exposed"),
            "streams": captures,
        }


def preview_window(directory):
    import tkinter as tk

    import numpy as np
    from PIL import Image, ImageTk

    root = tk.Tk()
    root.geometry("1280x720+0+0")
    root.overrideredirect(True)
    root.configure(bg="#161c24")
    heading = tk.Label(root, font=("DejaVu Sans", 22), fg="white", bg="#161c24")
    heading.place(x=25, y=35)
    panels = {}
    for kind, x, title in (("depth", 25, "Axial depth  |  0.6–6 m"), ("rgb", 655, "RGB  |  1280 × 800")):
        label = tk.Label(root, text=title, font=("DejaVu Sans", 18), fg="white", bg="#161c24")
        label.place(x=x, y=110)
        panel = tk.Label(root, bd=0)
        panel.place(x=x, y=160)
        panels[f"/d455/{kind}_0"] = panel

    rendered = {}
    trace = (directory / "preview-sources.jsonl").open("w", buffering=1)

    def update(frames, elapsed, clock):
        for topic, panel in panels.items():
            if not frames[topic] or rendered.get(topic) == frames[topic][-1]:
                continue
            stamp, digest = frames[topic][-1]
            if rendered.get(topic, (None, None))[1] != digest:
                filename = topic.rsplit("/", 1)[-1] + ".frame"
                source_hash, pixels = (directory / filename).read_bytes().split(b"\n", 1)
                if source_hash.decode() != digest:
                    continue
                if topic.endswith("depth_0"):
                    depth = np.frombuffer(pixels, dtype="<f4").reshape(720, 1280)
                    mapped = np.where(np.isfinite(depth), np.clip((6 - depth) / 5.4, 0, 1), 0)
                    image = Image.fromarray((mapped * 255).astype(np.uint8))
                else:
                    image = Image.frombytes("RGB", (1280, 800), pixels)
                image.thumbnail((600, 420))
                panel.image = ImageTk.PhotoImage(image)
                panel.configure(image=panel.image)
            rendered[topic] = (stamp, digest)
            trace.write(json.dumps({"topic": topic, "sim_ns": stamp, "sha256": digest}) + "\n")
        heading.configure(text=f"Gazebo D455    Wall {elapsed:06.3f} s    Simulation {clock / 1e9:06.3f} s")
        root.update()

    return update


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--work-dir", type=Path)
    parser.add_argument("--collector", type=Path, required=True)
    parser.add_argument("--domain-start", type=int, required=True)
    parser.add_argument("--steps", type=int, default=600)
    parser.add_argument("--warmup", type=int, default=120)
    parser.add_argument("--timeout", type=float, default=240)
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--renderer", required=True)
    args = parser.parse_args()
    if not 1 <= args.domain_start <= 225 or args.steps < 2 or args.warmup < 0:
        parser.error("use ROS domains 1–232 and a positive measurement window")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    result = {
        "experiment": "D455 depth and RGB cost",
        "isaac_reference": ISAAC,
        "renderer": args.renderer,
        "target_sim_capture_hz": TARGET_HZ,
        "cadence_law": "Wall capture Hz = 30 × RTF with full delivery",
        "sensor_profiles": {
            kind: {"resolution": [spec[1], spec[2]], "fov_deg": [spec[3], spec[4]],
                   "clip_m": [spec[5], spec[6]]}
            for kind, spec in SENSORS.items()
        },
        "physics_step_ns": SIM_STEP_NS,
        "warmup_steps": args.warmup,
        "measurement_steps": args.steps,
        "runs": [],
    }
    cases = [("depth-rgb", 1)] if args.preview else [
        (mode, count) for mode in ("depth", "depth-rgb") for count in (0, 1, 2, 4)]
    directory = args.work_dir or Path(tempfile.mkdtemp(prefix="d455-"))
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    print(f"Working directory: {directory}", flush=True)
    for index, (mode, count) in enumerate(cases):
        run = run_case(mode, count, args, directory, args.domain_start + index)
        result["runs"].append(run)
        args.out.write_text(json.dumps(result, indent=2) + "\n")
        print(f"{mode} {count}: RTF {run['rtf']:.3f}", flush=True)


if __name__ == "__main__":
    main()
