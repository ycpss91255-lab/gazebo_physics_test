from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src/script"))

from record_law_videos import ITEMS, playback_frames, sample_for_stamp, selected_shots


class RecorderTest(unittest.TestCase):
    def test_required_scenes_have_distinct_outputs(self):
        self.assertEqual(set(ITEMS), {
            "P0", "A-212", "A-227", "A-216", "A-219", "A-189", "B-215", "B-218",
            "B-220", "B-220-engines", "C-221", "C-229", "D1", "D2", "D1-viz", "209", "94",
        })

    def test_weld_clip_compares_rigid_seam_with_spring_control(self):
        shots = selected_shots("C-221", {})
        self.assertEqual([shot.aim[1] for shot, _ in shots], [3, 27])
        self.assertEqual([shot.metrics[0][1][1] for shot, _ in shots], ["1", "9"])

    def test_camera_stamp_selects_post_step_sample(self):
        rows = [(i, [], []) for i in range(1, 5)]
        self.assertEqual(sample_for_stamp(rows, 2_000_000, .001), rows[1])
        with self.assertRaises(ValueError):
            sample_for_stamp(rows, 5_000_000, .001)

    def test_playback_keeps_endpoints_and_has_fixed_duration(self):
        images = [Path(f"{i}.ppm") for i in range(1, 8)]
        frames = playback_frames(images, count=4)
        self.assertEqual(frames, [images[i] for i in (0, 2, 4, 6)])
        self.assertEqual(playback_frames(images[:2], count=4),
                         [images[0], images[0], images[1], images[1]])
        with self.assertRaises(ValueError):
            playback_frames(images[:1], count=4)


if __name__ == "__main__":
    unittest.main()
