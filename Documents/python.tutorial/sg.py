#  Student Grades
# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
# Add a new student and grade.
# Update an existing student’s grade.
# Print all student grades.

students = {
    "Deep" : "A",
    "Rich" : "A",
    "Yash" : "A"
} 
print("*Students Grades*")
print("1. Add student and grade")
print("2. Update student's grade")
print("3. Print all students")

choice = input("Enter your choice(1-3):")

if choice == "1":
    name = input("Enter student name:")
    grade = input("Enter student's grade:")

    if name in students:
        print("Student already exists.")
    else:
        students[name] = grade
        print("Student added successfully.")

elif choice == "2":
    name = input("Enter existing student's name:")
    if name in students:
        grade = input("Enter new grade:")
        students[name] = grade
        print("Grade updated successfully.")
    else:
        print("Student not found.")

elif choice =="3":
    if len(students) > 0:
        print("\nStudent grade:")
        for name ,grade in students.items():
            print(name, ":",grade)
    else:
        print("Data not available.")

