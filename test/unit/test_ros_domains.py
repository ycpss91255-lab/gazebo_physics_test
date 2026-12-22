from pathlib import Path
import subprocess
from unittest.mock import patch

import pytest

import exp_planar_cmd_vel as planar


def run_ci(tmp_path, domain=""):
    script = Path("script/ci/experiments.sh").resolve()
    return subprocess.run(["bash", "-c", r"""
        docker() { printf '%s\n' "$@"; }
        export ROS_DOMAIN_ID="$2"
        for ((seed=1; seed<=4096; seed++)); do
            RANDOM=$seed
            first=$((1 + RANDOM % 101))
            second=$((1 + RANDOM % 101))
            if ((first == 73 && second != 73)); then
                RANDOM=$seed
                source "$1"
                echo "expected=$second"
                printf 'excluded=%s\n' "${GZ_EXCLUDED_ROS_DOMAINS[@]}"
                exit
            fi
        done
        exit 1
    """, "bash", str(script), domain], cwd=tmp_path, capture_output=True, text=True, timeout=5)


def test_ci_redraws_73(tmp_path):
    result = run_ci(tmp_path)
    assert result.returncode == 0, result.stderr
    domain, = [int(line.split("=")[1]) for line in result.stdout.splitlines() if line.startswith("ROS_DOMAIN_ID=")]
    assert 1 <= domain <= 101 and domain != 73
    assert f"expected={domain}" in result.stdout.splitlines()


def test_exclusions_agree(tmp_path):
    result = run_ci(tmp_path)
    excluded = {int(line.split("=")[1]) for line in result.stdout.splitlines() if line.startswith("excluded=")}
    assert 73 in excluded
    assert excluded == planar.GZ_EXCLUDED_ROS_DOMAINS


def test_ci_rejects_73(tmp_path):
    result = run_ci(tmp_path, "73")
    assert result.returncode != 0
    assert "73" in result.stderr and "excluded" in result.stderr
    assert not result.stdout


def test_planar_redraws_73():
    with patch.object(planar, "SystemRandom") as rng, patch.object(planar.subprocess, "Popen", side_effect=OSError) as launch:
        rng.return_value.randint.side_effect = [73, 101]
        with pytest.raises(OSError):
            planar.run_case((0, 0, 0))
        assert launch.call_args.kwargs["env"]["ROS_DOMAIN_ID"] == "101"


def test_planar_rejects_73():
    with patch.object(planar, "build_world", side_effect=AssertionError("started excluded case")):
        with pytest.raises(ValueError, match="73.*excluded"):
            planar.run_case((0, 0, 0), domain=73)


def test_planar_batch_pool():
    with patch("sys.argv", ["planar", "--out", "unused"]), patch.object(planar, "SystemRandom") as rng:
        rng.return_value.sample.side_effect = StopIteration
        with pytest.raises(StopIteration):
            planar.main()
        pool, count = rng.return_value.sample.call_args.args
        assert set(pool) == set(range(1, 102)) - {73}
        assert count == len(planar.CASES)
