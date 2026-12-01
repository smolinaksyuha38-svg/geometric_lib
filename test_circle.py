import unittest
import math
from circle import area, perimeter

class CircleTestCase(unittest.TestCase):
    def test_zero_area(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_normal_area(self):
        res = area(10)
        self.assertAlmostEqual(res, math.pi * 100)

    def test_zero_perimeter(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_normal_perimeter(self):
        res = perimeter(10)
        self.assertAlmostEqual(res, 2 * math.pi * 10)
