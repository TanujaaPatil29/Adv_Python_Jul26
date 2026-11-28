from app.database import repository
from app.core.validators import validate_student_id, validate_email
from app.utils.logger import log_activity


def add_student(student):
    data = student.to_dict()
    validate_student_id(data["student_id"])
    validate_email(data["email"])
    result = repository.add_record("student", data)
    log_activity("Student Added: " + data["student_id"])
    return result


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
        records = list(filter(
            lambda s: s["department"] == department, records
        ))
    return sorted(records, key=lambda s: s["name"])


students = []