#calendar module:
'''import calendar
year=2026
month=8
print(calendar.month(year,month))'''


#year:
'''import calendar
year=2026
print(calendar.calendar(year))'''


'''import calendar
year=int(input("enter the year"))
print(calendar.calendar(year))'''


'''import calendar
a=int(input("year"))
b=int(input("month"))
print(calendar.month(a,b))'''


#data and time:
'''from datetime import date
a=date.today()
print(a)'''

#To print data and time according to lapi:
'''import datetime
a=datetime.datetime.now()
print(a)'''


#epoch time: Seconds are counted from the year 1970 jan 1st to until now and seconds will be printed.
'''import time
a=time.time()
print(a)
b=time.localtime(a)
print(b)
print(f"Today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"now the time is {b.tm_hour}hr-{b.tm_min}min-{b.tm_sec}sec")
print(f"now the time is {b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''



#TO generate random numbers after every 2sec in the range of 1 to 10:

import time
import random
for i in range(10):
    a=random.randint(90,100)
    print(a)
    time.sleep(2)

    
































