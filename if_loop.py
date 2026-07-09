""" age=int(input())
card=input().lower()
if age>18 and card=="yes":
  print("eligible")
else:
   print("not eligible") 
   


u="Taruni"
p=12
print("Enter username")
username=input()
print("enter password")
password=int(input())

if u==username and p==password:
        print("Login successful")
else:
        print("Invalid username or password")



a=["a","b","c","d"]
user=input().lower()
if user in a:
    print("present")
else:
    print("not present")



food=["biryani","pizza","burger","fried rice"]
user=input("Enter the food item you want to check: ").lower()
if user in food:
    print("Item is available, please order")
else:
    print("OOPS, Item is not available")
   

a, b, c= map(int, input("Enter the numbers:").split())
if a>b and a>c:
    print("a is greatest")
elif b>a and b>c:
    print("b is greatest")  
else:
    print("c is greatest")     

 

a, b, c= map(int, input("Enter the numbers:").split())
print(f"{max(a,b,c)} is greatest")


a=int(input("Enter the number:"))

if a%3==0 and a%5==0:
    print("Fizz Buzz")
elif a%3==0:
    print("Fizz")
elif a%5==0:
    print("Buzz")
else:
    print("Not divisible by 3 or 5")


""" 

name=input("Enter name:").lower()
marks=int(input("Enter marks:"))
Fee=50000
if marks>=90:
    Grade="A"
    Fee=0/100*50000
elif marks>=80:
    Grade="B"
    Fee=20/100*50000
elif marks>=70:
    Grade="C"
    Fee=15/100*50000
elif marks>=60:
    Grade="D"
    Fee=10/100*50000
     
print(f"Name: {name}\nMarks: {marks}\n Grade: {Grade}\n Fee={Fee}") 




