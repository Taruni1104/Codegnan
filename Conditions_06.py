'''number of conditions: 6'''
'''list of conditions: 1. if, 2. if-else, 3. if-elif-else, 4. nested if, 5. nested if-else, 6. nested if-elif-else'''

'''1. IF: The if statement is used to execute a block of code if a specified condition is true. Syntax: if condition: # code to be executed'''
'''example using assignment operator:'''
#IF STATEMENT using assignmaent operators

'''a=10
b=5
if a<b:
    print("True")'''

'''
a=10
b=5
if a>b:
    print("True")'''

'''a=10
b=20
if a<=b:
    print("True")'''

'''a=10
b=20
if a>=b:
    print("True")'''

'''a=10
b=10
if a==b:
    print("True")'''

'''a=10
b=5
if a!=b:
    print("True")'''

'''a=int(input())
b=int(input())
if a<b:
    print("True")'''

'''
a=input()
b=input()
if a==b:
    print("True")'''


#IF STATEMENT using logical operators

'''a=10
b=20
if a<b and b>a:
    print("True")'''

'''a=10
b=20
if a<=b and b>=a:
    print("True")'''

'''a=10
b=20
if a!=b and b==a:
    print("True")'''

'''a=10
b=20
if a<b or a>b:
    print("True")'''

'''a=10
b=20
if a<=b or a>=b:
    print("True")'''

'''a=10
b=20
if a!=b or b==a:
    print("True")'''


'''a=10
b=20
if not a<b and b>a:
    print("True")'''

'''a=10
b=20
if not a<=b and b>=a:
    print("True")'''

'''a=10
b=20
if not a<b or a>b:
    print("True")'''

'''a="Taruni"
b="Taruni"
if a==b or a!=b:
    print("True")'''

'''a=10.90
b=20.80
if a<b or a>b:
    print("True")'''

#Identify Operators:
'''a=10
b=20
if a<=b is b>=a:
    print("True")'''

'''a=10
b=20
if a<=b is not a>=b:
    print("True")'''

#String:
'''a="Taruni"
b="Taruni"
if a==b is b==a:
    print("True")'''

'''a="Taruni"
b="Taruni"
if not a==b or b==a:
    print("True")'''

#complex:
'''a=10+9j
b=20+2j
if a<b or a>b:
    print("True")'''

#Float:
'''a=10.90
b=20.80
if a<b or a>b:
    print("True")'''


#Membership Operator:
'''a=2,3,4,5,6,7,8,9
b= int(input("Enter a value:"))
if b in a:
    print("True")'''

'''a="Taruni", "Sudha", "Adari"
b= input("Enter a name:")
if b not in a:
    print("True")'''

'''a=3+4j, 4+5j, 6+7j
b=complex(input("Enter a value:"))
if b in a:
    print("True")'''

'''a=2.3, 4.5, 6.7, 8.9
b= float(input("Enter a value"))
if b in a:
    print("True")'''

'''
number = 15
if number > 0:
    # This block runs if the condition is True
    print("The number is Positive")
else:
    print("The number is Negative")
'''

'''
marks = 42
if marks >= 35:
    print("Result : Pass")
else:
    print("Result : Fail")
'''

'''
number = 18
if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
'''

'''
age = 20
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")
'''

'''
num1 = 25
num2 = 30
if num1 > num2:
    print("num1 is Greater")
else:
    print("num2 is Greater")
'''

'''
password = "python"
if password == "python":
    print("Login Successful")
else:
    print("Wrong Password")
'''

'''
fruits = ["Apple", "Banana", "Mango"]
if "Mango" in fruits:
    print("Mango is Available")
else:
    print("Mango is Not Available")
'''

'''    
colors = ["Red", "Blue", "Green"]
if "Yellow" not in colors:
    print("Yellow is Not Present")
else:
    print("Yellow is Present")
'''

'''
value = None
if value is None:
    print("Value is None")
else:
    print("Value is Not None")
'''

'''
name = "Rahul"
if name is not None:
    print("Name is Available")
else:
    print("Name is Missing")
'''

'''
age = 22
citizen = True
if age >= 18 and citizen:
    print("Eligible to Vote")
else:
    print("Not Eligible")
'''

'''
day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Holiday")
else:
    print("Working Day")
'''

'''
rain = False
if not rain:
    print("Go Outside")
else:
    print("Stay Inside")
'''


#nested if-else statements, elif, multiple if
#ELIF CONDITION:

'''a=4
b=5
if a<b:
    print("less")
elif b>a:
    print("greater")'''


'''a=4
b=5
if a<=b:
    print("less")
elif b>=a:
    print("greater")'''

'''a=4
b=5
if a!=b:
    print("less")
elif b==a:
    print("greater")'''


'''
a=5
b=10
if a>b or a<b:
    print("true")
elif a>=b and b<=a:
    print("True")
elif not a==b:
    print("True")
else:
    print("False")'''

'''
a=5
b=10
if a<b:
    print("less")
if b>=a:
    print("Greater")
if a!=b:
    print("True")
if a==b:
    print("true")'''

'''
students = ["Taruni", "Sudha", "Kala"]
student = input("Enter student name: ")
marks = int(input("Enter marks: "))
if student == "Taruni" and marks >= 40:
    print("Pass")
elif student == "Sudha" and marks >= 40:
    print("Pass")
elif student == "Kala" and marks >= 40:
    print("Pass")
else:
    print("Enter correct value or Student Failed")'''

'''
students = ["Taruni", "Sudha", "Kala"]
student = input("Enter student name: ")
marks = int(input("Enter marks: "))
if student == "Taruni" and marks >= 40:
    print("Pass")
if student == "Sudha" and marks >= 40:
    print("Pass")
if student == "Kala" and marks >= 40:
    print("Pass")
else:
    print("Enter correct value or Student Failed")'''

'''
students = ["Taruni", "Sudha", "Kala"]
student = input("Enter student name: ")
if student == "Taruni" or student == "Sudha":
    print("Hello")
if student == "Sudha" or student == "Kala":
    print("Hey")
if not student != "Taruni":
    print("Taruni")
if student in students:
    print("Student")
if student not in students:
    print("Student not present")
else:
    print("Enter correct value or Student Failed")'''

'''
students = [1, 2,3,4]
student = int(input("Enter student name: "))
if student is 4:
    print("Sudent no 1")
if student is not 1:
    print("Rest")'''

'''
students = ["Taruni", "Sudha", "Kala"]
student = input("Enter student name: ")
marks = int(input("Enter marks: "))
if student == students:
    print("Student")
    if marks>=40:
        print("Pass")
    else:
        print("Fail")
elif student != students:
    print("Not a student")'''


'''
students = ["Taruni", "Sudha", "Kala"]
student = input("Enter student name: ")
if student in students:    
    print("Student")
    marks = int(input("Enter marks: "))
    if marks>90 and marks>=100:
        print("Just Pass")
    elif marks>80 and marks>=90:
        print("A grade")
    elif marks>90 and marks>=70:
        print("B Grade")
    elif marks>70 and marks>=60:
        print("C Grade")
    elif marks>50 and marks>=40:
        print("D Grade")
    else:
        print("Fail")
elif student != students:
    print("Not a student")'''


        
      












