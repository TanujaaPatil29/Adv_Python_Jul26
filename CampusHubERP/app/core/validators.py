def validate_name(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Name cannot be empty")
    return value.strip()


def validate_email(value):
    if not isinstance(value, str) or "@" not in value:
        raise ValueError("Invalid email")
    return value


def validate_age(value):
    if not isinstance(value, int) or not 16 <= value <= 80:
        raise ValueError("Age must be between 16 and 80")
    return value