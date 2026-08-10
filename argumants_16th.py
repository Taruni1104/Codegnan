#Positional arguments and keywords:
'''def details(id, name, mailid):
    id =10
    name="Taruni"
    mailid="t@gmail.com"
    print(id,name,mailid)
details(id="id", name="name", mailid="mailid")'''    


'''def details(id, name, mailid):
    print(id,name,mailid)
details(id="id", name="name", mailid="mailid")
details(id="10", name="Taruni", mailid="t@gmail.com")
details(id="20", name="Sudha", mailid="s@gmail.com")'''


#Keyword with arguments is mandatory given in any order to print the keywords in an order, only keywords given will not be printed in an order related to positional arguments.  
'''def details(id, name, mailid):
    print(id,name,mailid)
details(id="id", name="name", mailid="mailid")
details(id="10", name="Taruni", mailid="t@gmail.com")
details(id="20", name="Sudha", mailid="s@gmail.com")
details("Sudha","s@gmail.com",20)
details(name="Sudha", id="20", mailid="s@gmail.com")'''



#Default Arguments
'''def grocery(item,price):
    print("Item is %s" %item)
    print("Price is %.2f" %price)
grocery("sugar", 100)'''    


'''def grocery(item="Rice",price=1500):
    print("Item is %s" %item)
    print("Price is %.2f" %price)
grocery()'''


'''def grocery(item,price=500):
    print("Item is %s" %item)
    print("Price is %.2f" %price)
grocery("Honey")'''



'''def grocery(item="Ghee",price):  #raises error i.e non default argumets(arguments without keywords) follows default arguments
    print("Item is %s" %item)
    print("Price is %.2f" %price)
grocery(500)'''



'''def bday(cake_name, price, qty):
        print(cake_name, price, qty)
bday(cake_name="cake_name", price="price", qty="qty")        
bday(cake_name="Red velvet", price=1500, qty="500gms")
bday(cake_name="chocochip", price=1000, qty="500gms")
bday(cake_name="chocolate", price=1200, qty="1kg")
bday(cake_name="Honey Almond", price=2000, qty="500gms")
bday(cake_name="Hazelnut venella", price=2500, qty="500gms")'''


'''def bday(cake_name, price, qty):
    print("cake name is %s" %cake_name)
    print("price of the cake is %i" %price)
    print("Quantity of the cake is %s" %qty)
bday("chocochip", 1200, "500gms")'''    


'''def bday(cake_name, price, qty="500gms"):
    print("cake name is %s" %cake_name)
    print("price of the cake is %i" %price)
    print("Quantity of the cake is %s" %qty)
bday("chocochip", 1200)'''


#* arguments is for unpacking as well as used in strings and integers too:
'''a=[2,3,4,5,6,7,8]
print(a)
print(*a)'''


'''a=[2,3,4,5,6,7,8]
print(*a)
print(a)'''


'''a={2,3,4,5,6,7,8}
print(a)
print(*a)'''


'''#prints keyvalue when *used
a={"name":"Taruni", "id":10}
print(a)
print(*a)'''


'''a,b,c=2,3,4,5,8 #raises error coz the number of integer variables is not equal numbers
print(a)
print(b)
print(c)'''


'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''       


'''#values will be divided
*a,b,c=2,3,4,5,8
print(*a)
print(b)
print(c)'''


'''values will be divided
*a,b,c="codegnan"
print(*a)
print(b)
print(c)'''


