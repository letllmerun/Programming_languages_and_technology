import unittest
from solution import calculate

class CalcTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(2, 3, "+"), 5)
    def test_subtract(self):
        self.assertEqual(calculate(10, 3, "-"), 7)
    def test_subtract_zero(self):
        self.assertEqual(calculate(5, 0, "-"), 5)
    def test_multiply(self):
        self.assertEqual(calculate(4, 0, "*"), 0)
    def test_divide(self):
        self.assertAlmostEqual(calculate(7, 2, "/"), 3.5)
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(1, 0, "/")
    def test_unknown_op(self):
        with self.assertRaises(ValueError):
            calculate(1, 2, "%")

if __name__ == "__main__":
    unittest.main()