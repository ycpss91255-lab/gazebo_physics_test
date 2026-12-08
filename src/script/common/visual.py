"""Gazebo ogre2 camera capture and image measurements."""
import json
import math
import os
from pathlib import Path
import shutil
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory

from .interaction import SPEED, command_time, setup
from .l2 import target
from .probe import ROOT, World, box, link, profile

PARTS = {
    "base": ((0, 0, .15), (.8, .5, .3), ".9 .1 .1 1"),
    "mast": ((.34, 0, .75), (.12, .4, 1.2), ".1 .3 .9 1"),
    "fork_left": ((.6, -.12, .075), (.6, .08, .05), ".9 .8 .1 1"),
    "fork_right": ((.6, .12, .075), (.6, .08, .05), ".9 .8 .1 1"),
}


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def unit(vector):
    return tuple(x / math.hypot(*vector) for x in vector)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def camera_axes(eye, look_at):
    forward = unit(subtract(look_at, eye))
    right = unit((forward[1], -forward[0], 0))
    up = (right[1]*forward[2], -right[0]*forward[2],
          right[0]*forward[1] - right[1]*forward[0])
    return forward, right, up


def project(point, eye, look_at, hfov, width, height):
    forward, right, up = camera_axes(eye, look_at)
    relative = subtract(point, eye)
    scale = dot(relative, forward) * math.tan(hfov/2)
    return dot(relative, right)/scale, dot(relative, up)/scale * width/height


def material(text, color, emission=None):
    extra = f"<emissive>{emission}</emissive>" if emission else ""
    return text.replace("</visual>", f"<material><ambient>{color}</ambient><diffuse>{color}</diffuse>"
                        f"{extra}</material></visual>")


def solid(world, name, center, dimensions, color):
    geometry = box(" ".join(map(str, dimensions)))
    content = material(link("body", 1, geometry=geometry, gravity=False), color)
    world.model(name, content, " ".join(map(str, (*center, 0, 0, 0))), static=True)


def camera(world, directory, eye, look_at, size, hfov, fps):
    forward, _, _ = camera_axes(eye, look_at)
    yaw = math.atan2(forward[1], forward[0])
    pitch = -math.asin(forward[2])
    pose = " ".join(map(str, (*eye, 0, pitch, yaw)))
    w, h = size
    world.real_time_factor = 1
    world.camera_topic = "/physics/evidence/image"
    world.systems.append(f"""
      <scene><ambient>.65 .65 .65 1</ambient><background>.38 .42 .49 1</background></scene>
      <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors">
        <render_engine>ogre2</render_engine>
      </plugin>
      <light name="key" type="directional"><cast_shadows>true</cast_shadows>
        <diffuse>.8 .8 .8 1</diffuse><direction>-.3 .2 -1</direction>
      </light>
      <model name="camera"><static>true</static><pose>{pose}</pose>
        <link name="mount"><sensor name="evidence" type="camera">
          <topic>{world.camera_topic}</topic><always_on>true</always_on><update_rate>{fps}</update_rate>
          <camera><horizontal_fov>{hfov}</horizontal_fov>
            <image><width>{w}</width><height>{h}</height><format>R8G8B8</format></image>
            <clip><near>.1</near><far>100</far></clip>
            <save enabled="true"><path>{directory}</path></save>
          </camera>
        </sensor></link>
      </model>""")


def frame_paths(directory):
    paths = sorted(directory.glob("*.png"), key=lambda p: int(p.stem.rsplit("_", 1)[1]))
    if not paths:
        raise RuntimeError(f"Gazebo camera returned no frames in {directory}")
    return paths


def statistics(image):
    from PIL import ImageStat

    rgb = image.convert("RGB")
    luminance = rgb.convert("L")
    low, high = luminance.getextrema()
    return dict(mean_lum=ImageStat.Stat(luminance).mean[0],
                nonblack_frac=sum(luminance.histogram()[12:]) / (rgb.width * rgb.height),
                channel_std=min(ImageStat.Stat(rgb).stddev), lum_span=high-low)


def artifact_directory():
    path = ROOT / "test/results/artifacts"
    path.mkdir(parents=True, exist_ok=True)
    return path


