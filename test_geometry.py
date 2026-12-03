import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_radius_two(self):
        self.assertAlmostEqual(circle.area(2), 4 * math.pi)

    def test_perimeter_half_unit_radius(self):
        self.assertAlmostEqual(circle.perimeter(0.5), math.pi)

    def test_area_zero_radius(self):
        self.assertAlmostEqual(circle.area(0), 0)

    def test_perimeter_zero_radius(self):
        self.assertAlmostEqual(circle.perimeter(0), 0)



class RectangleTestCase(unittest.TestCase):
    def test_area_unequal_sides(self):
        self.assertEqual(rectangle.area(3, 7), 21)

    def test_area_equal_sides(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_zero_width(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_perimeter_fractional_width(self):
        self.assertEqual(rectangle.perimeter(2.5, 4), 13)



class SquareTestCase(unittest.TestCase):
    def test_area_side_three(self):
        self.assertEqual(square.area(3), 9)

    def test_perimeter_side_three(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_area_half_unit_side(self):
        self.assertEqual(square.area(0.5), 0.25)

    def test_perimeter_zero_side(self):
        self.assertEqual(square.perimeter(0), 0)



class TriangleTestCase(unittest.TestCase):
    def test_area_base_and_height(self):
        self.assertEqual(triangle.area(5, 3), 7.5)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_perimeter_scalene(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_fractional_sides(self):
        self.assertEqual(triangle.perimeter(2.5, 3, 4), 9.5)
