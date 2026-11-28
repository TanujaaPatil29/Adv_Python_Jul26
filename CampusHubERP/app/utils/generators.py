def id_generator(prefix):
    count = 0

    def generate():
        nonlocal count
        count += 1
        return f"{prefix}{count:03d}"

    return generate


student_id = id_generator("ST")
faculty_id = id_generator("FC")
course_id = id_generator("CS")

from app.services.student_service import list_students
from app.services.faculty_service import list_faculty
from app.services.course_service import list_courses


def student_report():
    for student in list_students():
        yield student


def faculty_report():
    for faculty in list_faculty():
        yield faculty


def course_report():
    for course in list_courses():
        yield course