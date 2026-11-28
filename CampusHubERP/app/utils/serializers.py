import json
from pathlib import Path
from app.database import repository

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def save_json(filename, records):
    data = [
        record.to_dict() if hasattr(record, "to_dict") else record
        for record in records
    ]

    with open(DATA_DIR / filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_json(filename):
    path = DATA_DIR / filename
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_students_json():
    save_json("students.json", repository.get_all("student"))


def load_students_json():
    return load_json("students.json")


def save_courses_json():
    save_json("courses.json", repository.get_all("course"))


def load_courses_json():
    return load_json("courses.json")


def export_data():
    save_json("students.json", repository.get_all("student"))
    save_json("faculty.json", repository.get_all("faculty"))
    save_json("courses.json", repository.get_all("course"))
    save_json("enrollments.json", repository.get_all("enrollment"))
    print("All data exported successfully.")


def import_data():
    files = [
        ("students.json", "student"),
        ("faculty.json", "faculty"),
        ("courses.json", "course"),
        ("enrollments.json", "enrollment")
    ]

    for filename, entity in files:
        for record in load_json(filename):
            repository.upsert(entity, record)

    print("All data imported successfully.")