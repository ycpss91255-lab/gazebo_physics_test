import importlib.util
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "script/ci/check_local_identifiers.py"
SPEC = importlib.util.spec_from_file_location("check_local_identifiers", SCRIPT)
guard = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guard)


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("path: " + "/tmp/" + "claude-example/output.log", ["temporary path"]),
        ("asset: /home/{account}/work/model.usd", ["home path"]),
        (r'{"path":"\/home\/{account}\/work"}', ["home path"]),
        ("image: {account}/simulator:v1", ["image namespace"]),
        ("docker pull docker.io/{account}/simulator", ["image namespace"]),
        ("docker run --rm {account}/simulator", ["image namespace"]),
        ("docker tag simulator {account}/simulator", ["image namespace"]),
        ("FROM {account}/simulator", ["image namespace"]),
        ("PHYSICS_IMAGE={account}/simulator", ["image namespace"]),
        ("image: registry.example:5000/{account}/simulator:edge", ["image namespace"]),
        ("image: {account}/simulator@sha256:" + "a" * 64, ["image namespace"]),
        ("image: {account}/simulator:edge, {other}/viewer:v2", ["image namespace"] * 2),
        ("/home/user/test /home/alice/test /home/bob/test", []),
        ("<workspace>/work/model.usd core.cyc-nuc-001", []),
        ("docker pull ghcr.io/example-org/simulator:v1", []),
        ("docker pull docker.io/osrf/ros:jazzy-desktop-full", []),
        ("docker pull ros:jazzy", []),
        ("docker pull library/ubuntu:24.04", []),
        ("image: local/team/simulator:edge", []),
        ("image: {account}/simulator:edge@sha256:" + "a" * 64, ["image namespace"]),
        ("docker pull https://example.org/docs/file:123", []),
        ("docker run -v source/data:/work:ro ubuntu", []),
    ],
)
def test_patterns(line, expected):
    assert guard.findings(line.replace("{account}", "operator").replace("{other}", "publisher")) == expected


def test_cli_checks_tracked_text_outside_vendored_tree(tmp_path, monkeypatch):
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        monkeypatch.delenv(name, raising=False)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    (tmp_path / ".base").mkdir()
    for name in [".base/vendor.txt", "untracked.txt", "result with spaces.txt"]:
        (tmp_path / name).write_text("safe\n/home/{account}/private\n".format(account="operator"))
    subprocess.run(
        ["git", "add", ".base/vendor.txt", "result with spaces.txt"],
        cwd=tmp_path,
        check=True,
    )
    result = subprocess.run(
        [sys.executable, SCRIPT], cwd=tmp_path, capture_output=True, text=True
    )
    assert result.returncode == 1
    assert result.stdout.splitlines() == ["result with spaces.txt:2: home path"]
    (tmp_path / "result with spaces.txt").write_text("safe\n")
    subprocess.run([sys.executable, SCRIPT], cwd=tmp_path, check=True)
