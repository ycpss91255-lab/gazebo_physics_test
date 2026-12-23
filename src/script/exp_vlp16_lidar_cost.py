import argparse
from collections import defaultdict
from contextlib import ExitStack, contextmanager
import ctypes
import hashlib
import json
import math
import os
from pathlib import Path
from queue import Empty, Queue
import re
import secrets
import signal
from statistics import median
import subprocess
import tempfile
import threading
import time
from uuid import uuid4

from common.engine_version import gazebo_version

PROFILE = Path("local/isaac_physics_test_ws/data/lidar-vlp16-bench/scripts/vlp16.usda")
COUNTS = (0, 1, 2, 4)
HOSTS = ("local-workstation",) + tuple(f"core.cyc-nuc-{number:03d}" for number in range(1, 5))
SCENE_GEOMETRY_M = {
    "fixtures": {
        "ground": {"center": (0, 0, -0.25), "size": (180, 180, 0.5)},
        "east_wall": {"center": (10, 0, 2), "size": (0.5, 22, 4)},
        "west_wall": {"center": (-10, 0, 2), "size": (0.5, 22, 4)},
        "north_wall": {"center": (0, 11, 2), "size": (20, 0.5, 4)},
        "south_wall": {"center": (0, -11, 2), "size": (20, 0.5, 4)},
        "box": {"center": (4, 3, 1), "size": (2, 2, 2)},
    },
    "sensor_z": 1.5,
    "sensor_y_spacing": 0.4,
}
ISAAC = {
    "suite": "S4",
    "reference_gpu": "RTX 5090",
    "source": "https://github.com/ycpss91255-lab/isaac_physics_test/issues/35#issuecomment-7372354793",
    "first_sensor_increment_mib": 184,
    "rtf_and_container_cpu": "Isaac data pending (paused)",
    "counts": [
        {"sensors": 0, "app_hz": 59.78, "wall_scans_hz": None, "window_peak_mib": 2948,
         "sm_percent": 13, "main_thread_cpu_percent": 40.83},
        {"sensors": 1, "app_hz": 59.76, "wall_scans_hz": 10.07, "window_peak_mib": 3132,
         "sm_percent": 18, "main_thread_cpu_percent": 45.49},
        {"sensors": 2, "app_hz": 59.81, "wall_scans_hz": 9.98, "window_peak_mib": 3143,
         "sm_percent": 22, "main_thread_cpu_percent": 46.35},
        {"sensors": 4, "app_hz": 59.75, "wall_scans_hz": 9.97, "window_peak_mib": 3165,
         "sm_percent": 30, "main_thread_cpu_percent": 51.15},
    ],
}


def read_profile(path):
    source = path.read_bytes()
    values = dict(re.findall(r"^\s*\S+\s+omni:sensor:([\w:]+)\s*=\s*(.+)$",
                             source.decode(), re.MULTILINE))
    rate = int(values["Core:scanRateBaseHz"])
    firing = int(values["Core:patternFiringRateHz"])
    elevations = sorted(json.loads(values["Core:emitterState:s001:elevationDeg"]))
    channels = int(values["Core:numberOfChannels"])
    if (channels != len(elevations) or channels < 2 or firing % rate
            or float(values["tickRate"]) != rate or values["Core:maxReturns"] != "1"
            or values["Core:scanType"] != '"ROTARY"'
            or any(not math.isclose(angle, elevations[0] + index *
                                    (elevations[-1] - elevations[0]) / (channels - 1))
                   for index, angle in enumerate(elevations))):
        raise ValueError("The staged profile cannot be mapped to a uniform single-return scan")
    return {
        "sha256": hashlib.sha256(source).hexdigest(),
        "scan_hz": rate,
        "columns": firing // rate,
        "elevations_deg": elevations,
        "azimuth_deg": [float(values["Core:validStartAzimuthDeg"]),
                        float(values["Core:validEndAzimuthDeg"])],
        "range_m": [float(values["Core:nearRangeM"]), float(values["Core:farRangeM"])],
        "range_resolution_m": float(values["Core:rangeResolutionM"]),
    }