def relative(path):
    return path.relative_to(ROOT).as_posix()


def visual_metric(isaac_matched=False):
    from PIL import Image

    eye, look_at = (5.5, -5.5, 3.6), (.25, 0, .55)
    size, hfov = (1280, 720), 1.2864
    world = World(1/60 if isaac_matched else .001, 2)
    for i in range(12):
        for j in range(12):
            color = ".62 .62 .64 1" if (i+j) % 2 else ".24 .24 .27 1"
            solid(world, f"tile_{i}_{j}", (i-5.5, j-5.5, -.01), (1, 1, .02), color)
    for name, (center, dimensions, color) in PARTS.items():
        solid(world, name, center, dimensions, color)
    with TemporaryDirectory(prefix="gz-visual-") as temp:
        directory = Path(temp)
        world.inventory_path = directory / "inventory.json"
        camera(world, directory, eye, look_at, size, hfov, 8)
        world.run(headless_rendering=True)
        manifest = json.loads(world.inventory_path.read_text())
        folder = artifact_directory() / "isaac-matched" if isaac_matched else artifact_directory()
        folder.mkdir(parents=True, exist_ok=True)
        png = folder / "209-frame.png"
        shutil.copyfile(frame_paths(directory)[-1], png)
    boxes = {name: (values[:3], values[3:]) for name, *values in manifest["boxes"]}
    parts = []
    for name, (center, dimensions, _) in PARTS.items():
        observed_center, observed_dimensions = boxes[name]
        parts.append(dict(name=name, pose_err_m=math.dist(center, observed_center),
                          dim_err_m=math.dist(dimensions, observed_dimensions),
                          ndc=project(observed_center, eye, look_at, hfov, *size)))
    with Image.open(png) as image:
        frame = statistics(image)
    # The scene ambient light replaces the Isaac dome. Ogre materials are inline.
    inventory = dict(cubes=len(boxes), lights=manifest["lights"]+1, cameras=manifest["cameras"], materials=manifest["materials"])
    return (dict(dt_s=world.dt, steps=world.steps, isaac_matched=isaac_matched),
            dict(inventory=inventory, parts=parts, frame=frame, png=relative(png),
                 artifacts=dict(png=[relative(png)])), [], [])


