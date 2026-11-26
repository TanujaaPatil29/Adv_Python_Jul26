
from abc import ABC, abstractmethod
from app.core.metaclasses import ModelMeta


class Person(ABC, metaclass=ModelMeta):

    @abstractmethod
    def display_details(self):
        pass

    @abstractmethod
    def to_dict(self):
        pass
