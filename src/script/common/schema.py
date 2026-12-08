"""Write and validate portable round-one simulation results."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

from .engine_version import gazebo_version
from .probe import ROOT

SCHEMA = "physics_test.result.v1"
FIELDS = {"schema", "item", "engine", "engine_version", "driver", "git_sha", "image",
          "timestamp_utc", "params", "measurements", "laws", "checks", "pass",
          "expected_engine_differences", "artifacts", "error"}


def passes(result):
    if result["params"].get("isaac_matched") or result["params"].get("lane") == "isaac-matched":
        return False
    verdicts = result["laws"] + result["checks"]
    return result["error"] is None and all(
        check["pass"] is True for check in verdicts if check.get("status") != "N/A"
    )


def validate(result):
    if not isinstance(result, dict) or FIELDS - result.keys() or result["schema"] != SCHEMA:
        raise ValueError("incomplete physics_test.result.v1 result")
    if result["engine"] not in {"gazebo", "mujoco", "isaac"}:
        raise ValueError("unknown engine")
    for verdict in result["laws"] + result["checks"]:
        if verdict.get("status") == "N/A" and verdict.get("pass") is None:
            continue
        if not isinstance(verdict.get("pass"), bool):
            raise ValueError("verdict requires a boolean pass or explicit N/A")
    if result["pass"] is not passes(result):
        raise ValueError("result pass disagrees with verdicts")
    json.dumps(result, allow_nan=False)


def _format_traces(value, depth=0):
    indent = "  " * depth
    separator = ",\n" + indent + "  "
    if isinstance(value, dict) and value:
        fields = (
            json.dumps(key) + ": " + (
                json.dumps(item, allow_nan=False, separators=(",", ":"))
                if key == "trace" and isinstance(item, list)
                else _format_traces(item, depth + 1)
            )
            for key, item in value.items()
        )
        return "{\n" + indent + "  " + separator.join(fields) + "\n" + indent + "}"
    if isinstance(value, list) and value:
        items = (_format_traces(item, depth + 1) for item in value)
        return "[\n" + indent + "  " + separator.join(items) + "\n" + indent + "]"
    return json.dumps(value, allow_nan=False)


def write(path, result):
    validate(result)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            encoded = (_format_traces(result) if result["item"] == "A-212"
                       else json.dumps(result, allow_nan=False, indent=2))
            stream.write(encoded + "\n")
            stream.close()
            temporary.chmod(0o644)
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def gazebo_result(item, driver, params, measurements, laws, *, checks=(), differences=()):
    env = dict(os.environ, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="safe.directory",
               GIT_CONFIG_VALUE_0=str(ROOT))
    sha = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"],
                                  text=True, env=env).strip()
    result = dict(schema=SCHEMA, item=item, engine="gazebo", engine_version=gazebo_version(),
                  driver=f"src/script/{driver}.py", git_sha=sha,
                  image=os.environ.get("PHYSICS_IMAGE", "unspecified"),
                  timestamp_utc=datetime.now(timezone.utc).isoformat(), params={"gravity": 9.81, **params},
                  measurements=measurements, laws=list(laws), checks=list(checks),
                  expected_engine_differences=list(differences),
                  artifacts={"png": [], "mp4": None, "trace": None}, error=None)
    result["pass"] = passes(result)
    return result
