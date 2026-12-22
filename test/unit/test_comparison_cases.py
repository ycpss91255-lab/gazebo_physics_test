import json
import unittest
from unittest.mock import patch

from tools.compare import carry_rows, items_by_id


class ComparisonTest(unittest.TestCase):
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
                tables = [items_by_id(result(item, cases)) for cases in (no_ff, ff + no_ff[::-1], no_ff + ff)]
                key = "stable · noFF, K=100000, D=632.455532"
                self.assertEqual([table[key]["observed"] for table in tables], [20, 20, 20])
                key = "stable · FF, K=10000, D=200"
                self.assertNotIn(key, tables[0])
                self.assertEqual([table[key]["observed"] for table in tables[1:]], [30, 30])

    def test_isaac_dynamic_lane_follows_recorded_flag(self):
        from tools import isaac_adapter as adapter

        for item in ("D1", "D2"):
            with self.subTest(item=item):
                result = adapter.adapt(item)
                self.assertEqual({p["drive_lane"] for p in result["measurements"]["points"]}, {"FF"})
                self.assertNotIn("incomplete_evidence", items_by_id(result))
                raw = json.loads((adapter.REF / f"{item}-{adapter.FILES[item][0]}.json").read_text())
                _, data = adapter.NORMALIZE[item]({**raw, "feedforward": False})
                self.assertEqual({p["drive_lane"] for p in data["points"]}, {"noFF"})

    def test_viz_pairs_by_gain_and_command_across_tick_offsets(self):
        from tools.compare import align_viz_frames

        def result(engine, frames):
            return dict(item="D1-viz", engine=engine, params={}, measurements={"frames": frames},
                        laws=[dict(id=f"sample_time_{j}", observed=p["t_s"], **{"pass": True})
                              for j, p in enumerate(frames)], checks=[], **{"pass": True})

        frame = dict(k=10000, i=4, t_s=0.649, cmd_x_m=0.2596)
        ix = result("isaac", [dict(frame, t_s=1.9, cmd_x_m=0.36),
                              dict(frame, i=23, t_s=6, cmd_x_m=2), dict(frame, i=24, t_s=6.2, cmd_x_m=2)])
        gz = result("gazebo", [frame, dict(frame, k=1000000)])
        mj = result("mujoco", [dict(frame, i=7, t_s=0.643, cmd_x_m=0.2572)])
        for recording, lag in zip((ix, gz, mj), (4.98, 8, 8)):
            recording["laws"].append(dict(id="lag_0", observed=lag, **{"pass": True}))
        isaac, gazebo, mujoco = map(items_by_id, align_viz_frames([ix, gz, mj]))
        key = "lag · K=10000, x=0.2572–0.2596 m"
        self.assertNotIn(key, isaac)
        self.assertEqual([table[key]["observed"] for table in (gazebo, mujoco)], [8, 8])
        self.assertIn("lag · K=10000, x=0.36 m", isaac)
        self.assertTrue(any("K=1e+06" in label for label in gazebo))
        self.assertEqual(sum("x=2 m" in label for label in isaac), 2)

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
