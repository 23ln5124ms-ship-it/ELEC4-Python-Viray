# Name: Mariel Viray
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 5, 2026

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

def display_students():
    if len(students) == 0:
        print("No students yet.")
        return
    print("\n--- Student List ---")
    for s in students:
        print("ID:", s[0], "| Name:", s[1], "| Section:", s[2], "| Average:", s[3])

def search_student():
    student_id = input("Enter student ID to search: ")
    for s in students:
        if s[0].lower() == student_id.strip().lower():
            print("Found:", s[1], "|", s[2], "| Average:", s[3])
            return
    print("No student with that ID.")

def update_student():
    student_id = input("Enter student ID to update: ")
    for s in students:
        if s[0].lower() == student_id.strip().lower():
            s[1] = input("New full name: ")
            s[2] = input("New course/section: ")
            try:
                s[3] = str(float(input("New general average: ")))
            except ValueError:
                print("Error: the average must be a number. Nothing was changed.")
                return
            save_students()
            print("Student updated.")
            return
    print("No student with that ID.")

def main():
    load_students()
    while True:
        print("\n=== Student File System ===")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1 to 5.")

main()