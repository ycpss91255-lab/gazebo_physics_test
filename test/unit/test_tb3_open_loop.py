import math
import subprocess
import sys

import pytest


def test_tb3_route_law():
    import exp_tb3_open_loop as sweep

    straight = sweep.ideal_trace("straight", 0.288)
    square = sweep.ideal_trace("square", 0.288)
    assert len(straight) == 365
    assert len(square) == 5497
    assert straight[-1] == pytest.approx((1, 0, 0))
    assert square[458] == pytest.approx((1, 0, math.pi / 2))
    assert square[-1] == pytest.approx((0, 0, 6 * math.pi))


def test_tb3_missing_model(monkeypatch, tmp_path):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    output = tmp_path / "result.json"
    completed = subprocess.run([sys.executable, "-m", "exp_tb3_open_loop", "--out", str(output)],
                               capture_output=True, text=True, check=False)
    assert completed.returncode == 0
    assert completed.stdout.startswith("132: needs local models")
    assert not output.exists()


@pytest.mark.parametrize("link", ["wheel_left", "wheel_right", "caster_back_left", "caster_back_right"])
@pytest.mark.parametrize("field", ["ode/mu", "ode/mu2", "bullet/friction", "bullet/friction2",
                                   "torsional/coefficient"])
def test_tb3_surface_recipe(tmp_path, link, field):
    import xml.etree.ElementTree as ET
    import exp_tb3_open_loop as sweep

    model = ET.Element("model", name="waffle_pi")
    ET.SubElement(model, "pose").text = "0 0 0.03 0 0 0"
    for side, y in (("left", 0.144), ("right", -0.144)):
        joint = ET.SubElement(model, "joint", name=f"wheel_{side}_joint")
        ET.SubElement(joint, "pose").text = f"0 {y} 0 0 0 0"
        ET.SubElement(model, "joint", name=f"caster_back_{side}_joint", type="fixed")
        for kind, mu in (("wheel", 1), ("caster_back", 0.01)):
            body = ET.SubElement(model, "link", name=f"{kind}_{side}_link")
            body.append(ET.fromstring(f"""
                <collision><geometry><sphere><radius>0.033</radius></sphere></geometry>
                <surface><friction>
                    <ode><mu>{mu}</mu><mu2>{mu}</mu2></ode>
                    <bullet><friction>{mu}</friction><friction2>{mu}</friction2></bullet>
                    <torsional><coefficient>0</coefficient></torsional>
                </friction></surface></collision>"""))
    path = tmp_path / "fixture.xml"
    ET.ElementTree(model).write(path)
    assert sweep.load_model(path)[1] == pytest.approx(0.288)
    friction = model.find(f"link[@name='{link}_link']/collision/surface/friction")
    friction.find(field).text = "0.5"
    ET.ElementTree(model).write(path)
    with pytest.raises(ValueError, match=field):
        sweep.load_model(path)
    friction.remove(friction.find(field.split("/")[0]))
    ET.ElementTree(model).write(path)
    with pytest.raises(ValueError, match=field.split("/")[0]):
        sweep.load_model(path)


def test_tb3_effective_gain():
    import exp_tb3_open_loop as sweep

    model = "<model><link><inertial><mass>1.6</mass></inertial></link></model>"
    for substeps in sweep.SUBSTEPS:
        for damping in sweep.DAMPINGS:
            group = sweep.run_group(model, 0.288, "dart", "straight", damping, substeps, iter(()), 0)
            expected = 1 / (math.radians(1) / damping + group["step_s"] / (2.0712558e-5 + 0.8 * sweep.RADIUS ** 2))
            assert group["effective_gain_nm_s_per_rad"] == pytest.approx(expected, rel=1e-12)
            fraction = 1 - expected / math.degrees(damping)
            assert group["velocity_error_fraction_corrected"] == pytest.approx(fraction)
            world = sweep.make_world(model, 0.288, "dart", "straight", damping, substeps)
            assert all(j["mode"] == "implicit_velocity" for j in world.joints)


def test_tb3_result_provenance(monkeypatch, tmp_path):
    import hashlib
    import json
    import exp_tb3_open_loop as sweep

    path = tmp_path / "fixture"
    path.write_text("<model><link><inertial><mass>1.6</mass></inertial></link></model>")
    monkeypatch.setattr(sweep, "model_path", lambda: path)
    monkeypatch.setattr(sweep, "load_model", lambda p: (p.read_text(), 0.288))
    monkeypatch.setattr(sweep, "gazebo_version", lambda: {"gz_sim": "8.11.0", "gz_physics": "7.6.0", "physics_plugin": "test"})
    monkeypatch.setenv("ROS_DOMAIN_ID", "101")
    monkeypatch.setattr(sweep.World, "run", lambda *args, **kwargs: [])
    monkeypatch.setattr(sweep, "measure", lambda *args: (dict(endpoint_error_mm=0, path_length_m=1), []))
    output = tmp_path / "result.json"
    assert sweep.main(["--out", str(output), "--gpu", "gpu", "--renderer", "renderer",
                       "--location", "local workstation (WSL2)", "--renderer-query", "surfaceless EGL GL_RENDERER",
                       "--engine", "dart", "--route", "straight", "--damping", "1", "--substeps", "10", "--repeats", "1"]) == 0
    result = json.loads(output.read_text())
    env = result["run_env"]
    assert env["ros_discovery_range"] == "LOCALHOST"
    assert env["gz_sim"] == result["versions"]["gz_sim"]
    trial = env["groups"][0]["runs"][0]
    assert trial["ros_domain_id"] == 101
    assert trial["gz_partition"].startswith("tb3-132-")
    assert not trial.keys() & result["groups"][0]["runs"][0].keys()
    assert result["model_sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert result["run_env"]["workstation"]["location"] == "local workstation (WSL2)"
    assert result["run_env"]["workstation"]["renderer_query"] == "surfaceless EGL GL_RENDERER"
    assert result["references"]["isaac"]["damping_1_nm_s_per_rad"] == pytest.approx(180 / math.pi)
    assert result["references"]["isaac"]["unarchived_configurations"] == "Isaac data pending (paused)"
