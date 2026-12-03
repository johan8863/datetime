import datetime as dt

today = dt.date.today()
mother_birthday = dt.date(1963, 12, 14)

if mother_birthday < today:
    mother_birthday = mother_birthday.replace(year=today.year)

days_to_bth = abs(mother_birthday - today)
print(days_to_bth)
