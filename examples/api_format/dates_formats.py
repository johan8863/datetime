import datetime as dt

todays_date = dt.datetime.today()
todays_date_microseconds_zero = todays_date.replace(microsecond=0)

if __name__ == "__main__":
    print(f"Today's date object is: {todays_date}")
    print(f"Today's date iso format is: {todays_date.isoformat()}")
    print(f"Today's date iso format with microsecond=0 is: {todays_date_microseconds_zero.isoformat()}")
    print(f"Today's date human readable is: {todays_date.strftime("%B %w, %Y")}")
