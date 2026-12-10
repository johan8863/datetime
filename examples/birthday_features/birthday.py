import datetime as dt

def ask_for_birthday_date():
    try:
        birthday = input("Please enter your birthday date in the format of 'DD/MM/YYYY': ")
        birthday_date = dt.date.strptime(birthday, "%d/%m/%Y")
        today = dt.date.today()

        birthday_already_passed = (today.month, today.day) >= (birthday_date.month, birthday_date.day)
        age = abs(today.year - birthday_date.year)
        age = age if birthday_already_passed else age -1

        print(age)
    except ValueError:
        print("Check the input format to match 'DD/MM/YYYY' please.")

if __name__ == "__main__":
    ask_for_birthday_date()
