"""Gazebo ogre2 camera capture and image measurements."""
import json
import math
import os
from pathlib import Path
import shutil
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory

from .interaction import SPEED, WARMUP, setup
from .probe import ROOT, World, box, link, profile
from .l2 import target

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


def camera(world, directory, eye, look_at, size, hfov, fps, *, stamped=False):
    forward, _, _ = camera_axes(eye, look_at)
    yaw = math.atan2(forward[1], forward[0])
    pitch = -math.asin(forward[2])
    pose = " ".join(map(str, (*eye, 0, pitch, yaw)))
    w, h = size
    world.real_time_factor = 1
    world.camera_topic = "/physics/evidence/image"
    save = "" if stamped else f'<save enabled="true"><path>{directory}</path></save>'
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
            {save}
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
    path = ROOT / os.environ.get("PHYSICS_ARTIFACT_DIR", "test/results/artifacts")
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


def isaac_viz_frames():
    reference = json.loads((ROOT / "test/isaac_ref/D1-viz-6.0.1.json").read_text())
    return {point["stiffness"]: point["frames"] for point in reference["per_k"].values()}


def camera_samples(directory, dt, count, *, steps=None):
    images = sorted(directory.glob("*.ppm"), key=lambda path: int(path.stem))
    if steps is not None:
        by_step = {round(int(path.stem) / (1e9 * dt)): path for path in images}
        missing = set(steps) - by_step.keys()
        if missing:
            raise RuntimeError(f"Missing camera images at Isaac physics steps {sorted(missing)}")
        return [(step, by_step[step]) for step in steps]
    moving = [(round(int(path.stem) / (1e9 * dt)), path) for path in images
              if 1 <= int(path.stem) / 1e9 < 6]
    if len(moving) < count:
        raise RuntimeError(f"Only {len(moving)} stamped ramp images, expected at least {count}")
    start = 1e9
    return [min(moving, key=lambda pair: abs(int(pair[1].stem) - (start + 4.98e9 * i / (count - 1))))
            for i in range(count)]


