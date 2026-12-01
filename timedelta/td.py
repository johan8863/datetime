import datetime as dt

# A timedelta object represents a duration, the difference
# between two datetime or date instances.

# e.g tomorrow date
# print(dt.datetime.now() + dt.timedelta(days=1))

# class datetime.timedelta(days=0, seconds=0, microseconds=0, milliseconds=0, minutes=0, hours=0, weeks=0)

# arguments besides days, seconds and microseconds are “merged” and normalized into those three resulting attributes

delta = dt.timedelta(
    days=50,
    seconds=27,
    microseconds=10,
    milliseconds=29000,
    minutes=5,
    hours=8,
    weeks=2,
)

# print(delta)


# receipe to produce more readeble format
def pretty_timedelta(td):
    if td.days >= 0:
        return str(td)
    return f"-({-td!s})"


d = dt.timedelta(hours=-1)
pd = pretty_timedelta(d)

# example of normalization

year = dt.timedelta(days=365)
another_year = dt.timedelta(weeks=40, days=84, hours=23, minutes=50, seconds=600)

# print(year == another_year)
# print(year.total_seconds())

# arithmetic
ten_years = year * 10
# print(ten_years)
# print(ten_years // 10)
nine_years = ten_years - year
# print(nine_years)
three_years = ten_years // 3
# print(three_years)
