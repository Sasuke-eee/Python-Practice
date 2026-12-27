from datetime import datetime

now = datetime.now()
day=now.day
mon=now.month
year=now.year
hour=now.hour
min=now.minute
sec=now.second
print(now)
print('Day: ',day)
print('Month: ',mon)
print('Year: ',year)
print('Hour: ',hour)
print('Min: ',min)
print('Sec: ',sec)

time_fomrat= now.strftime("%m/%d/%Y, %H:%M:%S")
print(time_fomrat)

today_date= '26 December, 2026 6:12:53 pm'
str_to_time= datetime.strptime(today_date,"%d %B, %Y %I:%M:%S %p")
print("String to Date: ",str_to_time)

now_time= datetime.now()
newyear_time= datetime(year=1970,month=1,day=1)
print(now_time)
print(newyear_time)
print(now_time- newyear_time)


