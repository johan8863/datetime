import unittest

from date_validator_lbyl import is_valid_date


class TestValidDateArguments(unittest.TestCase):
    """
    Validates that is_valid_date handles valid and invalid dates,
    including leap year rules.
    """

    def test_valid_date_non_leap_year(self):
        """A valid date in a non-leap year returns True."""
        self.assertTrue(is_valid_date(2026, 12, 17))

    def test_february_29_non_leap_year_returns_false(self):
        """February 29th in a non-leap year returns False."""
        self.assertFalse(is_valid_date(2026, 2, 29))

    def test_february_29_leap_year_returns_true(self):
        """February 29th in a leap year returns True."""
        self.assertTrue(is_valid_date(2028, 2, 29))

    def test_year_divisible_by_400_is_leap(self):
        """2000 is divisible by 400 → leap year, Feb 29 is valid."""
        self.assertTrue(is_valid_date(2000, 2, 29))

    def test_year_divisible_by_100_not_400_is_not_leap(self):
        """1900 is divisible by 100 but not by 400 → not a leap year."""
        self.assertFalse(is_valid_date(1900, 2, 29))

    def test_invalid_month_returns_false(self):
        """Month out of range (13) returns False."""
        self.assertFalse(is_valid_date(2026, 13, 1))

    def test_invalid_day_returns_false(self):
        """Day out of range for the month (April 31) returns False."""
        self.assertFalse(is_valid_date(2026, 4, 31))

    def test_invalid_year_returns_false(self):
        """Year out of range (0) returns False."""
        self.assertFalse(is_valid_date(0, 1, 1))


if __name__ == "__main__":
    unittest.main()