def world_sdf(profile, count):
    horizontal = math.radians(profile["azimuth_deg"][1] - profile["azimuth_deg"][0])
    upper = horizontal / 2
    lower = -upper
    if math.isclose(horizontal, 2 * math.pi):
        upper -= horizontal / profile["columns"]
    vertical = profile["elevations_deg"]
    near, far = profile["range_m"]
    sensor_models = "".join(f"""
    <model name="puck_{index}">
      <static>true</static><pose>0 {SCENE_GEOMETRY_M['sensor_y_spacing'] * index} {SCENE_GEOMETRY_M['sensor_z']} 0 0 0</pose>
      <link name="mount">
        <sensor name="scan" type="gpu_lidar">
          <topic>/vlp16/{index}</topic><always_on>true</always_on>
          <update_rate>{profile['scan_hz']}</update_rate>
          <lidar>
            <scan>
              <horizontal><samples>{profile['columns']}</samples><resolution>1</resolution>
                <min_angle>{lower}</min_angle><max_angle>{upper}</max_angle></horizontal>
              <vertical><samples>{len(vertical)}</samples><resolution>1</resolution>
                <min_angle>{math.radians(vertical[0])}</min_angle>
                <max_angle>{math.radians(vertical[-1])}</max_angle></vertical>
            </scan>
            <range><min>{near}</min><max>{far}</max>
              <resolution>{profile['range_resolution_m']}</resolution></range>
          </lidar>
        </sensor>
      </link>
    </model>""" for index in range(count))
    fixtures = "".join(f"""
    <model name="{name}">
      <static>true</static><pose>{' '.join(map(str, fixture['center']))} 0 0 0</pose>
      <link name="fixture">
        <visual name="surface"><geometry><box><size>{' '.join(map(str, fixture['size']))}</size></box></geometry></visual>
      </link>
    </model>""" for name, fixture in SCENE_GEOMETRY_M["fixtures"].items())
    return f"""<sdf version="1.10">
  <world name="vlp16">
    <physics name="paced" type="dart">
      <max_step_size>{1 / 60:.15f}</max_step_size><real_time_factor>1</real_time_factor>
    </physics>
    <plugin filename="gz-sim-physics-system" name="gz::sim::systems::Physics"/>
    <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors">
      <render_engine>ogre2</render_engine>
    </plugin>
    {fixtures}
    {sensor_models}
  </world>
</sdf>
"""


class ScanWindow:
    def __init__(self):
        self.sweeps = defaultdict(dict)

    def add(self, sensor, stamp, digest):
        if digest != "-":
            self.sweeps[sensor].setdefault(stamp, digest)


def summarize_run(scans, count, first, last, wall, cpu, rate):
    sim = (last - first) / 1e9
    rtf = sim / wall
    sensors = []
    for sensor in range(count):
        sweeps = sorted((stamp, digest) for stamp, digest in scans.sweeps[sensor].items()
                        if first < stamp <= last)
        stamps = [stamp for stamp, _ in sweeps]
        gaps = [(b - a) / 1e9 for a, b in zip(stamps, stamps[1:])]
        sensors.append({
            "sensor": sensor,
            "distinct_sweeps": len(sweeps),
            "distinct_range_hashes": len({digest for _, digest in sweeps}),
            "distinct_wall_scans_hz": len(sweeps) / wall,
            "distinct_sim_scans_hz": len(sweeps) / sim,
            "median_sim_period_s": median(gaps) if gaps else None,
            "max_sim_period_s": max(gaps, default=None),
            "sweeps": sweeps,
        })
    return {
        "wall_seconds": wall,
        "sim_seconds": sim,
        "rtf": rtf,
        "cpu_cores": cpu / wall,
        "sim_target_scans_hz": rate,
        "wall_target_scans_hz": rate * rtf,
        "sensors": sensors,
    }


