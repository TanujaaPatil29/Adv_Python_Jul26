from app.database.db import SessionLocal
from app.database.models import (
    StudentDB, FacultyDB, CourseDB, EnrollmentDB
)

MODEL_MAP = {
    "student": (StudentDB, "student_id"),
    "faculty": (FacultyDB, "faculty_id"),
    "course": (CourseDB, "course_code"),
    "enrollment": (EnrollmentDB, "enrollment_id")
}


def add_record(entity, data):
    model, key = MODEL_MAP[entity]
    session = SessionLocal()
    try:
        record = model(**data)
        session.add(record)
        session.commit()
        session.refresh(record)
        return record
    finally:
        session.close()


def get_all(entity):
    model, _ = MODEL_MAP[entity]
    session = SessionLocal()
    try:
        return [item.to_dict() for item in session.query(model).all()]
    finally:
        session.close()


def get_record(entity, record_id):
    model, key = MODEL_MAP[entity]
    session = SessionLocal()
    try:
        item = session.query(model).filter(
            getattr(model, key) == record_id
        ).first()
        return item.to_dict() if item else None
    finally:
        session.close()


def update_record(entity, record_id, updates):
    model, key = MODEL_MAP[entity]
    session = SessionLocal()
    try:
        item = session.query(model).filter(
            getattr(model, key) == record_id
        ).first()

        if not item:
            return False

        for field, value in updates.items():
            if hasattr(item, field) and field != key:
                setattr(item, field, value)

        session.commit()
        return True
    finally:
        session.close()


def delete_record(entity, record_id):
    model, key = MODEL_MAP[entity]
    session = SessionLocal()
    try:
        item = session.query(model).filter(
            getattr(model, key) == record_id
        ).first()

        if not item:
            return False

        session.delete(item)
        session.commit()
        return True
    finally:
        session.close()


def upsert(entity, data):
    model, key = MODEL_MAP[entity]
    record_id = data[key]

    if get_record(entity, record_id):
        update_record(entity, record_id, data)
    else:
        add_record(entity, data)

def clear_record(entity, record_id):
    return delete_record(entity, record_id)