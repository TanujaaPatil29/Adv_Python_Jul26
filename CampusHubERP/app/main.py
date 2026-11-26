from app.models.student import Student, StudentIterator
from app.models.faculty import Faculty
from app.models.course import Course

from app.services.student_service import add_student, students
from app.services.faculty_service import add_faculty
from app.services.course_service import add_course

from app.utils.file_manager import generate_reports


student = Student(
    "ST001", "Tanuja Patil", 20,
    "tanuja@gmail.com", "Computer Science"
)

faculty = Faculty(
    "FC001", "Rahul Sharma", 35,
    "rahul@gmail.com", "Computer Science"
)

course = Course("CS101", "Python Programming", 4)

add_student(student)
add_faculty(faculty)
add_course(course)

print("\nStudents using custom iterator:")
for item in StudentIterator(students):
    item.display_details()

generate_reports()