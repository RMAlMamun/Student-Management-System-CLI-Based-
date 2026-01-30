from student import Student
from utils import input_non_empty, input_int
from file_handler import save_students

def add_student(students):
    name = input_non_empty("Enter Student Name: ")
    roll = input_int("Enter Roll Number: ")

    for s in students:
        if s.roll == roll:
            print("Error: Roll number already exists for another student.")
            return

    email = input_non_empty("Enter Email: ")
    department = input_non_empty("Enter Department: ")

    students.append(Student(name, roll, email, department))
    save_students(students)
    print("Student record added successfully!")

def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n===== All Students =====")
    for i, s in enumerate(students, 1):
        print(f"{i}. Name : {s.name}")
        print(f"   Roll : {s.roll}")
        print(f"   Email : {s.email}")
        print(f"   Department : {s.department}\n")
    print("========================")

def search_student(students):
    term = input_non_empty("Enter search term (name/email/roll): ").lower()
    found = False

    for s in students:
        if (term in s.name.lower() or
            term in s.email.lower() or
            term == str(s.roll)):
            print("\nSearch Result:")
            print(f"Name : {s.name}")
            print(f"Roll : {s.roll}")
            print(f"Email : {s.email}")
            print(f"Department : {s.department}")
            found = True

    if not found:
        print("No matching student found.")

def remove_student(students):
    roll = input_int("Enter the roll number of the student to delete: ")

    for s in students:
        if s.roll == roll:
            confirm = input(
                f"Are you sure you want to delete student with roll number {roll}? (y/n): "
            ).lower()
            if confirm == "y":
                students.remove(s)
                save_students(students)
                print("Student record deleted successfully!")
            return

    print("Error: Student with this roll number does not exist.")
