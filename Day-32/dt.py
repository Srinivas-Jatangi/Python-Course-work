
from datetime import date,time,datetime,timedelta
'''
today = date.today()

print(today)
print(today.day)
print(today.month)
print(today.year)
print(today.weekday())
'''
'''
year,month,day = tuple(map(int,input("Enter the DOB:").split('-')))

#print(date(year,month,day))
'''
'''
print(time(12,6,7))
'''

now = datetime.now()
'''
print(now)
print(now.day)
print(now.month)
print(now.year)
print(now.weekday())
print(now.hour)
print(now.minute)
print(now.second)
'''
'''
print(now.strftime('%d/%m/%y'))
print(now.strftime('%d/%m/%Y'))
print(now.strftime('%H:%M:%S %d/%m/%Y'))
print(now.strftime('%d/%m/%Y %H:%M:%S %p'))
print(now.strftime('%d/%m/%Y %I:%M:%S %p'))
print(now.strftime('%a,%d/%m/%Y %I:%M:%S %p'))
print(now.strftime('%A,%d/%m/%Y %I:%M:%S %p'))
print(now.strftime('%A,%d %b %Y %I:%M:%S %p'))
print(now.strftime('%A,%d %B %Y %I:%M:%S %p'))
'''

today = date.today()

d15 = now +timedelta(minutes=15)
h3 = now + timedelta(hours=3)
o7 = today + timedelta(days=7)

print(d15)
print(h3)
print(o7)