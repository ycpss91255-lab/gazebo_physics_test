import json
from xml.etree import ElementTree as ET

from .probe import World

YS = tuple(round((i - 8) * .05, 3) for i in range(17))
ZS = tuple(round(.13 - i * .01, 3) for i in range(13))
RAY_X = -1.5
RAY_LENGTH = 3.5
OPEN_X = -.405
TIME_STEP = 1 / 60
STEPS = 3


class Survey(World):
    def __init__(self, model, mesh_directory):
        super().__init__(TIME_STEP, STEPS * TIME_STEP)
        for uri in model.findall(".//mesh/uri"):
            if not uri.text.startswith("file:"):
                uri.text = (mesh_directory / uri.text).resolve().as_uri()
        self.models.append(ET.tostring(model, encoding="unicode"))

    def write(self, directory):
        world = super().write(directory)
        spec = directory / "spec.json"
        settings = json.loads(spec.read_text())
        settings["rays"] = [dict(x=RAY_X, y=y, z=z, length=RAY_LENGTH) for z in ZS for y in YS]
        spec.write_text(json.dumps(settings))
        scene = ET.parse(world)
        physics = scene.find("world/physics")
        detector = ET.SubElement(ET.SubElement(physics, "dart"), "collision_detector")
        detector.text = "bullet"
        scene.write(world, encoding="unicode")
        return world


def summarize(hits):
    expected = len(YS) * len(ZS)
    if len(hits) != expected:
        raise ValueError(f"expected {expected} Gazebo physics ray results, received {len(hits)}")
    rows = [hits[i:i + len(YS)] for i in range(0, expected, len(YS))]
    mask = ["".join("." if hit is None or hit >= OPEN_X else "#" for hit in row) for row in rows]
    return dict(grid_hit_x_m=rows, map_top_to_bottom=mask, open_cells=sum(row.count(".") for row in mask))


def measure(model, mesh_directory):
    samples = Survey(model, mesh_directory).run()
    hits = samples[-1][3] if len(samples[-1]) == 4 else []
    return summarize(hits)
