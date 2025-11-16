from datetime import datetime, date
now = datetime.now()

print("Date & Time: ",now)
print("Date : ",now.date)
print("Year : ",now.year)
print("Month : ",now.month)
print("Day : ",now.day)
print("Hour : ",now.hour)
print("Minutes: ",now.minute)

print(date.today()) #just give date

myday= date(2025,12,25)
print(f"Specified date : ,{myday}")
print("Default date and time: ",now)
print(f"Format: {now.strftime("%d-%m-%Y %H:%M:%S")}")
#strftime this function format string and convert it from date to string


##How to convert string to date again
##Using Parse : strptime function

date_str= "2025-05-03"
date_ob=datetime.strptime(date_str,"%Y-%m-%d")
print(date_ob)