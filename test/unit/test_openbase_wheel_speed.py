import hashlib
import json
import math
from pathlib import Path
from statistics import mean

import pytest


def test_wheel_speed_verdicts():
    archive = Path("test/results/openbase-wheel-speed.json")
    assert archive.is_file()
    result = json.loads(archive.read_text())
    params = result["params"]
    assert params["dt_s"] == 1/600
    assert params["steps"] == 4000
    assert params["grounded_warmup_steps"] == 1200
    assert params["window_steps"] == 600
    assert params["settling_band_radps"] == .25
    assert params["twist_tolerance"] == [.006, .006, .12]
    assert params["gain_nm_s_per_rad"] == pytest.approx(1000*180/math.pi)
    assert params["drive_mode"] == "implicit_velocity"
    assert params["implicit_mass_kg_m2"] == 9.40333e-7
    worlds = result["run_env"]["worlds"].values()
    domains = {world["ros_domain_id"] for world in worlds}
    assert len(domains) == len({world["gz_partition"] for world in worlds}) == 10
    assert not domains.intersection({0, 73})
    assert result["run_env"]["ros_automatic_discovery_range"] == "LOCALHOST"
    targets = dict(left=[5, 0, 0], back=[0, 5, 0], right=[0, 0, 5],
                   combined=[5]*3, fixed_combined=[5]*3)
    assert set(result["engines"]) == {"dart", "bullet-featherstone"}
    for engine in result["engines"].values():
        assert set(engine["cases"]) == set(targets)
        for name, target in targets.items():
            case = engine["cases"][name]
            assert case["target_radps"] == target
            trace = case["trace"]
            assert len(trace) == 4000
            assert all(math.isfinite(value) for row in trace for value in row)
            fraction = mean(row[7] for row in trace)
            assert case["wheel_floor_contact_fraction"] == fraction
            assert case["contact_pass"] == (fraction == 0 if name == "fixed_combined" else fraction > .95)
            wheels = [mean(column) for column in list(zip(*trace[-600:]))[:3]]
            assert case["wheel_mean_radps"] == pytest.approx(wheels)
            settled = []
            for i, speed in enumerate(target):
                if speed:
                    last = max((j for j, row in enumerate(trace, 1)
                                if abs(row[i] - speed) > .25), default=0)
                    settled.append((last+1)/600 if last < 4000 else None)
            assert case["settling_s"] == settled
            assert settled == [1/600] * len(settled)
            assert case["attained"] == all(t and t <= 3401/600 for t in settled)
            if name == "fixed_combined":
                assert case["attained"]
                assert case["mean_body_twist"] == pytest.approx([0, 0, 0], abs=1e-6)
                assert not case["laws"]
                continue
            body = [mean(column) for column in list(zip(*trace[-600:]))[3:6]]
            assert case["mean_body_twist"] == pytest.approx(body)
            for label, speeds in (("nominal", target), ("readback", wheels)):
                law = case["laws"][label]
                x, y, yaw = law["prediction"]
                for angle, speed in zip((240, 0, 120), speeds):
                    a = math.radians(angle)
                    assert x*math.cos(a) + y*math.sin(a) + .04*yaw == pytest.approx(.01905*speed)
                error = [v-p for v, p in zip(body, law["prediction"])]
                assert law["error"] == pytest.approx(error)
                assert law["pass"] == all(abs(e) <= t for e, t in zip(error, (.006, .006, .12)))


@pytest.mark.parametrize("last_outside, attained", [(3400, True), (3401, False), (4000, False)])
def test_settling_requires_uninterrupted_final_window(last_outside, attained):
    from exp_openbase_wheel_speed import measure

    base = [0, 0, .01905, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    rows = [(step, [[0, 4.74 if step == last_outside else 4.75], [0, 0], [0, 0]], [base])
            for step in range(1, 4001)]
    case = measure("left", rows)
    assert case["attained"] is attained
    assert case["settling_s"] == [None if last_outside == 4000 else (last_outside+1)/600]


def test_body_frame_readback():
    from exp_openbase_wheel_speed import sample

    half = math.sqrt(.5)
    base = [0, 0, .021, half, 0, 0, half, 0, 0, 2, 0, 0, 3, 0, 0, .5]
    row = sample([[0, 1], [0, 2], [0, 3]], [base, [0]*8 + [1]])
    assert row == pytest.approx([1, 2, 3, 3, -2, .5, .021, 1])


def test_wheel_speed_video_cadence():
    proof = json.loads(Path("test/results/artifacts/openbase-wheel-speed-video.json").read_text())
    result = Path("test/results/openbase-wheel-speed.json")
    assert proof["result_sha256"] == hashlib.sha256(result.read_bytes()).hexdigest()
    assert proof["panel_order"] == [engine+"-"+name for name in ("fixed_combined", "combined")
                                    for engine in ("dart", "bullet-featherstone")]
    frames = proof["frames"]
    info = proof["ffprobe"]
    assert info["avg_frame_rate"] == info["r_frame_rate"] == "60/1"
    assert float(info["duration"]) == pytest.approx(len(frames)/60)
    assert len(frames) == int(info["nb_read_frames"]) == proof["retained"] == 399
    assert len({row["rgb_sha256"] for row in frames}) == len(frames)
    assert proof["mpdecimate_filter"] == "mpdecimate=hi=0:lo=0:frac=0"
    for i, panel in enumerate(proof["panel_order"]):
        warmup = 0 if "fixed" in panel else 1200
        hashes = {row["ppm_sha256"][i] for row in frames}
        assert len(hashes) == proof["unique_ppm"][i] == len(frames)
        for step, row in enumerate(frames, 1):
            assert row["command_step"] == 10*step+1
            assert row["stamp_ns"][i] == (warmup+row["command_step"])*1666666
