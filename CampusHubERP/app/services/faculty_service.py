from app.database import repository
from app.core.validators import validate_faculty_id, validate_email
from app.utils.logger import log_activity


def add_faculty(faculty):
    data = faculty.to_dict()
    validate_faculty_id(data["faculty_id"])
    validate_email(data["email"])
    result = repository.add_record("faculty", data)
    log_activity("Faculty Added: " + data["faculty_id"])
    return result


def get_faculty(faculty_id):
    return repository.get_record("faculty", faculty_id)


def remove_faculty(faculty_id):
    result = repository.delete_record("faculty", faculty_id)
    if result:
        log_activity("Faculty Deleted: " + faculty_id)
    return result


def update_faculty(faculty_id, **updates):
    if "email" in updates:
        validate_email(updates["email"])
    result = repository.update_record("faculty", faculty_id, updates)
    if result:
        log_activity("Faculty Updated: " + faculty_id)
    return result


def list_faculty(department=None):
    records = repository.get_all("faculty")
    if department:
        records = list(filter(
            lambda f: f["department"] == department, records
        ))
    return sorted(records, key=lambda f: f["name"])


faculty_members = []