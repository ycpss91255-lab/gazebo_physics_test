import argparse
from math import isclose
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from common.schema import gazebo_result, write

ITEM = "urdf-inertial-fidelity"
MASS = 7.5
DIAGONAL = [.021, .034, .047]
COLLIDER_WORLD = [.3, -.2, .65]
URDF = """<robot name="fidelity">
 <link name="base_link">
   <inertial><mass value="1"/><inertia ixx=".01" ixy="0" ixz="0" iyy=".01" iyz="0" izz=".01"/></inertial>
   <visual><geometry><box size=".05 .05 .05"/></geometry></visual>
 </link>
 <link name="probe_link">
   <inertial><mass value="7.5"/><inertia ixx=".021" ixy="0" ixz="0" iyy=".034" iyz="0" izz=".047"/></inertial>
   <collision><origin xyz=".30 -.20 .15" rpy="0 0 0"/><geometry><box size=".2 .3 .4"/></geometry></collision>
   <visual><origin xyz=".30 -.20 .15" rpy="0 0 0"/><geometry><box size=".2 .3 .4"/></geometry></visual>
 </link>
 <joint name="j" type="fixed">
   <origin xyz="0 0 .5" rpy="0 0 0"/><parent link="base_link"/><child link="probe_link"/>
 </joint>
 <gazebo reference="j"><preserveFixedJoint>true</preserveFixedJoint></gazebo>
</robot>"""


def imported_sdf():
    with TemporaryDirectory(prefix="gz-import-fidelity-") as directory:
        urdf = Path(directory) / "fidelity.urdf"
        urdf.write_text(URDF)
        return subprocess.run(["gz", "sdf", "-p", str(urdf)], check=True,
                              capture_output=True, text=True).stdout


def inspect(sdf):
    model = ET.fromstring(sdf).find("model")
    frames = {element.attrib["name"]: element for element in model
              if element.tag in {"link", "joint", "frame"}}
    probe = frames["probe_link"]

    def xyz(element, default_frame):
        pose = element.find("pose")
        if pose is None:
            values, reference = [0] * 6, default_frame
        else:
            values = [float(value) for value in pose.text.split()]
            reference = pose.attrib.get("relative_to", default_frame)
        if any(values[3:]):
            raise ValueError("the unrotated import fixture contains an unexpected rotation")
        if reference in (None, "__model__"):
            return values[:3]
        parent = frames[reference]
        parent_default = parent.findtext("child") if parent.tag == "joint" else parent.get("attached_to")
        offset = xyz(parent, parent_default)
        return [a + b for a, b in zip(values[:3], offset, strict=True)]

    inertia = probe.find("inertial/inertia")
    return dict(mass_kg=float(probe.findtext("inertial/mass")),
                inertia_diagonal_kg_m2=[float(inertia.findtext(key)) for key in ("ixx", "iyy", "izz")],
                collider_world_xyz_m=xyz(probe.find("collision"), "probe_link"))


def main():
    parser = argparse.ArgumentParser(description="Measure Gazebo URDF mass, inertia, and collision origin fidelity")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    measured = inspect(imported_sdf())
    expected = dict(mass_kg=MASS, inertia_diagonal_kg_m2=DIAGONAL, collider_world_xyz_m=COLLIDER_WORLD)
    checks = [
        {"id": "mass_preserved", "pass": isclose(measured["mass_kg"], MASS, abs_tol=1e-4)},
        {"id": "inertia_preserved", "pass": all(isclose(a, b, abs_tol=1e-5)
                                                 for a, b in zip(measured["inertia_diagonal_kg_m2"], DIAGONAL))},
        {"id": "collider_origin_preserved", "pass": all(isclose(a, b, abs_tol=1e-3)
                                                         for a, b in zip(measured["collider_world_xyz_m"],
                                                                         COLLIDER_WORLD))},
    ]
    result = gazebo_result(ITEM, Path(__file__).stem, dict(expected=expected, preserve_fixed_joint=True),
                           measured, [], checks=checks)
    write(args.out, result)
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
