import asyncio

from app.services.student_service import list_students
from app.services.faculty_service import list_faculty
from app.services.course_service import list_courses
from app.services.enrollment_service import list_enrollments

from app.utils.file_manager import ReportWriter
from app.utils.generators import (
    student_report, faculty_report, course_report
)


async def load_students():
    await asyncio.sleep(1)
    return list_students()


async def load_faculty():
    await asyncio.sleep(1)
    return list_faculty()


async def load_courses():
    await asyncio.sleep(1)
    return list_courses()


async def load_enrollments():
    await asyncio.sleep(1)
    return list_enrollments()


async def load_all_data():
    return await asyncio.gather(
        load_students(),
        load_faculty(),
        load_courses(),
        load_enrollments()
    )


def write_report(filename, records):
    with ReportWriter(filename) as report:
        for record in records:
            report.write(record)


async def generate_student_report():
    await asyncio.to_thread(
        write_report, "reports/students.txt", student_report()
    )
    print("Student Report Completed")


async def generate_faculty_report():
    await asyncio.to_thread(
        write_report, "reports/faculty.txt", faculty_report()
    )
    print("Faculty Report Completed")


async def generate_course_report():
    await asyncio.to_thread(
        write_report, "reports/courses.txt", course_report()
    )
    print("Course Report Completed")


async def generate_all_reports():
    await asyncio.gather(
        generate_student_report(),
        generate_faculty_report(),
        generate_course_report()
    )
    print("All Reports Generated Successfully.")