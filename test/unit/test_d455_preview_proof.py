import json

import pytest

from d455_preview_proof import preview_proof


def test_preview_proof_checks_cadence_and_counts_desktop_hashes(tmp_path):
    recording, run, probe, decimate, hashes, trace = (
        tmp_path / name for name in ("clip.mp4", "run.json", "probe.json", "decimate.log", "frames.txt", "trace.jsonl")
    )
    recording.write_bytes(b"a recording")
    run.write_text(json.dumps({"runs": [{"ros_domain_id": 190, "gz_partition": "d455-preview"}]}))
    probe.write_text(json.dumps({
        "streams": [{"avg_frame_rate": "60/1", "r_frame_rate": "60/1", "nb_read_frames": "2"}],
    }))
    decimate.write_text("frame= 1\nframe= 2\n")
    hashes.write_text(f"#hash: SHA256\n0, {'a' * 64}\n1, {'b' * 64}\n")
    trace.write_text("".join(
        json.dumps({"topic": topic, "sim_ns": 1, "sha256": "c" * 64}) + "\n"
        for topic in ("/d455/depth_0", "/d455/rgb_0")
    ))
    args = (recording, run, probe, decimate, hashes, trace, tmp_path)
    proof = preview_proof(*args)
    assert proof["mpdecimate_retained_frames"] == proof["unique_desktop_source_sha256"] == 2
    assert proof["desktop_source_hashes"] == "frames.txt"
    assert proof["displayed_sensor_captures"] == {"/d455/depth_0": 1, "/d455/rgb_0": 1}
    hashes.write_text(f"0, {'a' * 64}\n1, {'a' * 64}\n")
    with pytest.raises(ValueError, match="unique desktop hashes"):
        preview_proof(*args)
