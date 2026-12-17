import datetime as dt

MONTHS = [
    "enero",
    "febrero",
    "marzo",
    "abril",
    "mayo",
    "junio",
    "julio",
    "agosto",
    "septiembre",
    "octubre",
    "noviembre",
    "diciembre",
]

todays_date = dt.datetime.today()
todays_date_microseconds_zero = todays_date.replace(microsecond=0)
current_month = MONTHS[todays_date.month - 1]

if __name__ == "__main__":
    print(f"Today's date object is: {todays_date}")
    print(f"Today's date iso format is: {todays_date.isoformat()}")
    print(f"Today's date iso format with microsecond=0 is: {todays_date_microseconds_zero.isoformat()}")
    print(f"Today's date human readable is: {todays_date.day} de {current_month} de {todays_date.year}, {todays_date.strftime('%H:%M')}")
    print(f"Today's date just date is: {todays_date.strftime('%d/%m/%Y')}")
