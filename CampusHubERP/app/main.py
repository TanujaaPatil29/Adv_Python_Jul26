
import asyncio

from app.database.db import init_db
from app.database import repository

from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course
from app.models.enrollment import Enrollment

from app.services.student_service import add_student
from app.services.faculty_service import add_faculty
from app.services.course_service import add_course
from app.services.enrollment_service import add_enrollment

from app.services.async_service import (
    load_all_data,
    generate_all_reports
)

from app.services.analytics_service import calculate_analytics


async def main():

    init_db()

    student = Student(
        "ST001", "Tanuja Patil", 20,
        "tanuja@gmail.com", "Computer Science"
    )

    faculty = Faculty(
        "FC001", "Rahul Sharma", 35,
        "rahul@gmail.com", "Computer Science"
    )

    course = Course("CS101", "Python Programming", 4)

    if not repository.get_record("student", "ST001"):
        add_student(student)

    if not repository.get_record("faculty", "FC001"):
        add_faculty(faculty)

    if not repository.get_record("course", "CS101"):
        add_course(course)

    enrollment = Enrollment("EN001", student, course)

    if not repository.get_record("enrollment", "EN001"):
        add_enrollment(enrollment)

    print("\nLoading all data...")
    data = await load_all_data()

    print("\nData loaded successfully.")

    print("\nGenerating asynchronous reports...")
    await generate_all_reports()

    print("\nCalculating analytics...")
    calculate_analytics()


if __name__ == "__main__":
    asyncio.run(main())
