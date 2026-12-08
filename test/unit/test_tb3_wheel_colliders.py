import json

import pytest

from exp_tb3_wheel_colliders import MODEL_DIRECTORY, VARIANTS, main, make_world, summarize


def test_missing_models_are_explicit(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    output = tmp_path / "result.json"
    assert main(["--out", str(output)]) == 0
    assert "needs local models" in capsys.readouterr().out
    assert json.loads(output.read_text())["status"] == "skipped"


def test_partial_models_report_all_missing_variants(tmp_path, monkeypatch):
    monkeypatch.setenv("ISAAC_TEST_MODELS", str(tmp_path))
    directory = tmp_path / MODEL_DIRECTORY
    directory.mkdir(parents=True)
    (directory / f"{VARIANTS[0]}.sdf").touch()
    output = tmp_path / "result.json"
    main(["--out", str(output)])
    assert json.loads(output.read_text())["missing"] == ["hull.sdf", "sphere.sdf"]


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
