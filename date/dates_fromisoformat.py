"""
date.fromisoformat(date_string) returns a date corresponding to a `date_string` given in any valid ISO 8601 format, with the following exceptions

- Reduced precision dates are not currently supported (YYYY-MM, YYYY).
- Extended date representations are not currently supported (±YYYYYY-MM-DD).
- Ordinal dates are not currently supported (YYYY-OOO).
"""

import datetime as dt

# extended format
extended = dt.date.fromisoformat("1963-12-14")

# basic format
basic = dt.date.fromisoformat("19350918")

# week format
week_format = dt.date.fromisoformat("1988-W20-6")

print(extended, basic, week_format)
