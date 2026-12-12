import unittest
import datetime as dt
from birthday import next_birthday


class TestNextBirthday(unittest.TestCase):

    def test_birthday_upcoming_this_year(self):
        """Birthday later this year → returns this year's date."""
        today = dt.date(2026, 12, 12)
        birhtday = dt.date(2000, 12, 25)
        expected = dt.date(2026, 12, 25)
        self.assertEqual(next_birthday(birhtday, today), expected)

    def test_birthday_already_passed_this_year(self):
        """Birthday earlier this year → returns next year's date."""
        today = dt.date(2026, 12, 12)
        birhtday = dt.date(2000, 8, 10)
        expected = dt.date(2027, 8, 10)
        self.assertEqual(next_birthday(birhtday, today), expected)

    def test_birthday_is_today(self):
        """Birthday is today → returns today (not next year)."""
        today = dt.date(2026, 12, 12)
        birthday = dt.date(1963, 12, 12)
        expected = dt.date(2026, 12, 12)
        self.assertEqual(next_birthday(birthday, today), expected)

    def test_leap_day_non_leap_year_upcoming(self):
        """Feb 29 birthday, non-leap year, birthday still upcoming → Mar 1."""
        today = dt.date(2026, 1, 1) # 2026 is not a leap year
        birthday = dt.date(2000, 2, 29)
        expected = dt.date(2026, 3, 1)
        self.assertEqual(next_birthday(birthday, today), expected)

    def test_leap_day_non_leap_year_already_passed(self):
        """Feb 29 birthday, non-leap year, birthday already passed → Mar 1 next year."""
        today = dt.date(2026, 12, 12) # 2026 is not a leap year
        birthday = dt.date(2000, 2, 29)
        expected = dt.date(2027, 3, 1)
        self.assertEqual(next_birthday(birthday, today), expected)

    def test_leap_day_leap_year(self):
        """Feb 29 birthday, leap year → Feb 29 of that year."""
        today = dt.date(2028, 1, 1) # 2028 is a leap year
        birthday = dt.date(2000, 2, 29)
        expected = dt.date(2028, 2, 29)
        self.assertEqual(next_birthday(birthday, today), expected)


if __name__ == "__main__":
    unittest.main()
        