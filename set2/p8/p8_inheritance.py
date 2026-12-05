# Name: Mariel Viray
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 5,2026

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hi, I am " + self.name + " and I am " + str(self.age) + " years old.")


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print("I am " + self.name + ", a student taking " + self.course + ".")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print("I am " + self.name + ", and I teach " + self.subject + ".")


people = [
    Person("Mario Viray", 58),
    Student("Mariel Viray", 21, "IV-BSIT-B"),
    Teacher("Gina Viray", 53, "Grade 4"),
]

for person in people:
    person.introduce()