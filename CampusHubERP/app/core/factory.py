from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course


class ModelFactory:

    @staticmethod
    def create_model(model_type, **data):
        if model_type == "student":
            return Student(**data)

        elif model_type == "faculty":
            return Faculty(**data)

        elif model_type == "course":
            return Course(**data)

        else:
            raise ValueError("Invalid model type")