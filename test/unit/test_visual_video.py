import json
import shutil
import subprocess
from fractions import Fraction

import pytest

from common import visual


@pytest.mark.parametrize("override", [False, True])
def test_video_requires_encoder(tmp_path, monkeypatch, override):
    monkeypatch.setenv("PATH", "")
    monkeypatch.delenv("PHYSICS_FFMPEG", raising=False)
    if override:
        monkeypatch.setenv("PHYSICS_FFMPEG", str(tmp_path / "missing-ffmpeg"))

    with pytest.raises(RuntimeError, match="FFmpeg is required.*PHYSICS_FFMPEG.*--no-video"):
        visual.encode_video([], tmp_path / "video.mp4")


def test_encode_video_h264(tmp_path, monkeypatch):
    monkeypatch.delenv("PHYSICS_FFMPEG", raising=False)
    if not shutil.which("ffmpeg"):
        pytest.skip("needs ffmpeg on PATH")
    from PIL import Image

    images = [Image.new("RGB", (32, 24), (i * 40, 120, 200)) for i in range(5)]
    output = tmp_path / "video.mp4"
    assert visual.encode_video(images, output) == output
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=codec_name,nb_read_frames,avg_frame_rate", "-of", "json", str(output),
    ], text=True))
    stream, = probe["streams"]
    assert stream["codec_name"] == "h264"
    assert int(stream["nb_read_frames"]) == len(images)
    assert Fraction(stream["avg_frame_rate"]) == 8


def test_visual_acceptance_grades_without_explicitly_disabled_video():
    from common import laws

    result = json.loads((visual.ROOT / "test/results/D1-viz.json").read_text())
    measurements = dict(result["measurements"], mp4=None)
    required = laws.grade("D1-viz", result["params"], measurements, "gazebo")
    assert required[0]["observed"] == "video required"

    measurements["video_requested"] = False
    opted_out = laws.grade("D1-viz", result["params"], measurements, "gazebo")
    assert opted_out == result["laws"]
