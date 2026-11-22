import unittest
from circle import *
from rectangle import *
from square import *

class CircleTestCase(unittest.TestCase):
    def test_radius_small_area(self):
        self.assertAlmostEqual(area(3), 28.26)

    def test_radius_zero_area(self):
        self.assertEqual(area(0), 0)

    def test_radius_big_area(self):
        self.assertAlmostEqual(area(12312492194), 476016037045756331617,04)

    def test_radius_small_perimeter(self):
        self.assertAlmostEqual(perimeter(4), 25,12)

    def test_radius_zero_perimeter(self):
        self.assertEqual(perimeter(0), 0)

    def test_radius_big_perimeter(self):
        self.assertAlmostEqual(perimeter(8719918), 54761085,04)