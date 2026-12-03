import datetime as dt

# date.replace(year=self.year, month=self.month, day=self.day)
# Returns a new date object with the same values, but with specified parameters updated.

date_replace_source = dt.date(2026, 12, 13)
date_replaced = date_replace_source.replace(day=14)

# date.toordinal(date)
# Returns the proleptic Gregorian calendar(the number of days),
# where January 1 of year 1 has ordinal 1

gregorian_day_one = dt.date(1, 1, 1)
ordinal_one = dt.date.toordinal(gregorian_day_one)

today = dt.date.today()
ordinal_today = dt.date.toordinal(today)

# date.weekday()
# Return the day of the week as an integer, where Monday is 0 and Sunday is 6.
today_weekday = today.weekday()

# date.isoweekday()
# Return the day of the week as an integer, where Monday is 1 and Sunday is 7.
today_isoweekday = today.isoweekday()

# date.isocalendar()
# Return a named tuple object with three components: year, week and weekday.

today_isocalendar = today.isocalendar()

### date.isoformat() ###
# Return a string representing the date in ISO 8601 format, YYYY-MM-DD

today_isoformat = today.isoformat()

# date.__str__()
# For a date d, str(d) or d.__str__() is equivalent to d.isoformat()

# date.ctime()
# Return a string representing the date
today_ctime = today.ctime()

print(dt.datetime.today().ctime())
