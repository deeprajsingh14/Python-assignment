# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:

# Add a new student and grade.

students= {}

name = input("Enter student name- ")
grade = input("Enter your grade- ")

students[name] = grade
print(f"{name} is added with grade {grade}")

print(students)


# # # Update an existing student’s grade.



student = {
    "Deep": "C",
    "Rica": "D"
}

name = input("Which student you want to update- ")

if name in student:
    grade = input("enter grade whcih needs to be updated- ")

    student[name] = grade
    print(f"{name}'s grade has now updated to {grade}")

else:
    print("student not found")


# Print all student grades.


students = {
    "Rahul": "A",
    "Anita": "B",
    "Suresh": "A+",
    "Priya": "B+"
}

print("1. Print all student grades")

choice = input("Enter your choice: ")

if choice == "1":
    if len(students) > 0:
        print("\nStudent Grades:")
        for name, grade in students.items():
            print(name, ":", grade)
    else:
        print("No student data available.")
else:
    print("Invalid choice.")


