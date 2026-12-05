# Name: Mariel Viray
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: December 2026


class Student:
    """A student with a private grade."""

    def __init__(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.__grade = grade  # private: two underscores

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        # reject grades outside 0 to 100
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated.")
        else:
            print("Invalid grade. Must be from 0 to 100.")

    def update_info(self, new_name):
        self.name = new_name

    def display(self):
        print("ID:", self.student_id, "\nName:", self.name, "\nGrade:", self.__grade)


class Subject:
    """A subject, like ELEC 4."""

    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print("Subject:", self.code, "\nTitle:", self.title)


class Section:
    """A section that holds one subject and many students."""

    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject  # a Subject object
        self.students = []      # a list of Student objects

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print("\nSection:", self.section_name)
        self.subject.display()
        for student in self.students:
            student.display()


# ----- Demo -----
subject = Subject("ELEC 4", "Python Programming")
section = Section("IV-BSIT B", subject)

student1 = Student("Mariel Viray", "23-LN-5124", 91)
student2 = Student("Margie Viray", "23-LN-1432", 93)
student3 = Student("Mario Viray", "24-LN-9766", 89)

section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

print("===== ORIGINAL RECORDS =====")
section.list_students()

print("\n===== UPDATING STUDENT 1 =====")
student1.update_info("Mariel V. Viray")
student1.set_grade(97)
student1.set_grade(150)  # rejected

print("\n===== UPDATED RECORDS =====")
section.list_students()