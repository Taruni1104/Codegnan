#Recursive Function:
'''def cal():
    a=int(input())
    b=int(input())
    print(a+b)
    cal()
cal()'''


'''def fullname():
    fname=input()
    lname=input()
    print((fname+ " "+ lname).title())
fullname()'''


'''def calci(a,b):
    print(a*b)
calci(3,5)'''


'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(add(6,8))'''


'''#Splitbill:
def split():
    members = int(input("Enter no of members: "))
    amount = int(input("Enter total amount: "))
    each = amount / members
    return each
    split()
each_amount = split()
print(f"Each should pay {each_amount}")'''
    
 
'''#Splitbill:
def split():
    members = int(input("Enter no of members: "))
    amount = int(input("Enter total amount: "))
    each = amount // members
    return each
    split()
each_amount = split()
print("Each should pay {}".format(each_amount))'''


'''def split():
    members = int(input("Enter no of members: "))
    amount = int(input("Enter total amount: "))
    print("Each should pay",amount//members)
    split()
split()'''



def calci():
    a=int(input("Enter a value "))
    b=int(input("Enter b value "))
    cal=int(input("Enter 1 for add, 2 for difference, 3 for product "))
    if cal==1:
        add=a+b
        print(f"Addition is {add}")
    elif cal==2:
        diff=a-b
        print("Difference id {}".format(diff))
    else:
        product=a*b
        print(product)
    calci()
calci()
    

