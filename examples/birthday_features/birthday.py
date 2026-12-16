import datetime as dt

def next_birthday(birthday_date, today):
    """
    Returns a birthday date object in today's year if birthday
    hasn't passed, otherwise with today's year + 1
    """
    try:
        # build the birtday un current year
        next_bday = birthday_date.replace(year=today.year)
    except ValueError:
        # birthday date may not match if february 29th
        # on non a leap year, use march 1st instead
        next_bday = dt.date(today.year, 3, 1)

    if next_bday < today:
        # if birthday already passed, when updating the year to current year
        # the date will be lower than today
        try:
            next_bday = birthday_date.replace(year=today.year + 1)
        except ValueError:
            # birthday date may not match if february 29th
            # on non a leap year, use march 1st instead
            next_bday = dt.date(today.year + 1, 3, 1)

    return next_bday

def ask_for_birthday_date():
    try:
        birthday = input("Please enter your birthday date in the format of 'DD/MM/YYYY': ")
        birthday_date = dt.date.strptime(birthday, "%d/%m/%Y")
    except ValueError:
        print("Check the input format to match 'DD/MM/YYYY' please.")

        today = dt.date.today()

        if birthday_date > today:
            print("Birthday date cannot be in the future.")
            return

        birthday_date_weekday = birthday_date.strftime("%A")
        # birthday date in the current or next year
        next_bday = next_birthday(birthday_date, today)
        # timedelta value
        days_until = (next_bday - today).days

        # comparing if the month and day passed gives accuracy to age value
        birthday_already_passed = (today.month, today.day) >= (birthday_date.month, birthday_date.day)
        age = abs(today.year - birthday_date.year)
        age = age if birthday_already_passed else age -1

        print(f"Your were born a {birthday_date_weekday}.")
        if days_until == 0:
            print("Happy Birthday!!!!")
        else:
            print(f"Left {days_until} days to your birthay!")
        print(f"You are {age}.")

if __name__ == "__main__":
    ask_for_birthday_date()
