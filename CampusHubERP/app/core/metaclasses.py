
from datetime import datetime
from abc import ABCMeta


class ModelMeta(ABCMeta):

    def __new__(mcs, name, bases, namespace):
        now = datetime.now()

        namespace["created_at"] = now
        namespace["updated_at"] = now

        return super().__new__(mcs, name, bases, namespace)
