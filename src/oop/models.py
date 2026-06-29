from dataclasses import dataclass

class User:
    __id: str
    __name: str
    __active: bool

    def __init__(self, id: str, name: str, active: bool):
        self.__id = id
        self.__name = name
        self.__active = active

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def active(self):
        return True == self.__id

@dataclass(frozen=True)
class Product:
    id: str
    name: str
    price: float | int
