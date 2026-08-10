#cases of global and local variables: Scope of the variables

#1st case:
'''a=4
def check1():
    print("Inside value is ", a)
check1()
print("Outside value is ", a)

    
#2ndcase:
a=2
def check():
    a=5
    a=a**2
    print("Indside value is", a)
check()
print("Outside value is", a)

#Third case:
a=6
def check():
    a=8
    print("Inside value is", a)
    a=10
    print("updated value is", a)
    b=10 #local variable
    b=b+a
    print("Inside value is", b)
check()
print("a value is",a)
print("b value is",b)'''


#4th Case:
'''a=6
def check():
    global a,b
    print("Inside value is",a)
    a=10
    print("updated value is",a)
    b=10 
    b=b+a
    print("Inside value is",b)
check()
print("a value is",a)
print("b value is",b)'''


#Attendance Tracker:
def attendance_tracker():
    num_students = int(input("Enter the number of students: "))
    attendance = {}
    for i in range(num_students):
        student_name = input(f"Enter the name of student {i + 1}: ")
        status = input(f"Is {student_name} present or absent? (P/A): ").strip().upper()
        if status == 'P':
            attendance[student_name] = "Present"
        elif status == 'A':
            attendance[student_name] = "Absent"
        else:
            print("Invalid input. Please enter 'P' for present or 'A' for absent.")
            return
    print("\nAttendance Record:")
    for student, status in attendance.items():
        print(f"{student}: {status}")
    total_students = len(attendance)
    present_students = list(attendance.values()).count("Present")
    absent_students = total_students - present_students
    print(f"\nTotal Students: {total_students}")
    print(f"Present Students: {present_students}")
    print(f"Absent Students: {absent_students}")
attendance_tracker()
