from pathlib import Path
from fractions import Fraction
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from record_law_videos import ITEMS, frame_review_times, interaction_case, regular_shot, sample_for_stamp, selected_shots


class RecorderTest(unittest.TestCase):
    def test_required_scenes_have_distinct_outputs(self):
        self.assertEqual(set(ITEMS), {
            "P0", "A-212", "A-227", "A-216", "A-219", "A-189", "B-215", "B-218",
            "B-220", "B-220-engines", "C-221", "C-221-artic", "C-229", "D1", "D2", "D1-viz", "209", "94", "A-212-load", "planar-drive", "planar-cmd-vel",
        })

    def test_weld_clip_compares_rigid_seam_with_spring_control(self):
        shots = selected_shots("C-221", {})
        self.assertEqual([shot.aim[1] for shot, _ in shots], [3, 27])
        self.assertEqual([shot.metrics[0][1][1] for shot, _ in shots], ["1", "9"])

    def test_interaction_runs_only_recorded_gain_and_preserves_control(self):
        with patch("record_law_videos.interaction.setup") as setup, \
             patch("record_law_videos.interaction.push_points") as grade:
            world = setup.return_value = (unittest.mock.Mock(dt=.001), {"offset": 0}, ["cases"])
            world[0].run.return_value = [(1, [], [])]
            grade.return_value = [{"contact_backoff_mm": .49}]
            self.assertEqual(interaction_case("push"), {"points": [{"contact_backoff_mm": .49}]})
            setup.assert_called_once_with(10000, "push", lanes=("noFF",))
            grade.assert_called_once_with(world[0].run.return_value, [0], ["cases"], 10000, .001, 1)

    def test_review_frames_show_both_chapters_after_motion(self):
        for item in ("P0", "B-218", "B-220-engines", "C-221"):
            self.assertEqual(frame_review_times(item, 8, False), (3, 7))
        self.assertEqual(frame_review_times("B-218", 8, True), (2, 6))
        self.assertEqual(frame_review_times("A-212", 8, False), (2, 6))

    def test_forklift_clip_includes_the_approach_and_complete_turn(self):
        self.assertEqual(regular_shot("94").window, (2, 30))

    def test_camera_stamp_selects_post_step_sample(self):
        rows = [(i, [], []) for i in range(1, 5)]
        self.assertEqual(sample_for_stamp(rows, 2_000_000, .001), rows[1])
        with self.assertRaises(ValueError):
            sample_for_stamp(rows, 5_000_000, .001)

    def test_capture_clock_has_sixty_frames_per_simulated_second(self):
        from record_law_videos import frame_times

        stamps = frame_times(Fraction(3, 2), Fraction(7, 2))
        self.assertEqual(len(stamps), 120)
        self.assertEqual(stamps[0], Fraction(3, 2))
        self.assertEqual(stamps[-1] + Fraction(1, 60), Fraction(7, 2))
        self.assertEqual({b - a for a, b in zip(stamps, stamps[1:])}, {Fraction(1, 60)})

    def test_camera_sampling_uses_a_distinct_frame_near_each_tick(self):
        from record_law_videos import camera_frames

        images = [Path(f"{i * 1_000_000}.ppm") for i in range(1, 51)]
        frames = list(camera_frames(images, 0, Fraction(1, 20)))
        self.assertEqual([path.name for path, _ in frames], ["1000000.ppm", "17000000.ppm", "33000000.ppm"])
        self.assertEqual([stamp for _, stamp in frames], [0, 1 / 60, 2 / 60])
        with self.assertRaises(ValueError):
            list(camera_frames(images[:1], 0, Fraction(1, 20)))


if __name__ == "__main__":
    unittest.main()


class PrecisionAndPlanarVideoTest(unittest.TestCase):
    def test_historical_experiments_have_timestamped_camera_recipes(self):
        from record_law_videos import ITEMS, load_reference, selected_shots

        for item in ("A-212-load", "planar-drive"):
            with self.subTest(item=item):
                self.assertIn(item, ITEMS)
                reference = load_reference(item)
                shots = selected_shots(item, reference)
                self.assertTrue(shots)
                for shot, _ in shots:
                    self.assertGreaterEqual(shot.camera_rate, 60)
                    self.assertTrue(shot.metrics)
