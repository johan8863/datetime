import datetime as dt
import time

# basic date object
birthday = dt.date(1988, 5, 21)

# current date(head to documentation to clarify youself about Gregorian Calendar)
# https://docs.python.org/3.14/library/datetime.html#date-objects
# https://docs.python.org/3.14/library/datetime.html#id5
today = dt.date.today()

# date.fromtimestamp(timestamp)

# beggining of the epoch January 1st, 1970
# as naive date objects don't include timezone, the result will be
# offsetted to the corresponding timezone
epoch_naive = dt.date.fromtimestamp(0)
# on an aware datetime object, timezone can be specified
epoch_aware = dt.datetime.fromtimestamp(0, tz=dt.timezone.utc)
# to just get the date, use .date chained to .fromtimestamp
# epoch_aware = dt.datetime.fromtimestamp(0, tz=dt.timezone.utc).date()
epoch_naive_next_day = dt.date.fromtimestamp(86400)
epoch_aware_next_day = dt.datetime.fromtimestamp(86400, tz=dt.timezone.utc)

# real timestamp
now = time.time()

today_timestamp = dt.date.fromtimestamp(now)

print("Epoch naive object ->", epoch_naive)
print("Epoch naive next day object ->", epoch_naive_next_day)
print("Epoch aware object ->", epoch_aware)
print("Epoch aware next day object ->", epoch_aware_next_day)