def isolated_env(domain, software):
    env = os.environ.copy()
    env.update(ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
               GZ_PARTITION=f"vlp16-{uuid4().hex}", GZ_IP="127.0.0.1",
               LIBGL_ALWAYS_SOFTWARE="1" if software else "0")
    return env


@contextmanager
def device_memory():
    try:
        library = ctypes.CDLL("libnvidia-ml.so.1")
    except OSError:
        yield lambda: None
        return
    if library.nvmlInit_v2():
        yield lambda: None
        return
    try:
        device = ctypes.c_void_p()
        if library.nvmlDeviceGetHandleByIndex_v2(0, ctypes.byref(device)):
            yield lambda: None
            return

        def sample():
            memory = (ctypes.c_ulonglong * 3)()
            if library.nvmlDeviceGetMemoryInfo(device, ctypes.byref(memory)) == 0:
                return memory[2] / 2**20
            return None

        yield sample
    finally:
        library.nvmlShutdown()


def renderers(work, count, env, software):
    names = set()
    for log in work.rglob("*.log"):
        for line in log.read_text(errors="replace").splitlines():
            if re.search(r"GL_RENDERER\s*=", line):
                names.add(line.split("=", 1)[1].strip())
    if count and not names:
        raise RuntimeError("Missing OGRE renderer")
    for name in names:
        if ("llvmpipe" in name.lower()) != software or (
                env.get("GALLIUM_DRIVER") == "d3d12" and not name.startswith("D3D12 (")):
            raise RuntimeError(f"Unexpected GL renderer {name}")
    return sorted(names)


@contextmanager
def launched(command, **options):
    with subprocess.Popen(command, start_new_session=True, **options) as process:
        try:
            yield process
        finally:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGINT)
                try:
                    process.wait(timeout=8)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)


def relay(stream, events):
    for line in stream:
        events.put(line.split())
    events.put(None)


def drm_memory(process_group):
    clients = {}
    for status in Path("/proc").glob("[0-9]*/stat"):
        try:
            group = int(status.read_text().rsplit(")", 1)[1].split()[2])
            if group != process_group:
                continue
            for info in status.with_name("fdinfo").iterdir():
                try:
                    data = info.read_text()
                except OSError:
                    continue
                driver = re.search(r"^drm-driver:\s+(\w+)", data, re.MULTILINE)
                client = re.search(r"^drm-client-id:\s+(\d+)", data, re.MULTILINE)
                regions = re.findall(r"^drm-total-([^:]+):\s+(\d+) KiB", data, re.MULTILINE)
                if not regions:
                    regions = re.findall(r"^drm-memory-([^:]+):\s+(\d+) KiB",
                                         data, re.MULTILINE)
                if driver and client and regions:
                    clients[driver[1], client[1]] = {
                        region: int(size) for region, size in regions
                    }
        except (OSError, ValueError):
            continue
    return sum(sum(regions.values()) for regions in clients.values()) if clients else None


