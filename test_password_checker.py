"""
Basic unit tests for password_checker.py
Run with: python -m unittest test_password_checker.py
"""

import unittest
from password_checker import (
    has_uppercase,
    has_lowercase,
    has_digit,
    has_special_char,
    has_common_pattern,
    check_password_strength,
)


class TestPasswordChecker(unittest.TestCase):
    def test_has_uppercase(self):
        self.assertTrue(has_uppercase("Hello"))
        self.assertFalse(has_uppercase("hello"))

    def test_has_lowercase(self):
        self.assertTrue(has_lowercase("Hello"))
        self.assertFalse(has_lowercase("HELLO"))

    def test_has_digit(self):
        self.assertTrue(has_digit("abc123"))
        self.assertFalse(has_digit("abcdef"))

    def test_has_special_char(self):
        self.assertTrue(has_special_char("abc!"))
        self.assertFalse(has_special_char("abc123"))

    def test_common_password_detected(self):
        self.assertTrue(has_common_pattern("password"))
        self.assertTrue(has_common_pattern("Password"))

    def test_repeated_chars_detected(self):
        self.assertTrue(has_common_pattern("aaaaBBBB1"))

    def test_sequence_detected(self):
        self.assertTrue(has_common_pattern("abcd1234"))
        self.assertTrue(has_common_pattern("myPass1234"))

    def test_weak_password_rating(self):
        result = check_password_strength("password")
        self.assertIn(result["rating"], ["Very Weak", "Weak"])

    def test_strong_password_rating(self):
        result = check_password_strength("Xk9#mQ2$vL7@pR4!")
        self.assertIn(result["rating"], ["Strong", "Very Strong"])

    def test_feedback_present_for_weak_password(self):
        result = check_password_strength("abc")
        self.assertTrue(len(result["feedback"]) > 0)

    def test_feedback_empty_for_ideal_password(self):
        result = check_password_strength("Xk9#mQ2$vL7@pR4!")
        self.assertEqual(result["feedback"], [])


if __name__ == "__main__":
    unittest.main()
