import importlib.util
from pathlib import Path
import subprocess

import pytest

from common.engine_version import vendor_version

ROOT = Path(__file__).resolve().parents[2]


def test_vendor_metadata_reports_upstream_version():
    assert vendor_version("Description: Vendor package for: gz-sim8 8.11.0 Gazebo Sim") == "8.11.0"
    with pytest.raises(ValueError):
        vendor_version("Description: Gazebo Sim")


@pytest.mark.parametrize(("item", "expected"), [
    ("A-212", False), ("A-227", True), ("A-189", True), ("A-216", True),
    ("A-219", False), ("B-215", True), ("B-220", True), ("B-218", False),
])
def test_isaac_adapter_grades_pinned_measurements(item, expected):
    spec = importlib.util.spec_from_file_location("isaac_adapter", ROOT / "tools/isaac_adapter.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.adapt(item)
    assert result["pass"] is expected
    assert len(result["git_sha"]) == 40


@pytest.mark.parametrize(("outcomes", "expected"), [
    (["success", "success"], 0), (["success", "failure"], 1),
    (["cancelled"], 1), (["skipped"], 1), ([], 1),
])
def test_ci_rollup_requires_success(outcomes, expected):
    process = subprocess.run(["bash", ROOT / "script/ci/rollup.sh", *outcomes], check=False)
    assert process.returncode == expected


def test_camera_frames_are_ordered_numerically(tmp_path):
    spec = importlib.util.spec_from_file_location("render_carry", ROOT / "tools/render_carry.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for number in (1, 10, 2):
        (tmp_path / f"evidence_{number}.png").write_text(str(number))
    module.order_frames(tmp_path)
    assert [p.read_text() for p in sorted(tmp_path.glob("*.png"))] == ["1", "2", "10"]
