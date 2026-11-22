import unittest
import circle
import rectangle
import square

class CircleTestCase(unittest.TestCase):
    def test_radius_small_area(self):
        self.assertAlmostEqual(circle.area(3), 28.274333882308138)

    def test_radius_zero_area(self):
        self.assertEqual(circle.area(0), 0)

    def test_radius_big_area(self):
        self.assertAlmostEqual(circle.area(12312492194), 4.762574792910429e20)

    def test_radius_small_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(4), 25.132741228718345)

    def test_radius_zero_perimeter(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_radius_big_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(8719918), 54788860.6574108)

class SquareTestCase(unittest.TestCase):
    def test_side_small_area(self):
        self.assertEqual(square.area(5), 25)

    def test_side_zero_area(self):
        self.assertEqual(square.area(0), 0)

    def test_side_big_area(self):
        self.assertEqual(square.area(571241), 326316280081)

    def test_side_small_perimeter(self):
        self.assertEqual(square.perimeter(8), 32)

    def test_side_zero_perimeter(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_side_big_perimeter(self):
        self.assertEqual(square.perimeter(42981203), 171924812)


class RectangleTestCase(unittest.TestCase):
    def test_sides_small_area(self):
        self.assertEqual(rectangle.area(4, 3), 12)

    def test_sides_zero_area(self):
        self.assertEqual(rectangle.area(0, 0), 0)

    def test_first_side_zero_area(self):
        self.assertEqual(rectangle.area(0, 14), 0)

    def test_second_side_zero_area(self):
        self.assertEqual(rectangle.area(8, 0), 0)

    def test_sides_big_area(self):
        self.assertEqual(rectangle.area(78101, 19129), 1493994029)

    def test_sides_small_perimeter(self):
        self.assertEqual(rectangle.perimeter(4, 3), 14)

    def test_sides_zero_perimeter(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_first_side_zero_perimeter(self):
            self.assertEqual(rectangle.perimeter(0, 5), 10)

    def test_second_side_zero_perimeter(self):
        self.assertEqual(rectangle.perimeter(9, 0), 18)

    def test_sides_big_perimeter(self):
        self.assertEqual(rectangle.perimeter(219810, 119189), 677998)