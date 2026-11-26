
from app.core.abc_interfaces import Person


class BasePerson(Person):

    def __init__(self, person_id, name, age, email):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.email = email

    def display_details(self):
        print("ID:", self.person_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)

    def to_dict(self):
        return {
            "person_id": self.person_id,
            "name": self.name,
            "age": self.age,
            "email": self.email
        }
