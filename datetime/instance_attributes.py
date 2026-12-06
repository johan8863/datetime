import datetime as dt

today = dt.datetime.today()

# Instance attributes (read-only):


# datetime.year
# Between MINYEAR and MAXYEAR inclusive.
today_year = today.year

# datetime.month
# Between 1 and 12 inclusive.
today_month = today.month

# datetime.day
# Between 1 and the number of days in the given month of the given year.
today_day = today.day

# datetime.hour
# In range(24).
today_hour = today.hour

# datetime.minute
# In range(60).
today_minute = today.minute

# datetime.second
# In range(60).
today_second = today.second

# datetime.microsecond
# In range(1000000).
today_microsecond = today.microsecond

# datetime.tzinfo
# The object passed as the tzinfo argument to the datetime constructor, or None if none was passed.
today_tzinfo = today.tzinfo

# datetime.fold
# In [0, 1]. Used to disambiguate wall times during a repeated interval.
# (A repeated interval occurs when clocks are rolled back at the end of daylight 
# saving time or when the UTC offset for the current zone is decreased for political reasons.) 
# The values 0 and 1 represent, respectively, the earlier and later of the two moments 
# with the same wall time representation.
today_fold = today.fold
