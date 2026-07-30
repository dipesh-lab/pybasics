class Model:
    def calc(self):
        return "calc called"

    @staticmethod
    def stc_calc():
        return "static calc called"


def try_model():
    print(Model().calc())
    print(Model.stc_calc())

class Pojo:

    def __init__(self, name, typ = None):
        self._name = name
        self.typ = typ

    def get_name(self) -> str:
        return self._name


def try_pojo():
    pojo = Pojo("Def", "DefPojo")
    print(f'Name {pojo.get_name()}, type {pojo.typ}')

    none_pojo = Pojo("Def")
    print(f'Name {none_pojo.get_name()}, type {none_pojo.typ}')

    items = list()
    results = set()
    items.append(pojo)
    items.append(none_pojo)

    results.add(pojo)
    results.add(none_pojo)
    print(f'Items {items}')
    print(f'Results {results}')


def try_tuple():
    vals: tuple[int, int, str] = (1, 4, "Apple")
    print(vals[0], vals[1], vals[2])

if __name__ == "__main__":
    try_model()
    try_pojo()
    try_tuple()