def run_arm(observer, profile, count, domain, software, duration, settle, logs, label):
    env = isolated_env(domain, software)
    scans = ScanWindow()
    events = Queue()
    with tempfile.TemporaryDirectory(prefix="vlp16-") as work, ExitStack() as stack:
        work = Path(work)
        world = work / "world.sdf"
        world.write_text(world_sdf(profile, count))
        env["HOME"] = str(work)
        log = stack.enter_context((logs / f"{label}.log").open("w"))
        reader = stack.enter_context(launched([str(observer), str(count)], env=env,
                                              stdout=subprocess.PIPE, stderr=log, text=True))
        threading.Thread(target=relay, args=(reader.stdout, events), daemon=True).start()
        if events.get(timeout=10) != ["ready"]:
            raise RuntimeError("Scan observer did not subscribe")
        server = stack.enter_context(launched(
            ["gz", "sim", "-s", "-r", "--headless-rendering", "-v", "3", str(world)],
            env=env, stdout=log, stderr=subprocess.STDOUT))
        ready = None
        first = None
        last = None
        deadline = time.monotonic() + 90 + 4 * (settle + duration)
        last_seen = {}
        render_samples = []
        device_samples = []
        sample = stack.enter_context(device_memory())
        while True:
            if time.monotonic() > deadline:
                raise RuntimeError(f"Timed out measuring {count} sensors, see {label}.log")
            try:
                fields = events.get(timeout=1)
            except Empty:
                if server.poll() is not None:
                    raise RuntimeError(f"Gazebo exited, see {label}.log")
                continue
            if fields is None:
                raise RuntimeError(f"Observer exited, see {label}.log")
            if fields[0] == "scan":
                _, sensor, stamp, digest, columns, beams = fields
                if (int(columns), int(beams)) != (profile["columns"], len(profile["elevations_deg"])):
                    raise RuntimeError(f"Unexpected scan shape {columns} by {beams}")
                scans.add(int(sensor), int(stamp), digest)
                last_seen[int(sensor)] = int(stamp)
            if fields[0] == "stats":
                stats = tuple(map(int, fields[1:]))
                if ready is None and len(scans.sweeps) == count:
                    ready = stats
                if (ready is not None and first is None and
                        stats[1] - ready[1] >= settle * 1e9 and stats[0] - ready[0] >= 2e9):
                    first = stats
                if first is not None and last is None:
                    used = sample()
                    if used is not None:
                        device_samples.append(used)
                    memory = drm_memory(server.pid)
                    if memory is not None:
                        render_samples.append(memory)
                    if stats[0] - first[0] >= duration * 1e9 - 1:
                        last = stats
                        deadline = min(deadline, time.monotonic() + 10)
            if last is not None and sum(stamp > last[0] for stamp in last_seen.values()) == count:
                break
        if first[2] < 0 or last[2] < first[2]:
            raise RuntimeError("Measurement requires cgroup v2 CPU usage")
        result = summarize_run(scans, count, first[0], last[0], (last[1] - first[1]) / 1e9,
                               (last[2] - first[2]) / 1e6, profile["scan_hz"])
        result["physics_hz"] = (last[3] - first[3]) / result["wall_seconds"]
        result["count"] = count
        result["device_peak_mib"] = max(device_samples, default=None)
        result["sampled_peak_drm_memory_mib"] = max(render_samples) / 1024 if render_samples else None
        if not render_samples:
            result["drm_memory_reason"] = "No per-client DRM memory counters sampled for Gazebo"
        stack.close()
        result["launch"] = {
            "ros_domain_id": domain,
            "gz_partition": env["GZ_PARTITION"],
            "gl_renderers": renderers(work, count, env, software),
            "exit_code": server.returncode,
        }
        return result


def aggregate(runs):
    summary = []
    for count in sorted({run["count"] for run in runs}):
        group = [run for run in runs if run["count"] == count]
        row = {"count": count, "launches": len(group)}
        for key in ("rtf", "cpu_cores", "physics_hz", "wall_target_scans_hz",
                    "sampled_peak_drm_memory_mib", "device_peak_mib"):
            values = [run[key] for run in group if run[key] is not None]
            row[key] = median(values) if values else None
            row[key + "_range"] = [min(values), max(values)] if values else None
        rates = [sensor["distinct_wall_scans_hz"] for run in group for sensor in run["sensors"]]
        row["median_wall_scans_hz"] = median(rates) if rates else None
        row["wall_scans_hz_range"] = [min(rates), max(rates)] if rates else None
        summary.append(row)
    return summary


