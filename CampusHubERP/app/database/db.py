from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, "engine"):
            self.engine = create_engine(
                "sqlite:///campushub.db",
                connect_args={"check_same_thread": False}
            )
            self.SessionLocal = sessionmaker(bind=self.engine)


database = Database()
engine = database.engine
SessionLocal = database.SessionLocal
Base = declarative_base()


def init_db():
    from app.database import models
    Base.metadata.create_all(bind=engine)