def segment_edges(image):
    """Find the right blue plate boundary and left green marker boundary."""
    pixels = image.load()
    edges = []
    for y in range(image.height // 3, 2 * image.height // 3):
        blue, green = [], []
        for x in range(image.width):
            r, g, b = pixels[x, y][:3]
            if b > 1.4*r and b > 1.35*g and b > 65:
                blue.append(x)
            if g > 1.6*r and g > 1.5*b and g > 90:
                green.append(x)
        if blue and green:
            edges.append((max(blue) + 1, min(green)))
    if not edges:
        raise RuntimeError("plate and command-reference marker are not visible")
    return tuple(mean(axis) for axis in zip(*edges))


def panel_size(camera_size):
    width, height = camera_size
    return 2 * width, height


def viz(isaac_matched=False, *, record_ramp=None, video=True):
    encoder = require_video_encoder() if video else None
    from PIL import Image, ImageDraw

    fps = 60
    size, hfov = (960, 540), .65
    folder = artifact_directory() / "isaac-matched" if isaac_matched else artifact_directory()
    folder.mkdir(parents=True, exist_ok=True)
    both, frames, quality = [], [], []
    reference = isaac_viz_frames() if isaac_matched else {}
    for k in (1e4, 1e6):
        world, command, _ = setup(k, "push", isaac_matched, ("noFF",))
        if isaac_matched:
            # The probe evaluates force at the start of the step. Isaac commands
            # use the timestamp of the resulting post-step sample.
            world.joints[0]["target"] = dict(command, start=command["start"] - world.dt)
        depth = .88
        eye, look_at = (.05, -.5-depth, .32), (.05, 0, .32)
        pixels_per_m = size[0] / (2 * depth * math.tan(hfov / 2))
        # The unloaded ramp runs first, then the plate reaches the cube.
        world.models = world.models[:3]
        world.joints = world.joints[:1]
        world.bodies = world.bodies[:2]
        world.models[0] = material(world.models[0].replace("300 300 0.1", "40 16 0.1"), ".42 .50 .64 1")
        # Segment the near face independently from the plate's receding sides.
        plate_face = ('<visual name="near_face"><pose>0 -.50005 0 0 0 0</pose><geometry>'
                      + box(".1 .0001 .6") + '</geometry></visual>')
        world.models[1] = material(world.models[1], ".24 .26 .28 1").replace(
            "</link>", material(plate_face, ".04 .13 .98 1") + "</link>", 1)
        world.models[2] = material(world.models[2], ".98 .25 .04 1")
        marker = '<link name="body"><visual name="bar"><geometry>' + box(".02 .06 .88") + "</geometry></visual></link>"
        world.model("command_reference", material(marker, ".02 1 .05 1", ".02 .95 .05 1"),
                    ".06 -.4699 .48 0 0 0", static=True)
        world.bodies.append(dict(model="command_reference", mode="teleport",
                                 motion=[dict(command, offset=.06),
                                         profile(-.4699), profile(.48), profile(0)]))
        panels = []
        with TemporaryDirectory(prefix="gz-d1-viz-") as temporary:
            directory = Path(temporary)
            camera(world, directory, eye, look_at, size, hfov, 2 * fps if record_ramp else fps, stamped=True)
            world.camera_output = directory
            world.bodies.append(dict(model="camera", link="mount", mode="teleport",
                                     motion=[dict(command, offset=eye[0]), profile(eye[1]),
                                             profile(eye[2]), profile(math.pi/2)]))
            samples = world.run(headless_rendering=True)
            reference_frames = reference.get(k)
            steps = [frame["step"] for frame in reference_frames] if reference_frames else None
            for index, (step, path) in enumerate(camera_samples(directory, world.dt, 32, steps=steps)):
                sample_id = step if isaac_matched else step - round(1 / world.dt)
                time = sample_id * world.dt
                _, _, bodies = samples[step - 1]
                plate, cube = bodies[:2]
                command_x = target(command, step * world.dt)
                backoff = abs(command_x-plate[0])*1000
                in_contact = bool(plate[8])
                ramp_time = time - WARMUP if isaac_matched else time
                steady = ramp_time >= .5 and (ramp_time < 1.9 or ramp_time >= 2.5)
                with Image.open(path) as source:
                    image = source.convert("RGB")
                quality.append(statistics(image))
                plate_edge, marker_edge = segment_edges(image)
                expected_gap = backoff / 1000 * pixels_per_m
                measured = marker_edge - plate_edge
                png = folder / f"D1-{int(k)}-{index:02}.png"
                frames.append(dict(i=index, t_s=time, k=k, cmd_x_m=command_x, actual_x_m=plate[0],
                                   backoff_mm=backoff, cube_x_m=cube[0], cube_speed_mps=cube[7],
                                   steady=steady, gap_px=measured, expected_gap_px=expected_gap,
                                   in_contact=in_contact, physics_step=step, sensor_stamp_ns=int(path.stem),
                                   sample_id=sample_id, sample_dt_s=world.dt,
                                   marker_edge_px=marker_edge, plate_edge_px=plate_edge,
                                   pixels_per_m=pixels_per_m,
                                   png=relative(png)))
                draw = ImageDraw.Draw(image)
                draw.rectangle((16, 16, 440, 73), fill="#172238")
                draw.text((28, 24), f"k={k:.0e} N/m   t={time:.2f} s   back-off={backoff:.3f} mm", fill="white")
                draw.text((28, 47), f"cmd_x={command_x:.4f}  actual_x={plate[0]:.4f}  cube_x={cube[0]:.4f} m  v={cube[7]:.3f} m/s",
                          fill="white")
                panels.append(image)
            if record_ramp:
                record_ramp(k, directory)
        both.append(panels)
    # Save the source panels, then combine identical timestamps side by side.
    composite = []
    for index, (left, right) in enumerate(zip(*both)):
        for image, j in ((left, index), (right, index+len(both[0]))):
            image.save(ROOT / frames[j]["png"])
        pair = Image.new("RGB", panel_size(left.size))
        pair.paste(left, (0, 0))
        pair.paste(right, (left.width, 0))
        composite.append(pair)
    gif = folder / "D1-side-by-side.gif"
    composite[0].save(gif, save_all=True, append_images=composite[1:], duration=125, loop=0)
    mp4 = None
    if video:
        mp4 = relative(encode_video(composite, folder / "D1-side-by-side.mp4", encoder=encoder))
    return viz_result(isaac_matched, fps, frames, quality, relative(gif), mp4, video)


def viz_result(isaac_matched, fps, frames, quality, gif, mp4, video):
    return (dict(isaac_matched=isaac_matched, fps=fps, speed_mps=SPEED,
                 cube_damping_Ns_per_m=.2 if isaac_matched else 0),
            dict(frames=frames, frame_checks=quality, gif=gif, mp4=mp4,
                 video_requested=video,
                 artifacts=dict(png=[frames[8]["png"], frames[40]["png"]],
                                mp4=mp4)), [], [])


def require_video_encoder():
    requested = os.environ.get("PHYSICS_FFMPEG") or "ffmpeg"
    encoder = shutil.which(requested)
    if encoder is None:
        raise RuntimeError("FFmpeg is required for D1-viz MP4 output. Install ffmpeg on PATH, "
                           "set PHYSICS_FFMPEG to an executable, or pass --no-video.")
    return encoder


def encode_video(images, mp4, *, encoder=None):
    encoder = encoder or require_video_encoder()
    mp4.unlink(missing_ok=True)
    with TemporaryDirectory(prefix="gz-d1-encode-") as temporary:
        for i, image in enumerate(images):
            image.save(Path(temporary) / f"{i:03}.png")
        subprocess.run([encoder, "-y", "-loglevel", "error", "-framerate", "8", "-i",
                        f"{temporary}/%03d.png", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(mp4)], check=True)
    return mp4
