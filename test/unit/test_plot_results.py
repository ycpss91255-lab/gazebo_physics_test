import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from plot_results import d455_series, load_series, sag_series


class PlotResultsTest(unittest.TestCase):
    def test_sag_uses_both_schemas_and_computes_law(self):
        paths = [ROOT / "test/results/A-212.json", ROOT / "test/isaac_ref/A-212-sag.json"]
        gazebo, isaac, prediction = sag_series([json.loads(path.read_text()) for path in paths])
        self.assertEqual(gazebo.x[0], 5000)
        self.assertAlmostEqual(gazebo.y[0], 19.62)
        self.assertAlmostEqual(isaac.y[0], 19.432324171066274)
        self.assertAlmostEqual(prediction.y[0], 19.62)

    def test_trace_selects_gain_and_computes_signed_error(self):
        document = json.loads((ROOT / "test/results/D1-viz.json").read_text())
        command, actual, error = load_series(
            document, "measurements.frames", "t_s",
            ["Command=cmd_x_m", "Actual=actual_x_m", "Error=cmd_x_m - actual_x_m"],
            ["k=10000"],
        )
        self.assertEqual(len(command.x), 32)
        self.assertEqual(command.x, actual.x)
        self.assertEqual(error.y, [left - right for left, right in zip(command.y, actual.y)])

    def test_missing_samples_cannot_be_plotted(self):
        with self.assertRaisesRegex(ValueError, "no samples"):
            load_series({"rows": []}, "rows", "time_s", ["Pose=x_m"], [])


def test_d455_plots_median_with_asymmetric_min_max_whiskers():
    document = {"cases": [
        {"mode": "depth", "pairs": 4, "rtf": {"median": 0.7, "min": 0.5, "max": 0.8}},
        {"mode": "depth", "pairs": 0, "rtf": {"median": 1, "min": 1, "max": 1}},
        {"mode": "depth-rgb", "pairs": 4, "rtf": {"median": 0.3, "min": 0.2, "max": 0.5}},
    ]}
    depth, combined = d455_series(document, "rtf")
    assert depth.x == [0, 4]
    assert depth.y == [1, 0.7]
    assert depth.lower == [1, 0.5]
    assert depth.upper == [1, 0.8]
    assert combined.y == [0.3]


def test_d455_chart_uses_physics_when_vram_unavailable():
    from plot_results import d455_metrics

    doc = {"sensor_period_s": 1 / 30, "cases": [{"render_vram_peak_sample_mib": None}]}
    assert d455_metrics(doc)[-1][0] == "physics_wall_hz"
    doc["cases"].append({"render_vram_peak_sample_mib": {"median": 123}})
    assert d455_metrics(doc)[-1][0] == "render_vram_peak_sample_mib"
