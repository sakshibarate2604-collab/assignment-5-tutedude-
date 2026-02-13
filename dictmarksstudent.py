# Task 1: Dictionary of Student Marks

# Creating dictionary
student_marks = {
    "Riya": 85,
    "Aman": 90,
    "Neha": 78,
    "Rahul": 88,
    "Sneha": 92
}

# Taking student name as input
name = input("Enter the student's name: ")

# Checking and displaying marks
if name in student_marks:
    print(f"{name}'s marks are:", student_marks[name])
else:
    print("Student not found in the record.")
