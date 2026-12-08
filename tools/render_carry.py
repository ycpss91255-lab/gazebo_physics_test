"""Capture two Gazebo ogre2 camera sequences for the B-218 evidence video."""

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src/script"))

from common.kinematic import carry_world
from common.laws import critical_speed


def order_frames(directory):
    frames = sorted(directory.glob("evidence_*.png"), key=lambda p: int(p.stem.rsplit("_", 1)[1]))
    if not frames:
        frames = sorted(directory.glob("*::evidence_*.png"), key=lambda p: int(p.stem.rsplit("_", 1)[1]))
    for index, frame in enumerate(frames):
        frame.rename(directory / f"frame_{index:06d}.png")
    return len(frames)


def record(directory):
    for label, fraction in (("subcritical", 0.9), ("supercritical", 1.1)):
        frames = (directory / label).resolve()
        frames.mkdir(parents=True, exist_ok=True)
        speed = fraction * critical_speed(0.5, 1.1)
        world = carry_world([("velocity", 0.5, speed)], 1, 5)
        world.real_time_factor = 1
        world.camera_topic = "/physics/carry/image"
        world.models[0] = world.models[0].replace("300 300 0.1", "40 12 0.1")
        for index, color in ((1, "0.05 0.32 0.7 1"), (2, "0.94 0.32 0.03 1")):
            world.models[index] = world.models[index].replace(
                "</visual>", f"<material><ambient>{color}</ambient><diffuse>{color}</diffuse></material></visual>"
            )
        world.systems.append(f"""
          <plugin filename="gz-sim-sensors-system" name="gz::sim::systems::Sensors">
            <render_engine>ogre2</render_engine>
          </plugin>
          <light name="sun" type="directional"><cast_shadows>true</cast_shadows>
            <diffuse>0.9 0.9 0.9 1</diffuse><direction>-0.3 0.2 -1</direction>
          </light>
          <model name="camera"><static>true</static><pose>8 -16 7 0 0.32 1.57079632679</pose>
            <link name="mount"><sensor name="evidence" type="camera">
              <topic>{world.camera_topic}</topic><always_on>true</always_on><update_rate>24</update_rate>
              <camera><horizontal_fov>1.2</horizontal_fov>
                <image><width>768</width><height>432</height><format>R8G8B8</format></image>
                <clip><near>0.1</near><far>80</far></clip>
                <save enabled="true"><path>{frames}</path></save>
              </camera>
            </sensor></link>
          </model>""")
        world.run(headless_rendering=True)
        if order_frames(frames) < 48:
            raise RuntimeError(f"camera delivered fewer than 48 frames to {frames}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", required=True, type=Path)
    record(parser.parse_args().frames)
