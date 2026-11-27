from app.utils.decorators import log_decorator, time_decorator

enrollments = []

@log_decorator
@time_decorator
def add_enrollment(enrollment):
    enrollments.append(enrollment)
    print("Enrollment added successfully")

def list_enrollments():
    return enrollments