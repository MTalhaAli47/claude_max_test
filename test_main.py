import unittest

from main import add, multiply


class TestAdd(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-2, 5), 3)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(7, 0), 7)


class TestMultiply(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)


if __name__ == "__main__":
    unittest.main()
