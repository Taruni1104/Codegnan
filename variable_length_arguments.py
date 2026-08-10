
#variable length function
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7,8)
b=[4,5,6,7,8]
check(*b)
c={5,6,7,8,9,10}
check(*c)
d={"name":"Taruni", "age":22, "place":"Tuni"}
check(*d)'''


'''def check(*a):
    d=1
    print(a)
    print(type(a))
    for i in a:
        d=d+i
        print(d)            
check()
check(2,3,4,5,6,7,8)
check(2,3,4,5.5,6.6,7.7)
check(4,5,6,7.7,8.8,"Hey")'''


'''def check(*a):
    d=1
    print(a)
    print(type(a))
    for i in a:
      if type(i) in (int,float):
        d=d+i
        print(d)            
check()
check(2,3,4,5,6,7,8)
check(2,3,4,5.5,6.6,7.7)
check(4,5,6,7.7,8.8,"Hey")'''



#**(kwargs):
'''def check(**a):
    print(a)
    print(type(a))
check()
details={"name":["Taruni", "Sudha", "Jai"], "age":[22, 42, 18], "Place":["Tuni", "vja", "hyd"]}
check(**details)'''


'''def check(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i, a[i])
    for i in a.items():
        print(i)
check()
details={"name":["Taruni", "Sudha", "Jai"], "age":[22, 42, 18], "Place":["Tuni", "vja", "hyd"]}
check(**details)'''


#both * and ** usage:
'''def final(*a, **b):
    d=2
    print(a)
    print(type(a))
    print(b)
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is ",i)
        print("value is ",j)
final()
data=(2,3,4,5.5,6.6,7.7,8.8)
final(*data)
details={"year":[2024,2025,2026], "month": ["june", "july", "aug"]}
final(**details)
final(*data,**details)'''


#Railway ticket:

'''def rail(gender, age):
    ticket_price = 1000
    if gender.lower() == "male":
        if age >=60:
            price = ticket_price * 70 / 100   # 30% discount
        else:
            price = ticket_price
    elif gender.lower() == "female":
        if age > 60:
            price = ticket_price * 50 / 100   # 50% discount
        else:
            price = ticket_price * 70 / 100   # 30% discount
    else:
        print("Invalid gender")
        return
    print("Price is:", price)
gender = input("Enter gender of the passenger: ")
age = int(input("Enter age of the passenger: "))
rail(gender, age)'''



def rail():
    ticket=1000
    gender=input("enter the gender").title()
    age=int(input("enter the age"))
    if gender=="Male":
        if age>=60:
           print("Senior citizen")
           price=ticket-30/100*ticket
           print("Price is ",price)
        else:
            print("Normal citizen")
            print("Price is ", price)
    elif gender=="Female":
        if age>=60:
            print("Senior citizen")
            price=ticket-50/100*ticket
            print("price is",price)
        else:
            print("Normal citizen")
            price=ticket-30/100*ticket
            print("price is ",price)
rail()


