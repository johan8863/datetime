import datetime as dt


def business_days_count(start_date, end_date):
    try:
        st_date = dt.date.strptime(start_date, "%d/%m/%Y")
        en_date = dt.date.strptime(end_date, "%d/%m/%Y")

        if st_date < en_date:
            pass
        else:
            raise 
    except ValueError:
        print("Please enter a valid format for both dates in the form of DD/MM/YYY.")