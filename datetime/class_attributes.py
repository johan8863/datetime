import datetime as dt

# datetime.min
# The earliest representable datetime, datetime(MINYEAR, 1, 1, tzinfo=None).
datetime_min = dt.datetime.min

# datetime.max
# The latest representable datetime, datetime(MAXYEAR, 12, 31, 23, 59, 59, 999999, tzinfo=None).
datetime_max = dt.datetime.max

# datetime.resolution
# The smallest possible difference between non-equal datetime objects, timedelta(microseconds=1).
datetime_resolution = dt.datetime.resolution
print(datetime_resolution)