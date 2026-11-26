
from app.models.person import BasePerson
from app.core.descriptors import (
    NameValidator,
    EmailValidator,
    AgeValidator
)


class Faculty(BasePerson):

    name = NameValidator()
    email = EmailValidator()
    age = AgeValidator()

    def __init__(self, faculty_id, name, age, email, department):
        super().__init__(faculty_id, name, age, email)
        self.faculty_id = faculty_id
        self.department = department

    def display_details(self):
        print("Faculty ID:", self.faculty_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Department:", self.department)

    def to_dict(self):
        return {
            "faculty_id": self.faculty_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department
        }
