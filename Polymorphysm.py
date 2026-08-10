#Type 1:
#operator overloading:
'''a=2;b=4
print(a+b)
print(a.__add__(b))
print(a.__add__(4))
print(b.__sub__(a))
print(a.__sub__(1))
print(b.__sub__(a))
print(a.__mul__(10))
#print(a.__div__(1))#will not work
print(a.__pow__(2))
print(a.__ge__(7))
print(a.__gt__(7))
print(a.__le__(3))
print(a.__eq__(2))
a=[2,3,4,5,6,7];b=[4,5,6,7,8,9]
print(a.__add__(b))
print(a.__getitem__(2))
print(b.__getitem__(4))#index number is mentioned here so the value is the output
a="code";b="gnan"
print(a+b)
print(a.__add__(b))
a="python";b="course"
print(a.__add__(" "+b).title())
print("Taruni".__add__("Adari"))'''


#Type 2:
#operator overriding:
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(5)
y=B(4)
#x=5
#y=4
print(x+y)'''


#Method Overloading:
'''class New():
    def sum(self, a=None, b=None, c=None):
        if a!=None and b!=None and c!=None:
            print("The sum is", a+b+c)
        elif a!=None and b!=None:
            print("The product is", a*b)
        else:
            print("Program ends")
a=New()
a.sum()
a.sum(2,4,6)
a.sum(6,3)'''



#Method Overriding:
'''class Animal():
    def speak(self):
        print("animal can make sounds")
class Dog():
    def speak(self):
        print("dog barks")
a=Animal()
b=Dog()
a.speak()
b.speak()'''


#vehical:
class car():
    def vehical(self):
        print("Thar")
class bike():
    def vehical(self):
        print("Vespa")
a=car()
b=bike()
a.vehical()
b.vehical()





































            
