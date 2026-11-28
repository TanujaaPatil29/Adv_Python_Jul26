
import re

from app.database import repository
from app.core.validators import validate_student_id, validate_course_code
from app.utils.logger import log_activity, log_error


def add_enrollment(enrollment):
    try:
        data = enrollment.to_dict()

        enrollment_id = data["enrollment_id"]
        student_id = validate_student_id(data["student_id"])
        course_code = validate_course_code(data["course_code"])

        if not isinstance(enrollment_id, str) or not re.fullmatch(
            r"EN\d{3}", enrollment_id
        ):
            raise ValueError("Invalid Enrollment ID. Example: EN001")

        if repository.get_record("enrollment", enrollment_id):
            raise ValueError("Enrollment ID already exists")

        if not repository.get_record("student", student_id):
            raise ValueError("Student not found")

        if not repository.get_record("course", course_code):
            raise ValueError("Course not found")

        result = repository.add_record("enrollment", data)
        log_activity("Enrollment Created: " + enrollment_id)
        return result

    except Exception as error:
        log_error(str(error))
        raise


def enroll_student(enrollment):
    return add_enrollment(enrollment)


def remove_enrollment(enrollment_id):
    return repository.delete_record("enrollment", enrollment_id)


def list_enrollments():
    return repository.get_all("enrollment")


enrollments = []
