import pytest

import exp_tb3_open_loop as sweep


@pytest.mark.parametrize("engine", sweep.ENGINES)
def test_tb3_open_loop_model(engine):
    path = sweep.model_path()
    if not path.is_file():
        pytest.skip("needs local models: converted Waffle Pi sphere.sdf")
    model, track = sweep.load_model(path)
    assert track == pytest.approx(0.288)
    domains = iter(range(27, 29) if engine == "dart" else range(29, 31))
    result = sweep.run_group(model, track, engine, "straight", 1, 10, domains, 2)
    assert all(run["status"] == "completed" for run in result["runs"])
    assert all(run["path_length_m"] > 0.5 for run in result["runs"])
    assert isinstance(result["bit_identical"], bool)
