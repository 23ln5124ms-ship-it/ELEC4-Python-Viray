# Name: Mariel Viray
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 2026


class Person:
    """Parent class with common attributes."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hi, I am " + self.name + " and I am " + str(self.age) + " years old.")


class Student(Person):
    """Child class: adds student ID, course, and a study method."""

    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):  # overrides Person.introduce
        print("Annyeong! I am " + self.name + ", a student taking " + self.course + ".")

    def study(self):  # method only a Student has
        print(self.name + " is studying for the " + self.course + " course.")


class Teacher(Person):
    """Child class: adds employee ID, subject, and a teach method."""

    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self):  # overrides Person.introduce
        print("I am " + self.name + ", a teacher of " + self.subject + ".") 
    def teach(self):  # method only a Teacher has
        print(self.name + " is teaching " + self.subject + " today.")


# ----- Polymorphism demo -----
people = [
    Student("Mariel Viray", 21, "23-LN-5124", "BSIT"),
    Student("Margie Viray", 20, "23-LN-1432", "BTVTED"),
    Teacher("Carl Ferrer", 35, "T-101", "Python Programming"),
]

print("===== INTRODUCTIONS (polymorphism) =====")
for person in people:
    person.introduce()  # each object answers in its own way

print("\n===== STUDENT DETAILS =====")
for person in people:
    if isinstance(person, Student):
        print("Name:", person.name, "\nID:", person.student_id, "\nCourse:", person.course)
        person.study()

print("\n===== TEACHER DETAILS =====")
for person in people:
    if isinstance(person, Teacher):
        print("Name:", person.name, "\nID:", person.employee_id, "\nSubject:", person.subject)
        person.teach()