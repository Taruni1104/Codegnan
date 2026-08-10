#Directories and built-in functions:
'''print(dir("__builtins__"))'''

#fromkeys():
'''a="codegnan"
print(a)
print(list(a))
print(tuple(a))
print(set(a))'''


#print(dict(a))
'''b=dict.fromkeys(a)
print(b)
c=dict.fromkeys(a,"Taruni")
print(c)
c["d"]="python"
print(c)'''


#eval():
#Takes only integer value according to conversion:
'''while True:
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)'''
    
#Takes only float value according to conversion:
'''while True:
    a=float(input("a value"))
    b=float(input("b value"))
    print(a+b)'''

#Takes value  and behaves according to conversion rules:
'''while True:
    a=str(input("a value"))
    b=str(input("b value"))
    print(a+b)'''


#eval behaviour- takes any type of data and behaves by expression:
'''a=eval(input("a value"))
b=eval(input("b value"))
print(a+b)'''


#zip()- we can combine multiple collections into one collection:
'''a=[10,20,30,40,50,60]
name=["Taruni", "Sudha", "Kala", "jai", "samee", "bittu"]
print(a+names)#error
c=list(zip(a, name))
print(c)
c=tuple(zip(a, name))
print(c)
c=set(zip(a, name))
print(c)
c=dict(zip(a, name))
print(c)'''


#enumerate()- we can give counter to the collection:
names=["nikitha", "taruni", "siri", "kalyani", "prameela"]
'''for i in range(len(names)):
    print(i, names[i])'''
'''b=list(enumerate(names))
print(b)
b=set(enumerate(names))
print(b)
b=dict(enumerate(names))
print(b)'''


#ASCII:
#chr()- only numbers
#ord()- only string

'''print(chr(65))
print(chr(78))
print(ord("T"))
print(ord("a"))
print(ord("t"))'''

'''print(ord("a"))
print(ord("z"))
print(ord("A"))
print(ord("Z"))
97
122
65
90'''

'''for i in range(97,123):
    print(chr(i), end=" ")
print()
for i in range(65,91):
    print(chr(i), end=" ")'''


'''name = input("Enter your name: ")
for char in name:
    print(f"{char}: {ord(char)}")'''


'''name = input("Enter your name: ")
for i in name:
    print(i,":", ord(i))'''


#BMI:
weight=float(input("Enter weight"))
height=float(input("Enter height in meters"))
BMI=weight/(height**2)
print(f"you BMI is {BMI}")
if BMI<18.5:
    print("You are underweight")
elif BMI>=18.5 and BMI<=24.5:
    print("You are in healthy weight")
elif BMI>=25 and BMI<=29.5:
    print("you are in over weight")
else:
    print("you have obesity")






    





