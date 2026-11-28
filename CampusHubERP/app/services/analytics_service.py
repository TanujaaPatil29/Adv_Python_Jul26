from multiprocessing import Pool

from app.services.student_service import list_students
from app.services.faculty_service import list_faculty
from app.services.course_service import list_courses
from app.services.enrollment_service import list_enrollments


def count_records(records):
    return len(records)


def calculate_analytics():
    data = [
        list_students(),
        list_faculty(),
        list_courses(),
        list_enrollments()
    ]

    with Pool(processes=4) as pool:
        results = pool.map(count_records, data)

    print("Total Students:", results[0])
    print("Total Faculty:", results[1])
    print("Total Courses:", results[2])
    print("Total Enrollments:", results[3])