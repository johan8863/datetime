"""datetime instance methods"""
import datetime as dt

today = dt.datetime.today()

# datetime.date()
# Return date object with same year, month and day.
today_date = today.date()

# datetime.time()
# Return time object with same hour, minute, second, 
# microsecond and fold. tzinfo is None. See also method timetz().
today_time = today.time()

# datetime.timetz()
# Return time object with same hour, minute, second, 
# microsecond, fold, and tzinfo attributes. See also method time().
today_time_tz = today.timetz()

# datetime.replace(
#     year=self.year, 
#     month=self.month, 
#     day=self.day, 
#     hour=self.hour,
#     minute=self.minute,
#     second=self.second,
#     microsecond=self.microsecond,
#     tzinfo=self.tzinfo,
#     *,
#     fold=0
# )
# Return a new datetime object with the same attributes, but with specified
# parameters updated. Note that tzinfo=None can be specified to create a naive
# datetime from an aware datetime with no conversion of date and time data.
tomorrow = today.replace(day=(today + dt.timedelta(days=1)).day)
