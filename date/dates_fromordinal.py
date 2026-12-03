"""datetime.date.fromordinal receives an integer which starts with one and ends with datetime.date.max.toordinal().
The number counts daylight dates from Gregorian Calendar"""

import datetime as dt

print(dt.date.fromordinal(8863))
print(dt.date.fromordinal(dt.date.max.toordinal()))
