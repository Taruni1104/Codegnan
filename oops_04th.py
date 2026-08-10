#Oops ------->
'''1. A class contains attributes,variables,methods and functions that can manipulate the data.
2. A class is a blueprint of an object.
3. Methods are functions that can be defined inside the body of the class.
4. An object is an initiation of a class.

Four pillars of Oops --------->

1. Polymorphism --- In polymorphism we have 4 types:-
        1. Operator Overloading
        2.Operator Overriding
        3.Method Overloading
        4.Method Overriding
2. Inheritance --- In Inheritance we have 5 types:-
        1.Single Inheritance
        2.Multiple Inheritance
        3.Mutli level Inheritance
        4.Hybrid Inheritance
        5.Hierarichal Inheritance
3. Encapsulation --- In Encapsulation we have 3 types:-
        1.Public data
        2._Protected data
        3.__private data
4. Abstraction --- In Abstraction we have 2 types:-
        1.Abstract class
        2.Abstract method'''
#syntax
'''class classname():
    #attributes
    name="kalyani"
    age=20
    place="vja"
    def fname(methodname):
        print("Statements.........")
a=classname()
a.fname()'''

#class declaration --- how to declare class
'''class Details():
    name="kalyani"
    age=20
    place="vja"
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.display()'''

#object instantiation ---- Creating instant objects
'''class Details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
a.data("kalyani",20,"vjy")
a.display()
a.data("Nikhita",23,"vjy")
a.display()
b=Details()
b.data("prameela",20,"vjy")
b.display()'''

#object initialization
'''class Details():
    #Creating a Constructor (__init__ , __new__)
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details("kalyani",20,"vjy")
a.display()'''
#Run Time Input - 1st method
'''while True:
    class Details():
        #Creating a Constructor (__init__ , __new__)
        def __init__(self,name,age,place):
            self.name=name
            self.age=age
            self.place=place
        def display(self):
            print(self.name,self.age,self.place)
    a=Details(input("Enter the name"),int(input("Enter the age")),input("Enter the place"))
    a.display()'''
#2nd method
'''while True:
    class Details():
        #Creating a Constructor (__init__ , __new__)
        def __init__(self):
            self.name=input("name")
            self.age=int(input("age"))
            self.place=input("place")
        def display(self):
            print(self.name,self.age,self.place)
    a=Details()
    a.display()'''

#Diff btw _ and __

'''definition ----- when user wants to create a variable with double leading underscore (__)
our python interpreter treats it as a special variable to avoid name conflicts with methods and inner classes. '''

'''class employee():
    def __init__(self):
        self.name="kalyani"
        self._mailid="kalyani@gmail.com"
        self.__salary=1000000#private variable
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee__salary)'''



#3 Employee details:
'''class employee1():
    def __init__(self):
        self.name="kalyani"
        self._mailid="kalyani@gmail.com"
        self.__salary=1000000#private variable
class employee2():
    def __init__(self):
        self.name="nikhita"
        self._mailid="nikki@gmail.com"
        self.__salary=1000000#private variable
class employee3():
    def __init__(self):
        self.name="prameela"
        self._mailid="pramee@gmail.com"
        self.__salary=1000000#private variable
a=employee1()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee1__salary)
b=employee2()
print(dir(a))
print(b.name)
print(b._mailid)
print(b._employee2__salary)
c=employee3()
print(dir(a))
print(c.name)
print(c._mailid)
print(c._employee3__salary)'''































