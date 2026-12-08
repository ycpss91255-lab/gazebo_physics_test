"""Run after building the probe inside the Gazebo test image."""

from common.kinematic import b215
from common.laws import grade


def test_rotating_carrier_tracks_world_translation_under_contact():
    params, measurements, _, _ = b215()
    failures = [check for check in grade("B-215", params, measurements, "gazebo")
                if check["pass"] is False]
    assert not failures, failures
