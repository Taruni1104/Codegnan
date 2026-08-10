#Write a function to calculate 2*x+5 where x is 5:

'''def calci(x):
    print(2*x+5)
calci(5)'''


#runtime:
'''def f():
    x=int(input("value:"))
    print(2*x+5)
f()'''

#syntax of lambda is a=lambda arg:expr:
'''a=lambda x:2*x+5
print(a(5))'''

'''a=int(input())
b=lambda x:2*x+5
print(b(a))'''


'''a=lambda x,y:x*y
print(a(3,5))'''


'''a=int(input("value1: "))
b=int(input("value2: "))
c=lambda a,b:a*b
print(c(a,b))'''


'''#codegnan:
a=input("enter a string: ")
b=lambda a:a.upper()
print(b(a))'''


'''a=input("enter a string: ")
b=lambda a:a.title()
print(b(a))'''


'''a=input("enter your first name")
b=input("enter your last name")
c=lambda a,b:a.capitalize()+b.capitalize()
print(f"your full name is {c(a,b)}")'''



'''fname=input("enter your first name:")
lname=input("enter your last name:")
fullname=lambda fname,lname:(fname+" "+lname).title()
print(f"your full name is {fullname(fname,lname)}")'''



'''fname, lname=[x for x in input("enter the fname and lname").split(",")]
fullname=lambda fullname:(fname+" "+lname).title()
print(f"your full name is {fullname(fullname)}")'''


'''a=[10,30,50,100,127,39,45,67,200]
for i in a:
    if i%2==0:
        print(i)'''



'''a=[10,30,50,100,127,39,45,67,200]
for i in a:
    if i%2==0:
        print(i)'''


#filter:
a=[10,30,50,100,127,39,45,67,200]


































