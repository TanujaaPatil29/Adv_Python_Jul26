
from app.database import repository
from app.core.validators import validate_student_id, validate_email
from app.utils.logger import log_activity, log_error


def add_student(student):
    try:
        data = student.to_dict()
        student_id = validate_student_id(data["student_id"])
        validate_email(data["email"])

        if repository.get_record("student", student_id):
            raise ValueError("Student ID already exists")

        result = repository.add_record("student", data)
        log_activity("Student Added: " + student_id)
        return result

    except Exception as error:
        log_error(str(error))
        raise


def get_student(student_id):
    return repository.get_record("student", student_id)


def remove_student(student_id):
    result = repository.delete_record("student", student_id)
    if result:
        log_activity("Student Deleted: " + student_id)
    return result


def update_student(student_id, **updates):
    if "email" in updates:
        validate_email(updates["email"])

    result = repository.update_record("student", student_id, updates)

    if result:
        log_activity("Student Updated: " + student_id)

    return result


def list_students(department=None):
    records = repository.get_all("student")

    if department:
        records = [
            s for s in records
            if s["department"] == department
        ]

    return sorted(records, key=lambda s: s["name"])


students = []
