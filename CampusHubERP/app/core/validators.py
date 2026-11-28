
import re


def validate_name(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Name cannot be empty")
    return value.strip()


def validate_email(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", value
    ):
        raise ValueError("Invalid email")
    return value


def validate_age(value):
    if isinstance(value, bool) or not isinstance(value, int) or not 16 <= value <= 80:
        raise ValueError("Age must be between 16 and 80")
    return value


def validate_student_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"ST\d{3}", value):
        raise ValueError("Invalid Student ID. Example: ST001")
    return value


def validate_faculty_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"FC\d{3}", value):
        raise ValueError("Invalid Faculty ID. Example: FC001")
    return value


def validate_course_code(value):
    if not isinstance(value, str) or not re.fullmatch(r"CS\d{3}", value):
        raise ValueError("Invalid Course Code. Example: CS101")
    return value
