import unittest
from solution import rectangle_area

class RectangleAreaTests(unittest.TestCase):
    def test_regular_values(self):
        self.assertEqual(rectangle_area(4, 5), 20)

    def test_fractional_values(self):
        self.assertAlmostEqual(rectangle_area(2.5, 4), 10)

    def test_small_positive_sides(self):
        self.assertAlmostEqual(rectangle_area(0.5, 0.2), 0.1)

    def test_zero_side_is_invalid(self):
        with self.assertRaises(ValueError):
            rectangle_area(0, 5)

    def test_negative_side_is_invalid(self):
        with self.assertRaises(ValueError):
            rectangle_area(4, -3)

    def test_boolean_is_invalid_creative_requirement(self):
        with self.assertRaises(ValueError):
            rectangle_area(True, 5)

if __name__ == "__main__":
    unittest.main()
