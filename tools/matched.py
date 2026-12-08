"""Align comparable observations by their scene inputs."""
from copy import deepcopy
import math

from common import laws


def case_label(point, index):
    if not isinstance(point, dict):
        return str(index)
    if "commanded_velocity_mps" in point:
        recipe = point.get("recipe", "velocity")
        return f"μ={point['mu']:g}, v={point['commanded_velocity_mps']:.9g}, {recipe}"
    if "damping_factor" in point:
        damping = f"damping={point['damping_factor']:g}×"
        stiffness = point.get("stiffness_N_per_m", point.get("stiffness"))
        return f"{damping}, k={stiffness:g}" if stiffness is not None else damping
    if "drive_lane" in point:
        lane = point.get("reference_drive_lane", point["drive_lane"])
        return f"k={point['stiffness']:g}, {lane}"
    if "mechanism" in point:
        profile = point.get("profile", point.get("lane", "default"))
        profile = "impulse" if profile == "default" else profile
        return f"{point['mechanism']}, {profile}, {point['mass_kg']:g} kg"
    if "iterations" in point:
        return f"iterations={point['iterations']:g}"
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


def quantities(data, prefix="", diagnostics=None, *, include_unstable=False):
    if isinstance(data, dict):
        unstable = not include_unstable and laws.solver_health(data) == "unstable"
        if unstable:
            if diagnostics is not None:
                diagnostics[prefix or "whole run"] = data
            return
        incomplete = not include_unstable and any(laws.solver_health(row) == "unstable"
                         for key in ("points", "stiffness_sweep", "revolute", "per_joint")
                         for row in data.get(key, ()))
        for key, value in data.items():
            if key.startswith(("predicted", "err_ref")) or key in {
                    "dt_s", "steps", "solver_params", "ref", "artifacts", "solver_failures"}:
                continue
            path = f"{prefix}.{key}" if prefix else key
            if incomplete and type(value) in (int, float):
                if diagnostics is not None:
                    diagnostics[path] = value
                continue
            yield from quantities(value, path, diagnostics, include_unstable=include_unstable)
    elif isinstance(data, list):
        seen = set()
        for i, value in enumerate(data):
            label = case_label(value, i)
            if label in seen:
                raise ValueError(f"Duplicate case {prefix}[{label}]")
            seen.add(label)
            yield from quantities(value, f"{prefix}[{label}]", diagnostics, include_unstable=include_unstable)
    elif type(data) in (int, float) and math.isfinite(data):
        yield prefix, data


def normalize(result, diagnostics=None):
    if result is None:
        return {}
    data = deepcopy(result["measurements"])
    engine, item = result["engine"], result["item"]
    if item == "A-212" and "damping_control" in data:
        control = data["damping_control"]
        for case in control.get("points", ()):
            case.setdefault("stiffness_N_per_m", control["fixed_stiffness"])
    if item == "A-189" and engine == "isaac":
        for point in data["cases"]:
            for key in ("stored_K", "stored_D"):
                if key in point:
                    point[key] = laws.engine_gain(point[key], point["joint_kind"])
    if item == "D1-viz":
        for i, frame in enumerate(data.get("frames", [])):
            if engine == "gazebo":
                frame["mean_lum"] = data["frame_checks"][i]["mean_lum"]
            elif "frame_mean_luminance" in frame:
                frame["mean_lum"] = frame["frame_mean_luminance"]
    return dict(quantities(data, diagnostics=diagnostics))
