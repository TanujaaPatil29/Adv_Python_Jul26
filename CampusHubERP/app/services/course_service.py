from app.utils.decorators import log_decorator, time_decorator

courses = []


@log_decorator
@time_decorator
def add_course(course):
    courses.append(course)
    print("Course added successfully")


@log_decorator
@time_decorator
def remove_course(course_code):
    global courses
    courses = [
        c for c in courses if c.course_code != course_code
    ]
    print("Course removed")


@log_decorator
@time_decorator
def update_course(course_code, **updates):
    for c in courses:
        if c.course_code == course_code:
            for key, value in updates.items():
                setattr(c, key, value)
            print("Course updated")
            return
    print("Course not found")


@log_decorator
@time_decorator
def list_courses():
    records = sorted(courses, key=lambda c: c.course_name)

    for name in map(lambda c: c.course_name.upper(), records):
        print(name)

    return records