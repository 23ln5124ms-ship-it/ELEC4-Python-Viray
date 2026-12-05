# Name: Mariel Viray
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 5,2026

FILENAME = "students.txt"
students = []

def load_students():
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    students.append(parts)
    except FileNotFoundError:
        pass  # no file yet, so we start with an empty list

def save_students():
    with open(FILENAME, "w") as file:
        for student in students:
            file.write(",".join(student) + "\n")

def add_student():
    student_id = input("Student ID: ")
    name = input("Full name: ")
    section = input("Course/Section: ")
    try:
        average = float(input("General average: "))
    except ValueError:
        print("Error: the average must be a number.")
        return
    students.append([student_id, name, section, str(average)])
    save_students()
    print("Student saved.")

load_students()
add_student()