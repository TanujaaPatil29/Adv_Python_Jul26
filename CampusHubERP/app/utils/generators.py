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

def student_report():
    from app.services.student_service import students
    for student in students:
        yield student.to_dict()


def faculty_report():
    from app.services.faculty_service import faculty_members
    for faculty in faculty_members:
        yield faculty.to_dict()


def course_report():
    from app.services.course_service import courses
    for course in courses:
        yield course.to_dict()