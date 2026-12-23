import json
import unittest
from pathlib import Path
from unittest.mock import patch


class Vlp16ChartTest(unittest.TestCase):
    def test_chart_uses_measured_medians(self):
        try:
            import matplotlib
        except ModuleNotFoundError:
            self.skipTest("Chart rendering needs matplotlib")
        from tools.plot_vlp16_lidar_cost import plot

        path = Path(__file__).resolve().parents[1] / "test/results/vlp16-lidar-cost.json"
        result = json.loads(path.read_text())
        with patch("matplotlib.figure.Figure.savefig", autospec=True) as save:
            plot(result, Path("result.png"))
        figure = save.call_args.args[0]
        self.assertEqual(list(figure.axes[1].lines[0].get_ydata()),
                         [row["rtf"] for row in result["summary"]])
