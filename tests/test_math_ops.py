import unittest

from pycalc.math_ops import add, multiply


class MathOpsTests(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_multiply(self) -> None:
        for a, b, expected in [
            (2, 3, 6),
            (-2, 3, -6),
            (2, -3, -6),
            (-2, -3, 6),
            (0, 3, 0),
            (3, 0, 0),
            (0, 0, 0),
        ]:
            with self.subTest(a=a, b=b):
                self.assertEqual(multiply(a, b), expected)


if __name__ == "__main__":
    unittest.main()
