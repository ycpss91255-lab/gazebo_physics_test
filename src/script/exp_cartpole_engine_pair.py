import argparse
import hashlib
import json
import math
import os
from pathlib import Path
from random import SystemRandom
import xml.etree.ElementTree as ET
from uuid import uuid4

from common.engine_version import gazebo_version
from common.probe import World, profile
from common.schema import run_env

ASSET_SHA256 = "74036911680682c6d698cc0a46f8913403ee9a0cd2071f1379b9b50a0c980110"
INITIAL_RAD = 0.2
DURATION_S = 10
GRAVITY = 9.81
SLIDER_DAMPING = 0.05
LANES = (("dartsim", 600), ("bullet-featherstone", 1000))
ISAAC = [
    dict(engine="physx", physics_steps=600, samples=900, nonfinite_samples=0,
         max_hinge_travel_rad=1.7744371443986893),
    dict(engine="newton", physics_steps=1000, samples=750, nonfinite_samples=0,
         max_hinge_travel_rad=5.521516129374504),
]


def load_model():
    root = Path(os.environ.get("ISAAC_TEST_MODELS", "~/isaac_test_models")).expanduser()
    source = root / "upstream/newton/cartpole_mjc.usda"
    converted = root / "tmp/gazebo_physics_test-127/world.sdf"
    if not source.is_file() or not converted.is_file():
        raise FileNotFoundError("needs local models (pinned cartpole USD and converted SDF)")
    if hashlib.sha256(source.read_bytes()).hexdigest() != ASSET_SHA256:
        raise ValueError("cartpole USD SHA-256 mismatch")
    scene = ET.parse(converted).getroot()
    pose = scene.findtext(".//model[@name='cartpole']/link[@name='pole']/pose")
    if pose is None or tuple(map(float, pose.split())) != (0, 0, 0, 0, INITIAL_RAD, 0):
        raise ValueError("cartpole SDF must start with the pole pitched 0.2 rad about its hinge")
    if float(scene.findtext(".//joint[@name='slider']/axis/dynamics/damping", "nan")) != SLIDER_DAMPING:
        raise ValueError("cartpole slider damping must match the momentum prediction")
    return scene


def mass_properties(scene):
    cart = scene.find(".//model[@name='cartpole']/link[@name='cart']/inertial")
    pole = scene.find(".//model[@name='cartpole']/link[@name='pole']/inertial")
    return (float(cart.findtext("mass")), float(pole.findtext("mass")),
            float(pole.findtext("pose").split()[2]), float(pole.findtext("inertia/iyy")))


def energy(properties, angle, cart_speed, hinge_speed):
    cart_mass, pole_mass, length, inertia = properties
    return (0.5 * (cart_mass + pole_mass) * cart_speed**2
            + pole_mass * length * math.cos(angle) * cart_speed * hinge_speed
            + 0.5 * (inertia + pole_mass * length**2) * hinge_speed**2
            + pole_mass * GRAVITY * length * (1 + math.cos(angle)))


def summarize(rows, dt, properties):
    initial_energy = energy(properties, INITIAL_RAD, 0, 0)
    trace = [[0.0, INITIAL_RAD, 0.0, initial_energy]]
    nonfinite = 0
    for step, (slider, hinge), _ in rows:
        state = (*slider[:2], *hinge[:2])
        if any(value is None or not math.isfinite(value) for value in state):
            nonfinite += 1
            trace.append([step * dt, None, None, None])
            continue
        cart, cart_speed, angle, hinge_speed = state
        angle += INITIAL_RAD
        trace.append([step * dt, angle, cart, energy(properties, angle, cart_speed, hinge_speed)])
    finite = [row for row in trace if row[1] is not None]
    cart_mass, pole_mass, length, _ = properties
    mass = cart_mass + pole_mass
    offset = pole_mass * length / mass
    cm = [cart + offset * math.sin(angle) for _, angle, cart, _ in finite]
    drift = max(abs(x - cm[0]) for x in cm)
    travel = max(abs(cart) for _, _, cart, _ in finite)
    bound = SLIDER_DAMPING * len(rows) * dt * travel / mass
    excess = max(value - initial_energy for _, _, _, value in finite)
    return dict(physics_steps=len(rows), simulation_seconds=len(rows) * dt, dt_s=dt,
                nonfinite_samples=nonfinite,
                max_hinge_travel_rad=max(abs(angle - INITIAL_RAD) for _, angle, _, _ in finite),
                max_cart_travel_m=travel, total_mass_kg=mass, cm_offset_m=offset,
                initial_cm_m=cm[0], final_cm_m=cm[-1] if trace[-1][1] is not None else None,
                max_cm_drift_m=drift, cm_drift_bound_m=bound,
                cm_pass=not nonfinite and drift <= bound + 1e-12,
                energy_pass=not nonfinite and excess <= 1e-12,
                initial_energy_j=initial_energy,
                max_energy_above_initial_j=excess,
                final_energy_j=trace[-1][3], trace=trace)


def run(scene, engine, steps, domain):
    world = World(DURATION_S / steps, DURATION_S)
    world.models.extend(ET.tostring(model, encoding="unicode") for model in scene.findall("./world/model"))
    world.sim_options = ("--physics-engine", f"gz-physics-{engine}-plugin")
    world.partition = f"cartpole-{uuid4().hex}"
    world.joints.extend(dict(model="cartpole", joint=name, mode="observe", target=profile(0))
                        for name in ("slider", "hinge"))
    os.environ.update(ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST",
                      GZ_PARTITION=world.partition)
    trial = summarize(world.run(), world.dt, mass_properties(scene))
    return dict(engine=engine, **trial), dict(ros_domain_id=domain, gz_partition=world.partition)


def main():
    parser = argparse.ArgumentParser(description="Measure the pinned cartpole in two Gazebo engines.")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        scene = load_model()
    except FileNotFoundError as error:
        print(f"cartpole-engine-pair: {error}")
        return 0
    versions = gazebo_version()
    del versions["physics_plugin"]
    domains = SystemRandom().sample([n for n in range(1, 102) if n != 73], len(LANES))
    trials = []
    lanes = {}
    for (engine, steps), domain in zip(LANES, domains):
        trial, lanes[engine] = run(scene, engine, steps, domain)
        trials.append(trial)
    environment = run_env(versions)
    del environment["ros_domain_id"], environment["gz_partition"]
    environment["lanes"] = lanes
    result = dict(asset_sha256=ASSET_SHA256, conversion_sha256=hashlib.sha256(ET.tostring(scene)).hexdigest(),
                  engine_version=versions, run_env=environment, initial_hinge_rad=INITIAL_RAD, isaac=ISAAC,
                  isaac_trace_cart_and_energy="Isaac data pending (paused)",
                  momentum_law=dict(slider_damping_ns_per_m=SLIDER_DAMPING,
                                    prediction="From rest before slider stops, M_total * v_cm = -b * x_cart. "
                                               "Peak CM drift <= b * duration * peak cart travel / M_total."),
                  energy_law="Passive motion has E(t) <= E(0) in the continuous model, with gravity "
                             "potential referenced to the downward equilibrium. Damping and impacts dissipate energy.",
                  trace_columns=["time_s", "hinge_rad", "cart_m", "mechanical_energy_j"],
                  gazebo=trials)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    return int(any(not trial["cm_pass"] or not trial["energy_pass"]
                   or trial["max_hinge_travel_rad"] <= INITIAL_RAD for trial in trials))


if __name__ == "__main__":
    raise SystemExit(main())
