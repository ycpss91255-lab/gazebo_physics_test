import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

from common.drive import critical, fixture
from common.probe import World, box, profile

MASS_KG = 10
TARGET_M = 0.3
STIFFNESS = 5000
DT_S = .001


def lift_profile():
    command = profile(TARGET_M)
    for start in reversed(range(4, 124, 4)):
        command = profile(0 if start % 8 == 4 else TARGET_M,
                          end=start + 4, next=command)
    return profile(TARGET_M, end=4, next=command)


def write_scene(directory):
    directory.mkdir(parents=True, exist_ok=True)
    world = World(DT_S, 128)
    world.real_time_factor = 1
    fixture(world, "lift", STIFFNESS, critical(STIFFNESS, MASS_KG), lift_profile(),
            mass=MASS_KG)
    model = ET.fromstring(world.models[0])
    arm = model.find('link[@name="arm"]')
    arm.append(ET.fromstring(
        '<visual name="load"><geometry>' + box("0.22 0.22 0.10") +
        '</geometry><material><diffuse>.09 .64 .85 1</diffuse></material></visual>'
    ))
    world.models[0] = ET.tostring(model, encoding="unicode")
    world.systems.append(
        '<plugin filename="gz-sim-scene-broadcaster-system" '
        'name="gz::sim::systems::SceneBroadcaster"/>'
    )
    world.model("target", '<link name="marker"><visual name="target_line">'
                '<geometry><box><size>0.06 0.6 0.009</size></box></geometry>'
                '<material><ambient>1 .6 .05 1</ambient><diffuse>1 .6 .05 1</diffuse>'
                '</material></visual></link>', pose=f"0 0 {0.2 + TARGET_M} 0 0 0", static=True)
    world.model("pedestal", '<link name="stand"><visual name="frame">'
                '<geometry><box><size>0.38 0.38 0.13</size></box></geometry>'
                '<material><diffuse>.18 .29 .45 1</diffuse></material>'
                '</visual></link>', pose="0 0 -.18 0 0 0", static=True)
    return world.write(directory)


def main():
    parser = argparse.ArgumentParser(description="Write the A-212 live Gazebo world and probe spec.")
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    print(write_scene(args.out.resolve()))


if __name__ == "__main__":
    main()
