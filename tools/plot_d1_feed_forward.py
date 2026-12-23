import argparse
import json
import math
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def series(isaac, gazebo, mujoco):
    k = isaac["stiffness_sweep"]
    speed = isaac["plate_sweep_m"] / (isaac["physics_dt"] * isaac["sweep_steps"])
    prediction = [2000 * speed * math.sqrt(isaac["slider_mass_kg"] / stiffness)
                  for stiffness in k]
    maxima = {p["stiffness"]: p["control_following_lag_mm"] for p in isaac["points"]}

    def lane(result, name):
        points = {p["stiffness"]: p for p in result["measurements"]["points"]
                  if p["drive_lane"] == name}
        return [points[x]["control"]["max_lag_mm"] if points[x]["stable"] else None
                for x in k]

    return (k, prediction, [maxima[x] for x in k], lane(gazebo, "noFF"),
            lane(gazebo, "FF"), lane(mujoco, "noFF"))


def main():
    from matplotlib.figure import Figure
    from generate_sim_differences import raw

    parser = argparse.ArgumentParser()
    parser.add_argument("--isaac", required=True, type=Path)
    parser.add_argument("--mujoco", required=True, type=Path)
    parser.add_argument("--out", type=Path, default=ROOT / "doc/experiments/charts/d1-feed-forward.png")
    args = parser.parse_args()
    isaac = json.loads(raw(args.isaac, "isaac", "test/.reval-6.2.0/D1-l25-push.json"))
    mujoco = json.loads(raw(args.mujoco, "mujoco", "test/results/isaac-matched/D1.json"))
    gazebo = json.loads(subprocess.check_output([
        "git", "-C", ROOT, "show",
        "570c8ce4728b1b5961a5cc0c8102c3a64fbfa76a:test/results/isaac-matched/native-spring/D1.json"
    ]))
    k, law, observed, noff, ff, peer = series(isaac, gazebo, mujoco)
    fig = Figure(figsize=(10, 5.8), dpi=150)
    ax = fig.subplots()
    fig.subplots_adjust(left=.09, bottom=.2, top=.86, right=.96)
    ax.set_title("D1   /   Maximum control-following lag", loc="left", weight="bold", fontsize=16, pad=18)
    ax.set(xscale="log", xlabel="Stiffness k (N/m)", ylabel="Lag (mm)", ylim=(-.2, 8.7))
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0")
    ax.plot(k, noff, "s-", color="#80bcca", ms=12, lw=4, label="Gazebo native spring · no FF")
    ax.plot(k, law, "--", color="#18344d", lw=2, label="No FF prediction   2v√(m/k)")
    ax.plot(k, ff, "^-", color="#007561", ms=7, label="Gazebo native spring · FF")
    ax.plot(k, observed, "o-", color="#bc4114", lw=2, label="Isaac 6.2.0 · FF")
    ax.plot(k, peer, "D", color="#7243a1", label="MuJoCo · no FF (stable only)")
    for x, y in zip(k, observed):
        ax.annotate(f"{y:.3f}", (x, y), xytext=(0, 15), textcoords="offset points",
                    ha="center", color="#a43711", weight="bold")
    ax.legend(frameon=False, loc="upper right", labelspacing=.8)
    fig.text(.09, .045, "FF = velocity feed-forward. MuJoCo was unstable above 10 kN/m. "
             "Gazebo no FF overlaps the prediction.", color="#384d62")
    fig.savefig(args.out)


if __name__ == "__main__":
    main()
