class Enrollment:
    def __init__(self, enrollment_id, student, course):
        self.enrollment_id = enrollment_id
        self.student = student
        self.course = course

    def to_dict(self):
        return {
            "enrollment_id": self.enrollment_id,
            "student": self.student.student_id,
            "course": self.course.course_code
        }