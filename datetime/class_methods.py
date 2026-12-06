import datetime as dt
import pytz

# classmethod datetime.today()
# Return the current local date and time, with tzinfo None.

today = dt.datetime.today()

# classmethod datetime.now(tz=None)
# Return the current local date and time.

tz_havana = pytz.timezone('America/Havana') # optional
now_datetime = dt.datetime.now(tz=tz_havana)

# classmethod datetime.fromtimestamp(timestamp, tz=None)

# Return the local date and time corresponding to the POSIX timestamp, 
# such as is returned by time.time(). If optional argument tz is None or not 
# specified, the timestamp is converted to the platform’s local date and time, 
# and the returned datetime object is naive.

# As a reminder a timestamp is the time in seconds since 
# the `epoch` January 1st, 1970

fromtimestamp_datetime = dt.datetime.fromtimestamp(86400)

# classmethod datetime.fromordinal(ordinal)
# Return the datetime corresponding to the proleptic Gregorian ordinal, 
# where January 1 of year 1 has ordinal 1. ValueError is raised 
# unless 1 <= ordinal <= datetime.max.toordinal(). The hour, minute, 
# second and microsecond of the result are all 0, and tzinfo is None.

mother_birthday_ordinal = dt.datetime(1963, 12, 14).toordinal()
fromordinal_datetime = dt.datetime.fromordinal(mother_birthday_ordinal)

# classmethod datetime.fromisoformat(date_string)
# Return a datetime corresponding to a date_string in any valid ISO 8601 format, 
# with the following exceptions:

# 1. Time zone offsets may have fractional seconds.
# 2. The T separator may be replaced by any single unicode character.
# 3. Fractional hours and minutes are not supported.
# 4. Reduced precision dates are not currently supported (YYYY-MM, YYYY).
# 5. Extended date representations are not currently supported (±YYYYYY-MM-DD).
# 6. Ordinal dates are not currently supported (YYYY-OOO).

# Examples
dt_iso = dt.datetime.fromisoformat('1935-09-18')
dt_iso_collapsed = dt.datetime.fromisoformat('19880521')
dt_iso_time = dt.datetime.fromisoformat('1988-05-21T09:28')
dt_iso_time_timezone = dt.datetime.fromisoformat('1988-05-21T09:28Z')
dt_iso_time_collapsed = dt.datetime.fromisoformat('19880521T0928')
dt_iso_weekday_time = dt.datetime.fromisoformat('1988-W20-6T09:28')
dt_iso_date_space_time = dt.datetime.fromisoformat('1988-05-21 09:28:38.635577')

# classmethod datetime.fromisocalendar(year, week, day)
# Return a datetime corresponding to the ISO calendar date specified by year, week and day.
# The non-date components of the datetime are populated with their normal default values.
# This is the inverse of the function datetime.isocalendar().

fromisoccalendar_datetime = dt.datetime.fromisocalendar(1988, 20, 6)
print(fromisoccalendar_datetime)
