
from app.models.person import BasePerson
from app.core.descriptors import (
    NameValidator,
    EmailValidator,
    AgeValidator
)


class Student(BasePerson):

    name = NameValidator()
    email = EmailValidator()
    age = AgeValidator()

    def __init__(self, student_id, name, age, email, department):
        super().__init__(student_id, name, age, email)
        self.student_id = student_id
        self.department = department

    def display_details(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Department:", self.department)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department
        }

class StudentIterator:
    def __init__(self, students):
        self.students = students
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.students):
            raise StopIteration

        student = self.students[self.index]
        self.index += 1
        return student
