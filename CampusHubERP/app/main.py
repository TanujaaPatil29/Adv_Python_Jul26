
from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course


# Create Student
student1 = Student(
    "ST001",
    "Tanuja Patil",
    20,
    "tanuja@gmail.com",
    "Computer Science"
)

# Create Faculty
faculty1 = Faculty(
    "FC001",
    "Rahul Sharma",
    35,
    "rahul@gmail.com",
    "Computer Science"
)

# Create Course
course1 = Course(
    "CS101",
    "Python Programming",
    4
)


print("\n===== STUDENT DETAILS =====")
student1.display_details()

print("\n===== FACULTY DETAILS =====")
faculty1.display_details()

print("\n===== COURSE DETAILS =====")
course1.display_details()


print("\n===== TIMESTAMPS =====")
print("Student:", Student.created_at)
print("Faculty:", Faculty.created_at)
print("Course:", Course.created_at)
