import csv
import os
from student import Student

BASE_DIR = os.path.dirname(__file__)
FILE_NAME = os.path.join(BASE_DIR, "student_management", "students.csv")

def load_students():
    students = []
    if not os.path.exists(FILE_NAME):
        return students

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) == 4:
                students.append(Student(row[0], int(row[1]), row[2], row[3]))
    return students

def save_students(students):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        for student in students:
            writer.writerow(student.to_list())
