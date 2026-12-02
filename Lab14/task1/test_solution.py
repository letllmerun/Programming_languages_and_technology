import unittest
from solution import rectangle_area

class AreaTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(rectangle_area(3, 4), 12)
    def test_fraction(self):
        self.assertAlmostEqual(rectangle_area(2.5, 2), 5)
    def test_one(self):
        self.assertEqual(rectangle_area(1, 1), 1)
    def test_zero_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(0, 5)
    def test_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(-2, 5)

if __name__ == "__main__":
    unittest.main()