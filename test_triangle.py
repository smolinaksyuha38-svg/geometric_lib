import unittest
from triangle import aera, perimeter

class TriangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        res = aera(10, 0)
        self.assertEqual(res, 0)

    def test_normal_area(self):
        res = aera(10, 5)
        self.assertEqual(res, 25)

    def test_zero_perimeter(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_normal_perimeter(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)
