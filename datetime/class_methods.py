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
