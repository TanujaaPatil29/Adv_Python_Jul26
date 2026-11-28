from sqlalchemy import Column, String, Integer, ForeignKey
from app.database.db import Base


class StudentDB(Base):
    __tablename__ = "students"

    student_id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    email = Column(String)
    department = Column(String)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department
        }


class FacultyDB(Base):
    __tablename__ = "faculty"

    faculty_id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    email = Column(String)
    department = Column(String)

    def to_dict(self):
        return {
            "faculty_id": self.faculty_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department
        }


class CourseDB(Base):
    __tablename__ = "courses"

    course_code = Column(String, primary_key=True)
    course_name = Column(String, nullable=False)
    credits = Column(Integer)

    def to_dict(self):
        return {
            "course_code": self.course_code,
            "course_name": self.course_name,
            "credits": self.credits
        }


class EnrollmentDB(Base):
    __tablename__ = "enrollments"

    enrollment_id = Column(String, primary_key=True)
    student_id = Column(String, ForeignKey("students.student_id"))
    course_code = Column(String, ForeignKey("courses.course_code"))

    def to_dict(self):
        return {
            "enrollment_id": self.enrollment_id,
            "student_id": self.student_id,
            "course_code": self.course_code
        }