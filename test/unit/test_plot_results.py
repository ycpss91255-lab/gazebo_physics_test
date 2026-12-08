import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from plot_results import load_series, sag_series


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
