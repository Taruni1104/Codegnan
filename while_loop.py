#While loop
'''a=10
while a>1:
   print(a)
   a=a-1'''

'''a=1
while a<10:
   print(a)
   a=a-1'''

'''a=10
while a>1:
   print(a)
   a-='''

'''a=10
while a>1:
   a=a-1
print(a)'''


'''a=10
while a>=1:
   a=a-1
print(a)'''

'''a=10
while a>=1:
   print(a)
   a-=1'''


'''a=30
while a<40:
   a+=1
   print(a)'''

'''a=30
while a<40:
    print(a)
    a+=1'''

'''a=30
while a<40:
   a+=1
print(a)'''


'''while True:
    Pizza=["BBQ Pizza", "Crispy chicken pizza", "Panner Pizza", "Corn Pizza", "French fries and coke"]
    Pizza=input("Enter type of pizza: ")
    if Pizza=="BBQ Pizza":
       print(f"{Pizza} price is 800rs")
    elif Pizza=="Crispy chicken pizza":
        print(f"{Pizza} price is 600rs")
    elif Pizza=="Panner Pizza":
        print(f"{Pizza} price is 400rs")
    elif Pizza=="Corn Pizza":
        print(f"{Pizza} price is 200rs")
    elif Pizza=="French fries and coke":
        print(f"{Pizza} cost is 150rs")
    else:
        print("Item not available")'''


'''for i in range(10):
    print(i)'''

'''for i in range(0,30,3):
    print(i)'''


'''for i in range(0,50,5):
    print(i)'''

'''for i in range(2,20,2):
    print(i)'''

'''while True:
        marks = int(input("Enter marks: "))
        if marks>91 and marks>=100:
            print("Grade A")
        elif marks>81 and marks>=90:
            print("Grade B")
        elif marks>71 and marks>=80:
            print("Grade C")
        elif marks>50 and marks>=70:
            print("Grade D")
        else:
            print("Fail")'''





'''while True:
        marks = int(input("Enter marks: "))
        if marks in range(91,101):
            print("Grade A")
        elif marks in range(81,91):
            print("Grade B")
        elif marks in range(71,81):
            print("Grade C")
        elif marks in range(61,51):
            print("Grade D")
        else:
            print("Fail")'''



while True:
    user_marks = int(input("Enter marks: "))
    grade_ranges = [
        (range(91, 101), "Grade A"),
        (range(81, 91),  "Grade B"),
        (range(71, 81),  "Grade C"),
        (range(51, 71),  "Grade D"),
        (range(0, 51),   "Fail")
    ]
    for r, grade in grade_ranges:
        for score in r:
            if score == user_marks: 
                print(grade)

    

   
