
class Enrollment:
    def __init__(self, enrollment_id, student, course):
        self.enrollment_id = enrollment_id
        self.student_id = (
            student.student_id if hasattr(student, "student_id") else student
        )
        self.course_code = (
            course.course_code if hasattr(course, "course_code") else course
        )

    def to_dict(self):
        return {
            "enrollment_id": self.enrollment_id,
            "student_id": self.student_id,
            "course_code": self.course_code
        }
