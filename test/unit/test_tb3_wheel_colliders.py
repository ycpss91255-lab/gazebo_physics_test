import json
from pathlib import Path

import pytest

from exp_tb3_wheel_colliders import MODEL_DIRECTORY, VARIANTS, main, make_world, summarize


def test_missing_models_are_explicit(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    output = tmp_path / "result.json"
    assert main(["--out", str(output)]) == 0
    assert "needs local models" in capsys.readouterr().out
    assert not output.exists()
    assert main(["--out", str(output), "--require-models"]) == 1


def test_partial_models_report_all_missing_variants(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    directory = tmp_path / MODEL_DIRECTORY
    directory.mkdir(parents=True)
    (directory / f"{VARIANTS[0]}.sdf").touch()
    output = tmp_path / "result.json"
    main(["--out", str(output)])
    assert "tb3-wheel-colliders: needs local models: hull.sdf, sphere.sdf" in capsys.readouterr().out


def test_metrics_use_settled_baseline_and_tail():
    rows = [
        [599, [[0, 0], [0, 0]], [[0, 0, 0, 1, 0, 0, 0]]],
        [600, [[0, 0], [0, 0]], [[1, 2, 0, 1, 0, 0, 0]]],
        [1200, [[5, 3], [5, 3]], [[2, 2, 0, 1, 0, 0, 0]]],
        [5400, [[40, 4], [40, 5]], [[3, 3, 0, 1, 0, 0, 0]]],
        [6600, [[50, 6], [50, 5]], [[4, 6, 0, 0, 0, 0, 1]]],
    ]
    metrics, trace = summarize(rows)
    assert metrics["travel_m"] == 5
    assert metrics["effective_radius_m"] == pytest.approx(10 ** 0.5 / 10)
    assert metrics["ride_height_tail_mean_m"] == 0
    assert metrics["heading_drift_rad"] == pytest.approx(3.141592653589793)
    assert metrics["wheel_tail_mean_rad_s"] == [5, 5]
    assert metrics["wheel_tail_std_rad_s"] == [1, 0]
    assert [sample[0] for sample in trace] == [0, 1, 8, 10]


def test_sphere_case_rejects_cylinder_model(tmp_path):
    model = tmp_path / "sphere.sdf"
    links = []
    for side in ("left", "right"):
        links.append(f"""
          <link name="caster_back_{side}_link"><collision><surface><friction>
            <ode><mu>0.01</mu></ode><bullet><friction>0.01</friction></bullet>
          </friction></surface></collision></link>
          <link name="wheel_{side}_link"><collision><geometry>
            <cylinder><radius>0.033</radius><length>0.018</length></cylinder>
          </geometry></collision></link>""")
    model.write_text('<model name="waffle_pi">' + "".join(links) + "</model>")
    with pytest.raises(ValueError, match="expected sphere wheel collision"):
        make_world(model, "dart", "test-partition")


def test_world_sets_drop_and_all_contact_coefficients(tmp_path):
    import xml.etree.ElementTree as ET

    path = tmp_path / "sphere.sdf"
    names = ["base_footprint", "wheel_left_link", "wheel_right_link",
             "caster_back_left_link", "caster_back_right_link"]
    links = "".join(f'<link name="{name}"><collision><geometry><sphere><radius>0.033</radius>'
                    '</sphere></geometry><surface/></collision></link>' for name in names)
    path.write_text(f'<model name="waffle_pi"><pose>0 0 1 0 0 0</pose>{links}</model>')
    model = ET.fromstring(make_world(path, "bullet-featherstone", "test").models[-1])
    assert model.findtext("pose") == "0 0 0.03 0 0 0"
    for link in model.findall("link"):
        surface = link.find("collision/surface")
        assert float(surface.findtext("bounce/restitution_coefficient")) == 0
        for key in ("ode/mu", "ode/mu2", "bullet/friction", "bullet/friction2"):
            expected = 0.01 if link.get("name").startswith("caster") else 1
            assert float(surface.findtext("friction/" + key)) == expected


def test_camera_selection_requires_a_frame_in_every_interval(tmp_path):
    from tools.record_tb3 import select

    frames = [tmp_path / f"{round((1 + i / 60) * 1e9)}.ppm" for i in range(600)]
    for frame in frames:
        frame.touch()
    assert select(tmp_path) == frames
    frames[120].unlink()
    with pytest.raises(ValueError, match="missing camera"):
        select(tmp_path)


def test_camera_panels_match_isolated_sweep():
    results = Path("test/results")
    sweep = json.loads((results / "tb3-wheel-colliders.json").read_text())
    proof = json.loads((results / "artifacts/tb3-video-fps.json").read_text())
    for data in (sweep, proof):
        env = data["run_env"]
        cases = env["cases"].values()
        assert len({case["gz_partition"] for case in cases}) == 6
        domains = {case["ros_domain_id"] for case in cases}
        assert len(domains) == 6 and domains.isdisjoint({0, 73})
        assert env["ros_automatic_discovery_range"] == "LOCALHOST"
    travel = {(run["engine"], run["variant"]): run["metrics"]["travel_m"]
              for run in sweep["measurements"]}
    assert len(travel) == 6
    assert travel == {(panel["engine"], panel["variant"]): panel["travel_m"]
                      for panel in proof["panels"]}
