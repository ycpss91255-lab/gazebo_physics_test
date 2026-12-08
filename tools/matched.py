"""Align comparable observations by their scene inputs."""
from copy import deepcopy
import math

from common import laws


def case_label(point, index):
    if not isinstance(point, dict):
        return str(index)
    if "commanded_velocity_mps" in point:
        return f"μ={point['mu']:g}, v={point['commanded_velocity_mps']:.6g}"
    if "k" in point and "i" in point:
        return f"k={point['k']:g}, frame {point['i']}"
    if "joint_kind" in point:
        kind = {"revolute": "hinge", "slide": "prismatic"}.get(point["joint_kind"], point["joint_kind"])
        path = point.get("path", "runtime_apply_path").replace("drive_limits", "runtime_apply_path")
        return f"{path}, {kind}, {point['config_K']:g}"
    if "accel" in point and "K" in point:
        return f"K={point['K']:.7g}, a={point['accel']:g}"
    if "stiffness_N_per_m" in point:
        return f"{point['stiffness_N_per_m']:.7g}"
    if "stiffness" in point:
        return f"k={point['stiffness']:g}"
    for key in ("K_Nm_per_rad", "mu", "mass_kg", "max_force_N", "damping_factor",
                "base_driver", "joint", "recipe", "name"):
        if key in point:
            value = point[key]
            if isinstance(value, str):
                return value.removesuffix("_link").removesuffix("_shape")
            return f"{value:.7g}"
    return str(index)


def quantities(data, prefix=""):
    if isinstance(data, dict):
        for key, value in data.items():
            if key.startswith(("predicted", "err_ref")) or key in {"dt_s", "steps", "solver_params", "ref", "artifacts"}:
                continue
            yield from quantities(value, f"{prefix}.{key}" if prefix else key)
    elif isinstance(data, list):
        for i, value in enumerate(data):
            yield from quantities(value, f"{prefix}[{case_label(value, i)}]")
    elif type(data) in (int, float) and math.isfinite(data):
        yield prefix, data


def normalize(result):
    if result is None:
        return {}
    data = deepcopy(result["measurements"])
    engine, item = result["engine"], result["item"]
    if item == "A-189" and engine == "isaac":
        for point in data["cases"]:
            for key in ("stored_K", "stored_D"):
                if key in point:
                    point[key] = laws.engine_gain(point[key], point["joint_kind"])
    if item == "C-229" and engine == "isaac":
        for point in data["revolute"]:
            for key in ("K", "D"):
                point[key] = laws.engine_gain(point[key], "hinge")
    if item == "D1-viz":
        for i, frame in enumerate(data.get("frames", [])):
            if engine == "gazebo":
                frame["mean_lum"] = data["frame_checks"][i]["mean_lum"]
            elif "frame_mean_luminance" in frame:
                frame["mean_lum"] = frame["frame_mean_luminance"]
    return dict(quantities(data))
