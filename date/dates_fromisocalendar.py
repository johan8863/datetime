"""
date.fromisocalendar(year, week, day)

Return a date corresponding to the ISO calendar date specified by year,
week and day. This is the inverse of the function date.isocalendar().
"""

import datetime as dt

mother_birthday = dt.date.fromisocalendar(year=1963, week=50, day=6)
print(mother_birthday)
