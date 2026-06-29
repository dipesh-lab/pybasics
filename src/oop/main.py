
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
        self.name = name
        self.typ = typ


def try_pojo():
    pojo = Pojo("Def", "DefPojo")
    print(f'Name {pojo.name}, type {pojo.typ}')

    none_pojo = Pojo("Def")
    print(f'Name {none_pojo.name}, type {none_pojo.typ}')

    items = list()
    results = set()
    items.append(pojo)
    items.append(none_pojo)

    results.add(pojo)
    results.add(none_pojo)
    print(f'Items {items}')
    print(f'Results {results}')


if __name__ == "__main__":
    try_model()
    try_pojo()