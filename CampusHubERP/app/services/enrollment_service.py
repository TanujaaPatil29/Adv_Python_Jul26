from app.database import repository
from app.utils.logger import log_activity


def add_enrollment(enrollment):
    data = enrollment.to_dict()

    if not repository.get_record("student", data["student_id"]):
        raise ValueError("Student not found")

    if not repository.get_record("course", data["course_code"]):
        raise ValueError("Course not found")

    result = repository.add_record("enrollment", data)
    log_activity("Enrollment Created: " + data["enrollment_id"])
    return result


def enroll_student(enrollment):
    return add_enrollment(enrollment)


def remove_enrollment(enrollment_id):
    return repository.delete_record("enrollment", enrollment_id)


def list_enrollments():
    return repository.get_all("enrollment")


enrollments = []