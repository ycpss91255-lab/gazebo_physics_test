"""Measure B-220 pose-only variants independently of the law runs."""
import argparse
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

from .schema import run_env
from .engine_version import gazebo_version
from .l2 import carrier, ground, linear, payload, target
from .probe import ROOT, World, box

ISAAC_DT = 1 / 60
WARMUP = 1
SWEEP = 5
MOTION = linear(0.4, WARMUP, SWEEP)
CARRIERS = ("static", "dynamic")
SURFACE = {"soft_cfm": "0", "soft_erp": "0.8"}
ODE_SURFACE = {**SURFACE, "max_vel": "10", "min_depth": "0"}
CONFIGURATIONS = {
    "bullet-featherstone-1ms": dict(dt=.001, engine="bullet-featherstone"),
    "bullet-featherstone-60hz": dict(dt=ISAAC_DT, engine="bullet-featherstone"),
    "dart-60hz": dict(dt=ISAAC_DT),
    "dart-240hz": dict(dt=ISAAC_DT / 4),
    "dart-1ms": dict(dt=.001),
    "dart-025ms": dict(dt=.00025),
    "dart-fcl-dantzig": dict(dt=.001, detector="fcl", solver="dantzig"),
    "dart-bullet-pgs": dict(dt=.001, detector="bullet", solver="pgs"),
    "dart-ode-dantzig-surface": dict(dt=.001, detector="ode", solver="dantzig", contact_tuning=True),
    "dart-dart-pgs-surface": dict(dt=.001, detector="dart", solver="pgs", contact_tuning=True),
}


class TeleportWorld(World):
    def __init__(self, *, dt, engine="dartsim", detector=None, solver=None, contact_tuning=False):
        super().__init__(dt, WARMUP + SWEEP)
        self.engine = engine
        self.detector = detector
        self.solver = solver
        self.contact_tuning = contact_tuning
        self.sim_options = ("--physics-engine", f"gz-physics-{engine}-plugin")
        ground(self)
        for index, (kind, recipe) in enumerate(zip(CARRIERS, ("teleport", "dynamic_pose"))):
            y = 4 * index
            plate, cube = f"plate_{kind}", f"cube_{kind}"
            carrier(self, plate, box("0.1 1 0.6"), (0, y, .3), MOTION, recipe, cube)
            payload(self, cube, .3, 1, (1, y, .15), damping=.2)

    def write(self, directory):
        path = super().write(directory)
        scene = ET.parse(path)
        if self.detector or self.solver:
            dart = ET.SubElement(scene.find(".//physics"), "dart")
            if self.detector:
                ET.SubElement(dart, "collision_detector").text = self.detector
            if self.solver:
                ET.SubElement(ET.SubElement(dart, "solver"), "solver_type").text = self.solver
        if self.contact_tuning:
            for contact in scene.findall(".//surface/contact"):
                for engine, values in (("ode", ODE_SURFACE), ("bullet", SURFACE)):
                    settings = ET.SubElement(contact, engine)
                    for key, value in values.items():
                        ET.SubElement(settings, key).text = value
        scene.write(path, encoding="unicode")
        return path


def summarize(world, samples, *, isaac_displacement):
    lanes = []
    for index, kind in enumerate(CARRIERS):
        plate_index = 2 * index
        cube_index = plate_index + 1
        start = samples[round(WARMUP / world.dt) - 1][2][cube_index][0]
        final = samples[-1][2][cube_index]
        displacement = final[0] - start
        relative_error = displacement / isaac_displacement - 1
        lanes.append(dict(
            carrier=kind, cube_baseline_x_m=start, cube_final_x_m=final[0],
            cube_displacement_m=displacement, relative_displacement_error=relative_error,
            within_5_percent=abs(relative_error) <= .05, cube_final_z_m=final[2],
            cube_peak_speed_mps=max(bodies[cube_index][7] for _, _, bodies in samples),
            plate_peak_speed_mps=max(bodies[plate_index][7] for _, _, bodies in samples),
            contact_frames=sum(bodies[plate_index][8] for _, _, bodies in samples),
            plate_max_position_error_m=max(
                math.dist(bodies[plate_index][:3], (target(MOTION[0], step * world.dt), 4 * index, .3))
                for step, _, bodies in samples),
        ))
    return lanes


def record(out, *, configuration=None, trace=None):
    reference = json.loads((ROOT / "test/isaac_ref/B-220-push.json").read_text())
    isaac_displacement = reference["cube"]["displacement_x_m"]
    names = (configuration,) if configuration else CONFIGURATIONS
    trials = []
    versions = gazebo_version()
    del versions["physics_plugin"]
    for name in names:
        world = TeleportWorld(**CONFIGURATIONS[name])
        print(f"Running {name}", flush=True)
        rows = world.run()
        trials.append(dict(configuration=name, engine=world.engine, dt_s=world.dt,
                           steps=world.steps, collision_detector=world.detector, solver=world.solver,
                           contact_surface=dict(ode=ODE_SURFACE, bullet=SURFACE) if world.contact_tuning else None,
                           lanes=summarize(world, rows, isaac_displacement=isaac_displacement)))
        if trace:
            trace.write_text(json.dumps(rows, allow_nan=False))
    result = dict(engine_version=versions, run_env=run_env(versions),
                  isaac_displacement_m=isaac_displacement, trials=trials)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--configuration", choices=CONFIGURATIONS)
    parser.add_argument("--trace", type=Path, help="Write probe samples for one configuration")
    args = parser.parse_args()
    if args.trace and not args.configuration:
        parser.error("--trace requires --configuration")
    record(args.out, configuration=args.configuration, trace=args.trace)


if __name__ == "__main__":
    main()
