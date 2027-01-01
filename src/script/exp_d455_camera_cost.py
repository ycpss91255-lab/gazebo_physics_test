import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
from statistics import median
import sysconfig
import tempfile
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager


SENSORS = {
    "depth": ("depth_camera", 1280, 720, 87, 58, 0.6, 6, "R_FLOAT32"),
    "rgb": ("camera", 1280, 800, 90, 65, 0.1, 20, "R8G8B8"),
}
PANEL_X = {"/d455/depth_0": 25, "/d455/rgb_0": 655}
TARGET_HZ = 30
RGB_OFFSET_M = 0.095
RENDER_LOG = Path(".gz/rendering/ogre2.log")
SIM_STEP_NS = 16_666_667
ISAAC = {
    "issues": [
        "https://github.com/ycpss91255-lab/isaac_physics_test/issues/31",
        "https://github.com/ycpss91255-lab/isaac_physics_test/issues/35",
    ],
    "unarchived": "Isaac data pending (paused)",
    "configuration": "S1, RTX 5090, four depth+RGB pairs",
    "peak_vram_mib": 4738,
    "first_pair_increment_mib": 2145.2,
    "app_wall_hz": 59.77,
    "distinct_wall_captures_hz_per_stream": 29.99,
    "unarchived_configurations_and_metrics": "Isaac data pending (paused)",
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
            x += RGB_OFFSET_M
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


def sensor_period(version):
    return {"8.2.2": 0.033, "8.4.0": 1 / TARGET_HZ}[version]


def summarize_stream(frames, start, end, wall_seconds, period=0.033):
    in_window = {(stamp, digest) for stamp, digest in frames if start <= stamp < end}
    captures = len({stamp for stamp, _ in in_window})
    return {
        "distinct_captures": captures,
        "distinct_payloads": len({digest for _, digest in in_window}),
        "wall_capture_hz": captures / wall_seconds,
        "sim_capture_hz": captures * 1e9 / (end - start),
        "target_wall_captures": wall_seconds * TARGET_HZ,
        "target_sim_captures": (end - start) * TARGET_HZ / 1e9,
        "expected_wall_hz_at_measured_rtf": (end - start) / 1e9 / wall_seconds / period,
    }


@contextmanager
def process(command, log, cwd=None, env=None):
    with log.open("w") as output:
        child = subprocess.Popen(command, stdout=output, stderr=subprocess.STDOUT,
                                 start_new_session=True, cwd=cwd, env=env)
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


def sensor_profiles():
    profiles = {
        kind: {"resolution": [spec[1], spec[2]], "fov_deg": [spec[3], spec[4]],
               "clip_m": [spec[5], spec[6]]}
        for kind, spec in SENSORS.items()
    }
    width, height = profiles["depth"]["resolution"]
    hfov = profiles["depth"]["fov_deg"][0]
    vfov = math.degrees(2 * math.atan(math.tan(math.radians(hfov / 2)) * height / width))
    profiles["depth"]["effective_fov_deg"] = [hfov, vfov]
    profiles["rgb"]["offset_from_depth_x_m"] = RGB_OFFSET_M
    return profiles


def library_version(vendor, major):
    name = f"libgz-{vendor}{major}.so.{major}"
    directories = list(filter(None, os.environ.get("LD_LIBRARY_PATH", "").split(os.pathsep)))
    directories.append(Path("/usr/lib") / sysconfig.get_config_var("MULTIARCH"))
    for directory in directories:
        library = Path(directory) / name
        if library.is_file():
            return library.resolve(strict=True).name.split(".so.")[-1]
    raise FileNotFoundError(name)


def verify_render_device(log):
    driver = os.environ.get("GALLIUM_DRIVER")
    expected = {"radeonsi": "AMD Radeon", "llvmpipe": "llvmpipe"}.get(driver)
    if expected and (not log.is_file() or f"GL_RENDERER = {expected}" not in log.read_text()):
        raise RuntimeError(f"Unexpected Ogre2 renderer for {driver}")


def environment(args, run_directory):
    versions = {"gazebo_sim": library_version("sim", 8), "gz_physics": library_version("physics", 7),
                "gz_sensors": library_version("sensors", 8), "gz_rendering": library_version("rendering", 8)}
    log = (run_directory / RENDER_LOG).read_text()
    renderer = re.search(r"GL_RENDERER = (.+)", log)
    mesa = re.search(r"GL_VERSION = .*Mesa ([^\s-]+)", log)
    cpu = re.search(r"^model name\s*:\s*(.+)", Path("/proc/cpuinfo").read_text(), re.M)
    render_device = Path("/dev/dri/renderD128")
    return {
        "host": args.measurement_host,
        "cpu": cpu[1] if cpu else None,
        "image_digest": args.image_digest,
        **versions,
        "mesa": mesa[1] if mesa else None,
        "gl_renderer": renderer[1] if renderer else None,
        "render_device": str(render_device) if render_device.exists() else None,
    }


def summarize_cases(runs, cases):
    def spread(values):
        samples = [value for value in values if value is not None]
        return {"median": median(samples), "min": min(samples), "max": max(samples)} if samples else None

    results = []
    for mode, count in cases:
        group = [run for run in runs if (run["mode"], run["pairs"]) == (mode, count)]
        if not group:
            continue
        metrics = ("rtf", "physics_wall_hz", "gazebo_mean_cpu_cores", "render_vram_peak_sample_mib")
        topics = group[0]["streams"]
        results.append({
            "mode": mode, "pairs": count, "repetitions": len(group),
            **{metric: spread(run[metric] for run in group) for metric in metrics},
            "slowest_stream_wall_hz": spread(
                min((stream["wall_capture_hz"] for stream in run["streams"].values()), default=None)
                for run in group
            ),
            "streams": {
                topic: {
                    metric: spread(run["streams"][topic][metric] for run in group)
                    for metric in ("wall_capture_hz", "sim_capture_hz", "expected_wall_hz_at_measured_rtf")
                }
                for topic in topics
            },
        })
    return results


def read_captures(records, frames, clock, single_step=False):
    while True:
        offset = records.tell()
        line = records.readline()
        if not line.endswith("\n"):
            records.seek(offset)
            break
        fields = line.split()
        if not fields:
            continue
        if fields[0] == "clock":
            clock = int(fields[1])
            if single_step:
                break
        elif fields[0] in frames:
            frames[fields[0]].append((int(fields[1]), fields[2]))
        elif fields[0] == "invalid":
            raise RuntimeError(f"Invalid image metadata for {fields[1]}")
    return clock


def combine_results(archive, replay, host_gpu):
    def extract(sweep):
        env = dict(sweep["environment"], renderer=sweep["renderer"], launches=[])
        data = {key: sweep[key] for key in ("warmup_steps", "measurement_steps", "cases")}
        data["runs"] = []
        for run in sweep["runs"]:
            values = run.copy()
            env["launches"].append({key: values.pop(key) for key in (
                "ros_domain_id", "gz_partition", "image_digest", "host_load_average")})
            data["runs"].append(values)
        return env, data

    if "run_env" in archive:
        nuc_env = archive["run_env"]["nuc_archive"]
        nuc = {}
        preview = archive["preview"]
    else:
        nuc_env, nuc = extract(archive)
        preview = archive["preview"].copy()
        nuc_env["preview"] = {key: preview.pop(key) for key in ("ros_domain_id", "gz_partition")}
    local_env, local = extract(replay)
    local_env["host_gpu"] = host_gpu
    for key in ("sensor_period_s", "cadence_law", "cadence_observation"):
        if key in replay:
            local[key] = replay[key]
    report = {key: value for key, value in archive.items()
              if key not in ("environment", "renderer", "workstation_replay")}
    report.update(nuc, preview=preview, workstation_replay=local,
                  run_env={"gz_sim": local_env["gazebo_sim"], "gz_physics": local_env["gz_physics"],
                           "nuc_archive": nuc_env, "workstation_replay": local_env},
                  sources={"runs, cases, preview": "nuc_archive",
                           "workstation_replay": "Local workstation (WSL2)"})
    report["isaac_reference"] = ISAAC
    if "workstation_video" in archive.get("run_env", {}):
        report["run_env"]["workstation_video"] = archive["run_env"]["workstation_video"]
    return report


def server_environment(render_home):
    return dict(os.environ, HOME=str(render_home))


def next_step(records, frames, clock, timeout):
    while time.monotonic() < timeout:
        current = read_captures(records, frames, clock, single_step=True)
        if current != clock:
            if current - clock != SIM_STEP_NS:
                raise RuntimeError("Missing simulation clock tick")
            return current
        time.sleep(0.0005)
    raise RuntimeError("Timed out waiting for simulation clock")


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
    action = "record" if args.record else "preview" if args.preview else "measure"
    collector = [str(args.collector.resolve()), "stepped" if args.stepped else action, *frames]
    server = ["gz", "sim", "-s", "-r", "-v", "3", "--headless-rendering", str(world)]
    render_home = directory / "render-home"
    render_home.mkdir()
    load_start = os.getloadavg()
    with (process(collector, capture_log, cwd=directory) as subscriber,
          process(server, server_log, env=server_environment(render_home)) as sim,
          capture_log.open() as records):
        timeout = time.monotonic() + args.timeout

        def tick():
            nonlocal clock
            if time.monotonic() > timeout or sim.poll() is not None or subscriber.poll() is not None:
                raise RuntimeError(f"{world.stem}: timed out or child exited. See {directory}")
            clock = read_captures(records, frames, clock)
            time.sleep(0.002)

        while not clock or not all(frames.values()):
            tick()
        warmup_until = clock + args.warmup * SIM_STEP_NS
        while clock < warmup_until:
            tick()
        display = preview_window(directory) if args.preview else None
        if args.stepped:
            clock = read_captures(records, frames, clock)
            if clock // SIM_STEP_NS % 2 == 0:
                clock = next_step(records, frames, clock, timeout)
        start = clock
        end_target = start + args.steps * SIM_STEP_NS
        cpu_start, _ = group_telemetry(sim.pid)
        begin = time.monotonic()
        next_sample = begin
        memory = []
        grabs = []
        diagnostics = {}
        if args.stepped:
            from PIL import ImageGrab

            subscriber_start, _ = group_telemetry(subscriber.pid)
            preview_start = time.process_time()
            with (directory / "desktop.rgb").open("wb") as video:
                for index in range(360):
                    clock = next_step(records, frames, clock, timeout)
                    stamp = clock - index % 2 * SIM_STEP_NS
                    display(time.monotonic() - begin, clock, stamp_ns=stamp)
                    screen = ImageGrab.grab(xdisplay=os.environ["DISPLAY"])
                    grabs.append((clock, time.monotonic_ns()))
                    video.write(screen.tobytes())
            display = None
        elif args.record:

            def refresh(elapsed):
                nonlocal clock
                clock = read_captures(records, frames, clock)
                return display(elapsed, clock, loader)

            with ThreadPoolExecutor(max_workers=1) as loader:
                display(0, clock, loader)
                record_desktop(directory, refresh)
            display = None
        while clock < end_target:
            tick()
            now = time.monotonic()
            if now >= next_sample:
                _, sample = group_telemetry(sim.pid)
                if sample is not None:
                    memory.append(sample)
                next_sample = now + 0.25
            if display is not None:
                display(now - begin, clock)
        wall_seconds = time.monotonic() - begin
        end = clock
        cpu_end, _ = group_telemetry(sim.pid)
        if args.stepped:
            subscriber_end, _ = group_telemetry(subscriber.pid)
            diagnostics = {
                "subscriber_mean_cpu_cores": (subscriber_end - subscriber_start) / wall_seconds,
                "preview_mean_cpu_cores": (time.process_time() - preview_start) / wall_seconds,
            }
        load_end = os.getloadavg()
        drain_until = time.monotonic() + 0.35
        while time.monotonic() < drain_until:
            tick()
        if args.record:
            arrivals = {int(fields[1]): int(fields[2]) for line in capture_log.read_text().splitlines()
                        if (fields := line.split()) and fields[0] == "clock" and len(fields) == 3}
            desktop_manifest(directory, [(sim, wall, arrivals[sim]) for sim, wall in grabs])
            for line in (directory / "workstation-frames.jsonl").read_text().splitlines():
                row = json.loads(line)
                for topic, values in frames.items():
                    if (row[topic]["sim_ns"], row[topic]["sha256"]) not in values:
                        raise RuntimeError(f"Displayed {topic} frame missing from subscriber log")
        captures = {topic: summarize_stream(values, start, end, wall_seconds, args.period)
                    for topic, values in frames.items()}
        if any(not stream["distinct_captures"] for stream in captures.values()):
            raise RuntimeError(f"{world.stem}: measured stream delivered no frames")
        seconds = (end - start) / 1e9
        return {
            "mode": mode, "pairs": count, "ros_domain_id": domain, "gz_partition": partition,
            "image_digest": args.image_digest,
            "host_load_average": {"interval_minutes": [1, 5, 15], "before_launch": load_start,
                                  "measurement_end": load_end},
            "wall_s": wall_seconds, "sim_s": seconds, "rtf": seconds / wall_seconds,
            "physics_wall_hz": seconds * 1e9 / SIM_STEP_NS / wall_seconds,
            "gazebo_mean_cpu_cores": (cpu_end - cpu_start) / wall_seconds,
            "render_vram_peak_sample_mib": max(memory, default=None),
            "render_vram_samples": len(memory),
            "render_vram_na_reason": None if memory else (
                "No render client in the simulator" if count == 0 else "No per-client DRM VRAM counter exposed"),
            **diagnostics,
            "streams": captures,
        }


def desktop_manifest(directory, grabs=None):
    trace = [json.loads(line) for line in (directory / "preview-sources.jsonl").read_text().splitlines()]
    timestamps = grabs or re.findall(r"n:\s*\d+\s+pts:\s*(-?\d+)\s+pts_time:", (directory / "grab.log").read_text())
    with ((directory / "desktop.rgb").open("rb") as video,
          (directory / "workstation-frames.jsonl").open("w") as manifest):
        for index, pts in enumerate(timestamps):
            pixels = video.read(1280 * 720 * 3)
            if not pixels:
                break
            row = {"frame": index, "rgb24_sha256": hashlib.sha256(pixels).hexdigest()}
            if grabs:
                row.update(sim_ns=pts[0], display_ns=pts[1] - grabs[0][1],
                           clock_arrival_ns=pts[2] - grabs[0][1])
            else:
                row["display_ns"] = (int(pts) - int(timestamps[0])) * 1000
            for topic, x in PANEL_X.items():
                offset = (160 * 1280 + x) * 3
                marker = int.from_bytes(pixels[offset:offset + 3], "big")
                if not marker or trace[marker - 1]["topic"] != topic:
                    raise ValueError(f"Invalid panel marker at frame {index} for {topic}")
                source = trace[marker - 1]
                row[topic] = {key: source[key] for key in ("sim_ns", "sha256")}
            manifest.write(json.dumps(row) + "\n")


def record_desktop(directory, refresh):
    command = ["ffmpeg", "-nostdin", "-f", "x11grab", "-framerate", "60", "-draw_mouse", "0",
               "-video_size", "1280x720", "-i", os.environ["DISPLAY"], "-frames:v", "360",
               "-vf", "settb=1/1000000,showinfo=checksum=0", "-fps_mode", "passthrough",
               "-pix_fmt", "rgb24", "-threads", "2", "-f", "rawvideo", str(directory / "desktop.rgb")]
    start = time.monotonic()
    with (directory / "grab.log").open("w") as log, subprocess.Popen(command, stderr=log) as recorder:
        try:
            while recorder.poll() is None:
                refresh(time.monotonic() - start)
                time.sleep(0.002)
            if recorder.returncode:
                raise RuntimeError(f"X11 capture failed, see {log.name}")
        finally:
            if recorder.poll() is None:
                recorder.terminate()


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

    def load(previous, stamp_ns=None):
        images = {}
        for topic in panels:
            filename = topic.rsplit("/", 1)[-1] + ".frame"
            path = directory / filename
            if stamp_ns is not None:
                path = directory / f"{filename}.{stamp_ns}"
                deadline = time.monotonic() + 5
                while not path.is_file():
                    if time.monotonic() > deadline:
                        raise RuntimeError(f"Missing sensor capture {path.name}")
                    time.sleep(0.001)
            with path.open("rb") as source:
                stamp, digest = source.readline().decode().split()
                if previous.get(topic) == (int(stamp), digest):
                    continue
                pixels = source.read()
            if topic.endswith("depth_0"):
                depth = np.frombuffer(pixels, dtype="<f4").reshape(720, 1280)
                mapped = np.where(np.isfinite(depth), np.clip((6 - depth) / 5.4, 0, 1), 0)
                image = Image.fromarray((mapped * 255).astype(np.uint8))
            else:
                image = Image.frombytes("RGB", (1280, 800), pixels)
            image.thumbnail((600, 420), Image.Resampling.BILINEAR)
            images[topic] = (int(stamp), digest, image)
        return images

    marker = 0
    pending = None

    def update(elapsed, clock, loader=None, stamp_ns=None):
        nonlocal pending, marker
        if pending is None or pending.done():
            images = load(rendered, stamp_ns) if pending is None else pending.result()
            for topic, (stamp, digest, image) in images.items():
                panel = panels[topic]
                marker += 1
                image = image.convert("RGB")
                image.putpixel((0, 0), tuple(marker.to_bytes(3, "big")))
                panel.image = ImageTk.PhotoImage(image)
                panel.configure(image=panel.image)
                rendered[topic] = (stamp, digest)
                trace.write(json.dumps({"topic": topic, "sim_ns": stamp, "sha256": digest}) + "\n")
            if loader:
                pending = loader.submit(load, rendered.copy())
        heading.configure(text=f"Gazebo D455    Wall {elapsed:06.3f} s    Simulation {clock / 1e9:06.3f} s")
        root.update()
        return rendered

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
    parser.add_argument("--stepped", action="store_true", help="Grab the X11 preview on 360 simulation ticks")
    parser.add_argument("--record", action="store_true", help="Record six seconds of moving X11 preview")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--image-digest", required=True)
    parser.add_argument("--measurement-host", required=True)
    parser.add_argument("--preview-proof", type=Path)
    args = parser.parse_args()
    args.record = args.record or args.stepped
    args.preview = args.preview or args.record
    cases = [("depth-rgb", 1)] if args.preview else [
        (mode, count) for mode in ("depth", "depth-rgb") for count in (0, 1, 2, 4)]
    repeats = 1 if args.preview else args.repeats
    if (not 1 <= args.domain_start <= 233 - len(cases) * repeats
            or 73 in range(args.domain_start, args.domain_start + len(cases) * repeats)
            or args.steps < (360 if args.stepped else 2) or args.warmup < 0 or repeats < 1):
        parser.error("reserve nonzero ROS domains through 232 excluding 73 and use at least 360 steps for --stepped")
    if not re.fullmatch(r"sha256:[a-f0-9]{64}", args.image_digest):
        parser.error("--image-digest must be the full Docker image SHA-256")
    version = library_version("sensors", 8)
    args.period = sensor_period(version)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    result = {
        "experiment": "D455 depth and RGB cost",
        "isaac_reference": ISAAC,
        "renderer": "ogre2 EGL",
        "target_sim_capture_hz": TARGET_HZ,
        "sensor_period_s": args.period,
        "cadence_law": f"Wall capture Hz = {1 / args.period:.6g} × RTF with full delivery",
        "cadence_observation": f"Gazebo Sensors {version} schedules {1 / args.period:.3f} Hz in simulation.",
        "sensor_profiles": sensor_profiles(),
        "physics_step_ns": SIM_STEP_NS,
        "warmup_steps": args.warmup,
        "measurement_steps": args.steps,
        "runs": [],
    }
    if args.preview_proof:
        result["preview"] = json.loads(args.preview_proof.read_text())
    directory = args.work_dir or Path(tempfile.mkdtemp(prefix="d455-"))
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    print(f"Working directory: {directory}", flush=True)
    for index, (mode, count) in enumerate(cases * repeats):
        case_dir = directory / f"run-{index + 1:02d}"
        case_dir.mkdir()
        run = run_case(mode, count, args, case_dir, args.domain_start + index)
        run["repetition"] = index // len(cases) + 1
        result["runs"].append(run)
        if count:
            verify_render_device(case_dir / "render-home" / RENDER_LOG)
        if count and "environment" not in result:
            result["environment"] = environment(args, case_dir / "render-home")
        result["cases"] = summarize_cases(result["runs"], cases)
        print(f"Repeat {run['repetition']} {mode} {count}: RTF {run['rtf']:.3f}", flush=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
