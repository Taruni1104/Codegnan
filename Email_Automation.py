#Email Automation
#OTP Authentication
import random
import math
import smtplib #simple mail transfer protocol library
digits="0123456789"
OTP=""
for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+" is your OTP"
msg=otp
s=smtplib.SMTP("smtp.gmail.com",587)#587 is the port number
s.starttls()
s.login("Taruniadari11@gmail.com","slix czjc lhyh oczi")
user="Taruniadari11@gmail.com"
mailid=input("enter the mail which you want to send: ")
s.sendmail(user,mailid,msg)

while True:
    a=input("enter the otp: ")
    if a==OTP:
        print("otp is correct")
    else:
        print("incorrect otp")
