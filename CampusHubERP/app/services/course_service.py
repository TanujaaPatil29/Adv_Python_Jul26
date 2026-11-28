
from app.database import repository
from app.core.validators import validate_course_code
from app.utils.logger import log_activity, log_error


def add_course(course):
    try:
        data = course.to_dict()
        course_code = validate_course_code(data["course_code"])

        if repository.get_record("course", course_code):
            raise ValueError("Course code already exists")

        result = repository.add_record("course", data)
        log_activity("Course Added: " + course_code)
        return result

    except Exception as error:
        log_error(str(error))
        raise


def get_course(course_code):
    return repository.get_record("course", course_code)


def remove_course(course_code):
    result = repository.delete_record("course", course_code)
    if result:
        log_activity("Course Deleted: " + course_code)
    return result


def update_course(course_code, **updates):
    if "course_code" in updates:
        validate_course_code(updates["course_code"])

    result = repository.update_record("course", course_code, updates)

    if result:
        log_activity("Course Updated: " + course_code)

    return result


def list_courses():
    return sorted(
        repository.get_all("course"),
        key=lambda c: c["course_name"]
    )


courses = []
