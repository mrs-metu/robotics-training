"""Test the installed package from outside its source directory."""

import math
import unittest

from lab_encoder import Encoder


class EncoderTests(unittest.TestCase):
    def test_signed_angles(self):
        encoder = Encoder()
        for ticks, expected in [(0, 0), (1024, math.pi / 2),
                                (-1024, -math.pi / 2), (4096, math.tau)]:
            with self.subTest(ticks=ticks):
                self.assertAlmostEqual(encoder.radians(ticks), expected, places=12)

    def test_separate_calibrations(self):
        left, right = Encoder(), Encoder()
        left.resolution = 2048
        self.assertAlmostEqual(left.radians(1024), math.pi)
        self.assertAlmostEqual(right.radians(1024), math.pi / 2)

    def test_invalid_resolution(self):
        encoder = Encoder()
        for value in (0, -1):
            with self.assertRaises(ValueError):
                encoder.resolution = value
            self.assertEqual(encoder.resolution, 4096)


if __name__ == "__main__":
    unittest.main()
