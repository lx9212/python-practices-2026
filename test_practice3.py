"""Тесты вычислений, исключения и вызова print с помощью Mock."""

import unittest
from unittest.mock import Mock, patch

from practice3 import divide, greet


class DivideTests(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(divide(10, 2), 5)

    def test_fractional_result(self):
        self.assertAlmostEqual(divide(-1, 3), -1 / 3)

    def test_zero_divisor(self):
        with self.assertRaisesRegex(ValueError, "Делитель"):
            divide(10, 0)


class GreetTests(unittest.TestCase):
    def test_print_output(self):
        mock_print = Mock()
        with patch("builtins.print", mock_print):
            greet("Елисей")
        mock_print.assert_called_once_with("Привет, Елисей!")


if __name__ == "__main__":
    unittest.main(verbosity=2)
