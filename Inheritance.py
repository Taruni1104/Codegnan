#single inheritance:
'''class RBI():
    cash=100000
    def available_cash(cls):
        print("available_cash is",cls.cash)
        #print("available_cash is", RBI.cash)
class SBI(RBI)        :
    pass
class HDFC(RBI):
    cash=50000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        #print("new cash is",cls.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash'''


#Multiple Inheritance:
'''class Father:
    height = 5.2  
    def height(cls):
        return cls.height
class Mother:
    weight = 52
    def weight(cls):
        return cls.weight
class Kid:
    dob = "20/10/2003"
    def dob(cls):
        return cls.dob
class Value(Father, Mother, Kid):
    def display_all(cls):
        print("Height is:", cls.height)
        print("Weight is:", cls.weight)
        print("DOB is:", cls.dob)
val = Value()
print("Height:", val.height())
print("Weight:", val.weight())
print("DOB:", val.dob())'''


'''class Father:
    def height(self):
        print("height is 5.5 inches")
class Mother:
    def weight(self):
          print("weight is 60kgs")
class kid(Father, Mother):
    def dob(self):
        print("just born")
a=Father()
b=Mother()
c=kid()
a.height()
b.weight()
c.dob()'''


#Multi-level inheritance:
'''class Grand_Parent():
    def acres(self):
        print("i have 10 acres")
class parent(Grand_Parent):
    def House(self):
        print("we have House")
class child(parent):
    def ch(self):
        print("FAHHH")
a=child()
a.acres()
a.House()
a.ch()'''
   

#Hierarical inheritance
'''Hierarical inheritance is where one parent class is inherited by multiple child classes'''
'''class employee():
    company="Taruni's"
    def company(cls):
        print("company name:",cls.company)
class Trainee(employee):
    def childs(self):
        print("Trainer teach the code in ",cls.childs)
class developer(employee):
    def childss(self):
        print("Develops the code in ",cls.childss)
a=Trainee()
b=developer()
a.company()
a.childs()
b.childss()
b.company()'''


#Hybrid Inheritance:
'''combining more than one inheritance, ex: multiple and hierarical'''
'''class Person():
    def Details(self):
        print("Nikhita")
class Trainer(Person):
    def Teaching(self):
        print("Trainer teaches the subject")
class Student(Person):
    def study(self):
        print("preparing for exam")
class Program_manager(Student,Trainer):
    def manager(self):
        print("manages the class")
a=Program_manager()
a.Details()
a.Teaching()
a.study()
a.manager()'''



#Super keyword:
'''class parent():
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):
    def __init__(self,name,age):
        self.age=age
        super().__init__(name)
        print("child constructor")
a=child("Taruni", 22)
print(dir(a))
print(a.name)
print(a.age)'''















