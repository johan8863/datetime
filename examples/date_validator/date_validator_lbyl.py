import datetime as dt

MONTHS_DAYS = [
    ("january", 31),
    ("february", 28),
    ("march", 31),
    ("april", 30),
    ("may", 31),
    ("june", 30),
    ("july", 31),
    ("august", 31),
    ("september", 30),
    ("october", 31),
    ("november", 30),
    ("december", 31),
]

def is_valid_date(year, month, day):
    """
    Returns True if all arguments are valids for
    a date object, False otherwise
    """
    if year < dt.MINYEAR or year > dt.MAXYEAR:
        return False

    is_leap_year = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

    if month - 1 not in range(len(MONTHS_DAYS)):
        return False

    if is_leap_year:
        if month == 2:
            if day < 1 or day > 29:
                return False
        else:
            if day < 1 or day > MONTHS_DAYS[month - 1][1]:
                return False
    else:
        if day < 1 or day > MONTHS_DAYS[month - 1][1]:
            return False


    return True

if __name__ == "__main__":
    print("Let's try to build a valid date!")
    try:
        year = int(input("Enter the year: "))
        month = int(input("Enter the month: "))
        day = int(input("Enter the day: "))

        if is_valid_date(year, month, day):
            print(f"Congrats, {year}/{month}/{day} is a valid date!")
        else:
            print("Sorry, try again...")
    except ValueError:
        print("Please, enter a valid integer, on three arguments.")
