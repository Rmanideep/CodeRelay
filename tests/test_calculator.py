import unittest

from calculator import add


class TestCalculator(unittest.TestCase):
    def test_add_positive(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_add_zero(self) -> None:
        self.assertEqual(add(4, 0), 4)
