from datetime import datetime as dt
import pytz

# classmethod datetime.today()
# Return the current local date and time, with tzinfo None.

today = dt.today()

# classmethod datetime.now(tz=None)
# Return the current local date and time.

tz_havana = pytz.timezone('America/Havana') # optional
now_datetime = dt.now(tz=tz_havana)

# classmethod datetime.fromtimestamp(timestamp, tz=None)

# Return the local date and time corresponding to the POSIX timestamp, 
# such as is returned by time.time(). If optional argument tz is None or not 
# specified, the timestamp is converted to the platform’s local date and time, 
# and the returned datetime object is naive.

# As a reminder a timestamp is the time in seconds since 
# the `epoch` January 1st, 1970

# Note that the `tz` parameter can be set to adjust the timezone

fromtimestamp_datetime = dt.fromtimestamp(86400)