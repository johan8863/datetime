"""Supported datetime operations"""
import datetime as dt

datetime1 = dt.datetime(1963, 12, 14, 7, 17)
datetime2 = dt.datetime(1935, 9, 18, 7, 17)
timedelta1 = dt.timedelta(days=1)

# Addition - Substraction

# A datetime object can be set an addition from 
# another datetime object and a timedelta duration time
datetime1 = datetime2 + timedelta1

# A datetime object can be set a substraction from 
# another datetime object and a timedelta duration time
datetime2 = datetime2 - timedelta1

# A timedelta duration time can be set the diffenrece from two datetime objects
timedelta2 = datetime1 - datetime2

# Note: addition of two datetime objects raises a TypeError exception

# Equality
eq1 = datetime1 == datetime2
eq2 = datetime2 != datetime1

# Order
cm1 = datetime1 > datetime2
cm2 = datetime2 < datetime1
cm3 = datetime1 >= datetime2
cm4 = datetime2 <= datetime1
