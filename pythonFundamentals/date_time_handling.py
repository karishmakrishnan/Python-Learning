import datetime as d # python builtin module for date and time
from datetime import date

# date -> date, month and year
# time -> hours, minutes, second and micro second
# datetime -> both date and time
# timedelta -> differenece between date/time
# timezone > represent fixed UTC 

today = date.today()
# t = d.date.today()
print(today)
joini_date = date(2022,2,22)
print(joini_date)

month = joini_date.month
year = joini_date.year
day = joini_date.day
print(month,year,day)

execution_time = d.time(9,30,22)
print(execution_time)

date_time = d.datetime(2026,12,24,6,45,1)
print(date_time)

current_time = d.datetime.now()
print(current_time)

# strftime() --> formating the time to string
# 2026-12-24 -->2026/12/24 or as per the need we can convert

formated_date = date_time.strftime("%d-%m-%Y")
print(formated_date)
formated_date_time  = date_time.strftime("%m/%d/%y %H:%S")
print(formated_date_time)

# strptime() converts a string containing a date or timestamp into a datetime object.
# conveting string to datetime

date_str = "2026-12-25"
converted_date = d.datetime.strptime(date_str, "%Y-%m-%d") # should match with the format of the string 
print(converted_date)

date_time = "2026-12-24 06:45:01"
convert_timestamp = d.datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
print(convert_timestamp)

# timedelta
from datetime import datetime

start_time = datetime(2026, 12, 25, 10, 30, 0)

end_time = datetime(2026, 12, 25, 10, 45, 30)

duration = end_time - start_time

print(duration)

print(start_time + d.timedelta(days=8))
print(end_time-d.timedelta(days= 4))


etl_start = datetime(2026, 12, 25, 9, 0, 0)

etl_end = datetime(2026, 12, 25, 11, 30, 0)

duration = etl_end-etl_start
print(duration.total_seconds())
print(etl_end+d.timedelta(days=2))