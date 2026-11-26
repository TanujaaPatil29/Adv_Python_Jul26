from app.utils.decorators import log_decorator, time_decorator

students = []


@log_decorator
@time_decorator
def add_student(student):
    students.append(student)
    print("Student added successfully")


@log_decorator
@time_decorator
def remove_student(student_id):
    global students
    students = [s for s in students if s.student_id != student_id]
    print("Student removed")


@log_decorator
@time_decorator
def update_student(student_id, **updates):
    for s in students:
        if s.student_id == student_id:
            for key, value in updates.items():
                setattr(s, key, value)
            print("Student updated")
            return
    print("Student not found")


@log_decorator
@time_decorator
def list_students(department=None):
    records = students

    if department:
        records = list(filter(
            lambda s: s.department == department, records
        ))

    records = sorted(records, key=lambda s: s.name)

    for name in map(lambda s: s.name.upper(), records):
        print(name)

    return records