def gap(image):
    """Estimate the horizontal gap on rows containing both coloured bodies."""
    estimates = []
    pixels = image.load()
    for y in range(image.height // 4, 3 * image.height // 4):
        blue, green = [], []
        for x in range(image.width):
            r, g, b = pixels[x, y][:3]
            if b > 1.4*r and b > 1.35*g and b > 65:
                blue.append(x)
            if g > 1.6*r and g > 1.5*b and g > 90:
                green.append(x)
        if blue and green:
            distances = (min(green)-max(blue)-1, min(blue)-max(green)-1)
            estimates.append(max(0, *distances))
    if not estimates:
        raise RuntimeError("plate and command-reference marker are not visible")
    # The lower quantile limits perspective bias from measuring unrelated edges.
    return mean(sorted(estimates)[len(estimates)//4:3*len(estimates)//4]) if len(estimates) > 3 else mean(estimates)


def viz(isaac_matched=False):
    from PIL import Image, ImageDraw

    fps = 24 if isaac_matched else 8
    eye, look_at = (-.8, -7, 2.6), (1.1, 0, .3)
    size, hfov = (960, 540), .8
    folder = artifact_directory() / "isaac-matched" if isaac_matched else artifact_directory()
    folder.mkdir(parents=True, exist_ok=True)
    both, frames, quality = [], [], []
    for k in (1e4, 1e6):
        world, command, _ = setup(k, "push", isaac_matched, ("noFF",))
        # The unloaded ramp runs first, then the plate reaches the cube.
        world.models = world.models[:3]
        world.joints = world.joints[:1]
        world.bodies = world.bodies[:2]
        world.models[0] = material(world.models[0].replace("300 300 0.1", "40 16 0.1"), ".42 .50 .64 1")
        world.models[1] = material(world.models[1], ".04 .13 .98 1")
        world.models[2] = material(world.models[2], ".98 .25 .04 1")
        marker = '<link name="body"><visual name="bar"><geometry>' + box(".02 .06 1") + "</geometry></visual></link>"
        world.model("command_reference", material(marker, ".02 1 .05 1", ".02 .95 .05 1"),
                    ".06 -.515 .52 0 0 0", static=True)
        world.bodies.append(dict(model="command_reference", mode="teleport",
                                 motion=[dict(command, offset=.06, start=command["start"] + (world.dt if isaac_matched else 0)),
                                         profile(-.515), profile(.52), profile(0)]))
        panels = []
        with TemporaryDirectory(prefix="gz-d1-viz-") as temporary:
            directory = Path(temporary)
            camera(world, directory, eye, look_at, size, hfov, fps)
            samples = world.run(headless_rendering=True)
            paths = frame_paths(directory)
            # The sensor's initial image is at the first physics tick.
            ticks = [60 + round(i * 419 / 31) for i in range(32)]
            times = [tick / 60 for tick in ticks]
            for index, time in enumerate(times):
                path = paths[min(round(time * fps), len(paths)-1)]
                step = min(max(round(time / world.dt) - 1 + int(isaac_matched), 0), len(samples)-1)
                _, _, bodies = samples[step]
                plate, cube = bodies[:2]
                command_x = target(command, command_time(samples[step][0], world.dt, isaac_matched))
                backoff = abs(command_x-plate[0])*1000
                steady = 1.5 <= time < 3
                image = Image.open(path).convert("RGB")
                quality.append(statistics(image))
                a = project((command_x+.05, -.5, .5), eye, look_at, hfov, *size)[0]
                b = project((plate[0]+.05, -.5, .5), eye, look_at, hfov, *size)[0]
                expected_gap = abs(a-b)*size[0]/2
                measured = gap(image) if steady else None
                png = folder / f"D1-{int(k)}-{index:02}.png"
                frames.append(dict(i=index, t_s=time, k=k, cmd_x_m=command_x, actual_x_m=plate[0],
                                   backoff_mm=backoff, cube_x_m=cube[0], cube_speed_mps=cube[7],
                                   steady=steady, gap_px=measured, expected_gap_px=expected_gap,
                                   png=relative(png)))
                draw = ImageDraw.Draw(image)
                draw.rectangle((16, 16, 440, 73), fill="#172238")
                draw.text((28, 24), f"k={k:.0e} N/m   t={time:.2f} s   back-off={backoff:.3f} mm", fill="white")
                draw.text((28, 47), f"cmd_x={command_x:.4f}  actual_x={plate[0]:.4f}  cube_x={cube[0]:.4f} m  v={cube[7]:.3f} m/s",
                          fill="white")
                panels.append(image)
        both.append(panels)
    # Save the source panels, then combine identical timestamps side by side.
    composite = []
    for index, (left, right) in enumerate(zip(*both)):
        for image, j in ((left, index), (right, index+len(both[0]))):
            image.save(ROOT / frames[j]["png"])
        pair = Image.new("RGB", (1280, 360))
        pair.paste(left.resize((640, 360)), (0, 0))
        pair.paste(right.resize((640, 360)), (640, 0))
        composite.append(pair)
    gif = folder / "D1-side-by-side.gif"
    composite[0].save(gif, save_all=True, append_images=composite[1:], duration=125, loop=0)
    mp4 = folder / "D1-side-by-side.mp4"
    encoder = os.environ.get("PHYSICS_FFMPEG") or shutil.which("ffmpeg")
    if encoder:
        with TemporaryDirectory(prefix="gz-d1-encode-") as temporary:
            for i, image in enumerate(composite):
                image.save(Path(temporary) / f"{i:03}.png")
            subprocess.run([encoder, "-y", "-loglevel", "error", "-framerate", "8", "-i",
                            f"{temporary}/%03d.png", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(mp4)], check=True)
    return (dict(isaac_matched=isaac_matched, fps=fps, speed_mps=SPEED),
            dict(frames=frames, frame_checks=quality, gif=relative(gif), mp4=relative(mp4) if mp4.exists() else None,
                 artifacts=dict(png=[frames[8]["png"], frames[40]["png"]],
                                mp4=relative(mp4) if mp4.exists() else None)), [], [])
