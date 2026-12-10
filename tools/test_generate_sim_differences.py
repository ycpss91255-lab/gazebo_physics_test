import json
import unittest
from unittest.mock import patch

from tools.compare import carry_rows, items_by_id

from generate_sim_differences import gap, measurement_table, read_result, summarize


class ReportTest(unittest.TestCase):
    def test_cross_engine_gap_needs_two_numeric_observations(self):
        self.assertEqual(gap([{"observed": 1.25}, None, {"observed": 1.5}]), "0.25")
        self.assertEqual(gap([{"observed": True}, None, {"observed": 1.5}]), "—")

    def test_renders_distinct_predictions_and_verdicts(self):
        def result(value, target, passed):
            row = dict(id="sample", observed=value, predicted=target, tolerance="abs", **{"pass": passed})
            return {"laws": [row], "checks": [], "pass": passed}

        rows = measurement_table([result(2, 1, False), result(2, 2, True), None])
        self.assertIn("Isaac 1", rows[2])
        self.assertIn("Gazebo 2", rows[2])
        self.assertIn("**FAIL** | **PASS** | **N/A**", rows[-1])

    def test_reads_mujoco_ros_evidence_and_aligns_shared_measurements(self):
        result = {
            "params": {"command_source": "/cmd_vel"},
            "laws": [
                {"id": "world_translation_position_error_m"},
                {"id": "body_arc_heading_error_rad"},
                {"id": "body_arc_angular_error_radps"},
            ],
            "checks": [],
            "pass": True,
        }
        with patch("generate_sim_differences.git", return_value=json.dumps(result).encode()) as git:
            path, report = read_result({"mujoco": "checkout"}, "mujoco", "planar-cmd-vel")
        self.assertEqual(path, "test/results/planar-cmd-vel.json")
        self.assertEqual([row["id"] for row in report["laws"]],
                         ["straight position", "arc heading", "body_arc_angular_error_radps"])
        self.assertTrue(report["pass"])
        git.assert_called_once()

    def test_dynamic_cases_pair_by_lane_and_gain_with_explicit_gaps(self):
        def result(item, cases):
            return {"item": item, "engine": "gazebo", "measurements": {"points": [
                {"drive_lane": lane, "stiffness": gain, "damping": 2 * gain ** 0.5}
                for lane, gain, value in cases
            ]}, "laws": [
                {"id": f"stable_{i}", "observed": value, "pass": True}
                for i, (_, _, value) in enumerate(cases)
            ], "checks": [], "pass": True}

        for item in ("D1", "D2"):
            with self.subTest(item=item):
                no_ff = [("noFF", 10000, 10), ("noFF", 100000, 20)]
                ff = [("FF", 10000, 30)]
                rows = measurement_table([result(item, no_ff), result(item, ff + no_ff[::-1]),
                                          result(item, no_ff + ff)], items_by_id)
                self.assertTrue(any("20 ✓ | 20 ✓ | 20 ✓ | 0" in row for row in rows), rows)
                self.assertTrue(any("missing | 30 ✓ | 30 ✓ | 0" in row for row in rows), rows)

    def test_carry_thresholds_pair_by_friction(self):
        def result(points):
            return {"measurements": {"thresholds": [
                {"mu": mu, "predicted_v_crit_mps": 1, "carried_max_v": speed,
                 "failed_min_v": speed + 0.1} for mu, speed in points
            ]}}

        rows = carry_rows(result([(0.5, 1), (0.2, 0.5)]),
                          result([(0.2, 0.6), (0.8, 2), (0.5, 1.1)]))
        self.assertIn("| 0.5 | 1.00000 | [1.1, 1.2]", rows[3])
        self.assertIn("| 0.8 | 1.00000 | [2, 2.1] (+100.0%, +110.0%) | missing |", rows)

    def test_inventory_distinguishes_recorded_source_partial_and_missing(self):
        import generate_sim_differences as report

        tracked = {engine: set() for engine in report.PINS}
        tracked["isaac"] = {
            "test/verify_collision_import.py", "test/.verify-collision-import.json",
            "src/script/velocity_test.py", "src/scene/warehouse_pushback.yaml",
            "src/script/cmd_vel_planar_standalone_l2.py",
        }
        tracked["gazebo"] = {"test/results/planar-cmd-vel.json"}
        rows = report.coverage_rows(tracked)
        self.assertEqual(len(rows), 12)
        for item, status in (("verify_collision_import", "Recorded"),
                             ("velocity_test", "Script only"),
                             ("warehouse_pushback", "Scene only")):
            self.assertIn("| missing | missing |", next(row for row in rows if item in row))
            self.assertIn(status, next(row for row in rows if item in row))
        self.assertIn("Partial", next(row for row in rows if "cmd_vel_planar_standalone_l2" in row))

    def test_records_may_have_an_explicit_verdict(self):
        self.assertEqual(summarize({"verdict": "ERROR", "pass": False}), "ERROR")


if __name__ == "__main__":
    unittest.main()
