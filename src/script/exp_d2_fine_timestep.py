import argparse
import json
from pathlib import Path

from common import interaction, laws
from common.l2 import target
from common.probe import ROOT
from common.schema import gazebo_result, write

ITEM = "D2-fine-dt"
REFERENCE = json.loads((ROOT / "test/isaac_ref/D2-fine-dt-6.0.1.json").read_text())


def build_case(stiffness):
    return interaction.setup(stiffness, "carry", isaac_matched=True, lanes=("FF",),
                             matched_drive="native-spring", dt=REFERENCE["physics_dt"])


def run_case(stiffness):
    world, command, lanes = build_case(stiffness)
    samples = world.run()
    commands = [target(command, interaction.command_time(step, world.dt, True))
                for step, _, _ in samples]
    return interaction.carry_points(samples, commands, lanes, stiffness, world.dt, True,
                                    subdivide_reference=True)[0]


def measure():
    points = []
    for baseline in REFERENCE["points"]:
        point = run_case(baseline["stiffness"])
        payload = point["payload"]
        payload["within_isaac_delivery_tolerance"] = payload["riding"] and abs(payload["lag_mm"]) < 10
        point["isaac"] = baseline
        points.append(point)
    return {
        "points": points,
        "prediction": {"traction_required_N": REFERENCE["payload_mass_kg"] * REFERENCE["accel_mps2"],
                       "traction_available_N": REFERENCE["friction_mu"] * REFERENCE["payload_mass_kg"] * laws.G,
                       "payload_lag_mm": 0.0},
    }


def main():
    parser = argparse.ArgumentParser(description="Run the archived D2 fine timestep protocol in Gazebo")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    params = {key: REFERENCE[key] for key in (
        "physics_dt", "warmup_steps", "move_steps", "settle_steps", "carrier_mass_kg",
        "payload_mass_kg", "friction_mu", "plate_dims_m", "payload_size_m", "accel_mps2",
        "peak_velocity_mps", "total_travel_m", "stiffness_sweep", "feedforward")}
    params.update(lane="isaac-matched", matched_drive="native-spring")
    result = gazebo_result(ITEM, Path(__file__).stem, params, measure(),
                           [laws.unavailable("acceptance", "Informational fine timestep lane")])
    write(args.out, result)


if __name__ == "__main__":
    main()
