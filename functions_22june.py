#print addition of two numbers
"""
def fun(x,y):
    print(x+y)

print(fun(100,200)) 


def welcome(username):
     print("hii welcome to codegnan")
     print(f"Hello {username}")
welcome("charan")   """

"""
def details(Name, Age, Marks):
    print(f"Name: {Name}\nAge: {Age}\nMarks: {Marks}")
details("Taruni", 22, 75)    
#using keywords u can declare the variables in any order
details(Age=22, Marks=70, Name="Taruni")

"""

"""
def cal(*values):
    count = 0
    print(sum(values))
    print(*values)

cal(30,40,50,60)
"""

def order (table, *items, **extras):
    print(table)
    print(*items)
    print(**extras)

order(1, "biryani", "motton shorba", "loose prawns")    
order( topings= "cheese", drinks= "Diet coke", drinks_count=2, snacks= "Chicken hot and spice leg piece", table=2)
