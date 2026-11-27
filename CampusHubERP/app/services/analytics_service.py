from multiprocessing import Pool
from app.services.student_service import students
from app.services.faculty_service import faculty_members
from app.services.course_service import courses
from app.services.enrollment_service import enrollments


def count_records(records):
    return len(records)


def calculate_analytics():
    data = [
        students,
        faculty_members,
        courses,
        enrollments
    ]

    with Pool(processes=4) as pool:
        results = pool.map(count_records, data)

    print("Total Students:", results[0])
    print("Total Faculty:", results[1])
    print("Total Courses:", results[2])
    print("Total Enrollments:", results[3])