def host_loadavg():
    return [float(value) for value in Path("/proc/loadavg").read_text().split()[:3]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", choices=HOSTS, help="Benchmark host")
    parser.add_argument("--host-gpu", help="Host GPU reported by the workstation")
    parser.add_argument("--observer", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--counts", type=int, choices=COUNTS, nargs="+", default=COUNTS)
    parser.add_argument("--repeats", type=int, default=7)
    parser.add_argument("--duration", type=float, default=10)
    parser.add_argument("--settle", type=float, default=8)
    parser.add_argument("--software", action="store_true")
    args = parser.parse_args()
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    try:
        if not (root / PROFILE).is_file():
            raise FileNotFoundError
        profile = read_profile(root / PROFILE)
    except (FileNotFoundError, PermissionError):
        print("vlp16-lidar-cost: needs local models (staged Isaac VLP-16 profile)")
        return
    if args.host is None:
        parser.error("--host is required when the staged profile is available")
    if args.host == "local-workstation" and not args.host_gpu:
        parser.error("--host-gpu is required for local-workstation")
    if args.observer is None or not args.observer.is_file():
        parser.error("--observer must point to the built vlp16_observer")
    if args.repeats <= 0 or args.duration <= 0 or args.settle < 0:
        parser.error("require positive repeats and duration and nonnegative settle")
    if len(set(args.counts)) != len(args.counts):
        parser.error("--counts must not contain duplicates")
    total = len(args.counts) * args.repeats
    if total > 101:
        parser.error("each launch needs its own ROS domain (at most 101 launches)")
    domains = iter(secrets.SystemRandom().sample(sorted(set(range(1, 103)) - {73}), total))
    result = {
        "status": "completed",
        "run_env": {
            **gazebo_version(),
            "host": args.host,
            "host_gpu": args.host_gpu,
            "cpu_model": next((line.split(":", 1)[1].strip()
                               for line in Path("/proc/cpuinfo").read_text().splitlines()
                               if line.startswith("model name")), None),
            "gazebo_version": subprocess.check_output(["gz", "sim", "--version"],
                                                       text=True).splitlines()[0],
            "renderer": "ogre2 headless EGL",
            "software_requested": args.software,
            "ros_discovery": "LOCALHOST",
            "gz_ip": "127.0.0.1",
            "launches": [],
        },
        "device_memory_metric": "peak NVML used MiB on device 0 across all processes at stats callbacks",
        "cpu_metric": "container cgroup v2 user and system CPU, including the scan observer",
        "drm_memory_metric": "maximum sampled sum of DRM client allocation regions in the Gazebo process group",
        "scan_model": "instantaneous full-circle Gazebo snapshots at rotary sweep cadence",
        "scene_geometry_m": SCENE_GEOMETRY_M,
        "profile": profile,
        "settings": {"physics_hz": 60, "real_time_factor_cap": 1,
                     "min_settle_wall_s": args.settle, "min_warmup_sim_s": 2,
                     "min_measure_sim_s": args.duration},
        "cadence_law": "per sensor: 10 sweeps/sim s; wall prediction = 10 Hz × measured RTF",
        "scan_identity": "sensor plus simulation timestamp; SHA-256 over native range doubles tracks equal geometry",
        "scene": "Isaac S4 LiDAR-only room from bench_lidar.py (Isaac #35, part 6)",
        "isaac_reference": ISAAC,
        "runs": [],
    }
    logs = args.out.parent / (args.out.stem + "-logs")
    logs.mkdir(parents=True, exist_ok=True)
    for trial in range(args.repeats):
        for count in args.counts:
            label = f"count-{count}-trial-{trial + 1}"
            load_before = host_loadavg()
            run = run_arm(args.observer.resolve(), profile, count, next(domains),
                          args.software, args.duration, args.settle, logs, label)
            load_after = host_loadavg()
            result["run_env"].setdefault("load_avg_1m_before", load_before[0])
            result["run_env"]["load_avg_1m_after"] = load_after[0]
            launch = run.pop("launch")
            if launch.get("gl_renderers"):
                result["run_env"]["renderer"] = ", ".join(launch["gl_renderers"])
            launch.update(load_avg_1m_before=load_before[0], load_avg_1m_after=load_after[0],
                          host_loadavg_before=load_before, host_loadavg_after=load_after)
            result["run_env"]["launches"].append({"count": count, "trial": trial + 1, **launch})
            run["trial"] = trial + 1
            result["runs"].append(run)
            result["summary"] = aggregate(result["runs"])
            args.out.write_text(json.dumps(result, indent=2) + "\n")
            print(label, next(row for row in result["summary"] if row["count"] == count), flush=True)


if __name__ == "__main__":
    main()
