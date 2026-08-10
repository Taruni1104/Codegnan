#Attendance tracker using function:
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

'''Explanation of the code will be:
1. The function `attendance_tracker()` is defined to track the attendance of students.
2. The user is prompted to enter the number of students, which is stored in the variable `num_students`.
3. An empty dictionary `attendance` is created to store the names of students and their attendance status.
4. A for loop iterates over the range of `num_students`, prompting the user to enter each student's name and their attendance status (present or absent).
5. The input for attendance status is stripped of whitespace and converted to uppercase to ensure consistency.
6. Based on the input, the student's name and status are added to the `attendance` dictionary. If the input is invalid, an error message is displayed, and the function returns early.
7. After collecting the attendance data, the function prints the attendance record for each student.
8. The total number of students is calculated using the length of the `attendance` dictionary.
9. The number of present students is calculated by counting the occurrences of "Present" in the values of the `attendance` dictionary.
10. The number of absent students is calculated by subtracting the number of present students from the total number of students.
11. Finally, the function prints the total number of students, the number of present students, and the number of absent students.
'''


