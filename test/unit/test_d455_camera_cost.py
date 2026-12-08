import xml.etree.ElementTree as ET

from exp_d455_camera_cost import camera_rig, summarize_stream


def test_rig_sweep_uses_native_sensor_types_and_resolution():
    rig = ET.fromstring(camera_rig("depth-rgb", 4))
    sensors = rig.findall("link/sensor")
    assert len(sensors) == 8
    assert {sensor.attrib["type"] for sensor in sensors} == {"depth_camera", "camera"}
    assert {sensor.findtext("update_rate") for sensor in sensors} == {"30"}
    assert {sensor.findtext("camera/image/height") for sensor in sensors} == {"720", "800"}
    assert len({sensor.findtext("topic") for sensor in sensors}) == 8
    assert not ET.fromstring(camera_rig("depth", 0)).findall(".//sensor")
    assert len(ET.fromstring(camera_rig("depth", 2)).findall(".//sensor")) == 2


def test_static_pixels_can_have_distinct_capture_stamps():
    frames = [(0, "before"), (1, "same"), (1, "same"), (2, "same"), (3, "after")]
    result = summarize_stream(frames, 1, 3, 0.1)
    assert result["distinct_captures"] == 2
    assert result["distinct_payloads"] == 1
    assert result["wall_capture_hz"] == 20
