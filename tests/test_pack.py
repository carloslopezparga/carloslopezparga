"""The pictures leave no box on the page: the shadow is gone before the border, and what is solid stays as it was."""
import importlib.util
import unittest
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("pack", Path(__file__).resolve().parents[1] / "scripts" / "blender" / "pack.py")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)


class Feather(unittest.TestCase):
    def setUp(self):
        self.frames = np.zeros((2, 100, 200, 4), np.uint8)
        self.frames[..., 3] = 60                        # a shadow over everything, up to the border
        self.frames[:, 30:70, 20:192] = 255             # and a set that nearly touches it on the right
        self.out = pack.feather(self.frames)

    def test_nothing_is_left_at_the_border(self):
        for edge in (self.out[:, 0], self.out[:, -1], self.out[:, :, 0], self.out[:, :, -1]):
            self.assertEqual(edge[..., 3].max(), 0)

    def test_what_is_solid_does_not_fade(self):
        self.assertTrue((self.out[:, 30:70, 20:192] == 255).all())

    def test_the_shadow_goes_little_by_little(self):
        row = self.out[0, 90, :, 3].astype(int)         # below the set, from one side to the other
        self.assertLess(np.abs(np.diff(row)).max(), 6)
        column = self.out[0, 70:, 196, 3].astype(int)   # and next to its right side, where there is no room
        self.assertLess(column.max(), 12)


class Steady(unittest.TestCase):
    def test_a_soft_shadow_that_comes_and_goes_leaves_no_step(self):
        frames = np.zeros((9, 40, 120, 4), np.uint8)
        frames[..., 3] = 80
        frames[0, :, :, 3] += np.linspace(0, 24, 120).astype(np.uint8)       # in one frame it is a little darker
        row = pack.steady(frames)[0, 20, :, 3].astype(int)
        self.assertEqual(row[0], 80)                    # where nothing moves, the median
        self.assertEqual(row[-1], 104)                  # where it does, what was drawn
        self.assertLessEqual(np.abs(np.diff(row)).max(), 2)


class Colour(unittest.TestCase):
    def test_the_picture_starts_with_the_colour_of_the_page(self):
        """White comes back as white, and the dark page as itself or one step away: a border that nobody can see."""
        for page, colour, step in (((255, 255, 255), pack.PAGE["light"], 0), ((13, 17, 23), pack.PAGE["dark"], 1)):
            raw = np.frombuffer(pack.planes(np.full((4, 6, 3), colour, np.uint8)), np.uint8)
            self.assertEqual(len(raw), 24 + 6 + 6)      # all the light, a quarter of each colour
            y, u, v = (int(raw[i]) - d for i, d in ((0, 0), (24, 128), (30, 128)))
            back = (y + 1.5748 * v, y - 0.1873 * u - 0.4681 * v, y + 1.8556 * u)
            self.assertLessEqual(max(abs(round(a) - b) for a, b in zip(back, page)), step)


if __name__ == "__main__":
    unittest.main()
