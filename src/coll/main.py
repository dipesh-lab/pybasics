# https://www.youtube.com/watch?v=quh7z1q7-uc

from oop.models import User

def print_hi(name):
    print(f'Hi, {name}')


def try_set():
    elements = {"nasa", "esa", "isro", "jaxa", "boeing", "nasa"}

    print(elements)
    print("Collection size", len(elements))
    for e in elements:
        print(e)

    elements.discard("jaxa2")

    elements.update({"jaxa2"})
    print("Set size", len(elements))
    for e in elements:
        print(e)


def try_list():
    elements = ["nasa", "esa", "isro", "jaxa", "boeing", "nasa"]

    print(elements)
    print("Collection size", len(elements))
    elements.insert(-8, "CPL")

    for e in elements:
        print(e)
    elements.sort()
    print("Collection size", len(elements))
    print("List", elements)

def print_map(datamap):
    for k, v in datamap.items():
        print(f'Key: {k}, value: {v}')

def try_map():
    tuples = {"1": "first", "2": "second", "3": "third"}
    results = {}
    print_map(tuples)

    print("Get 2 ", tuples.get("2"))
    print("Get non exist 4 ", tuples.get("4", "-"))
    results["5"] = "Five"
    results.update({"4": "Four2"})
    print("Results")
    print(results)
    print(tuples.popitem())
    print(tuples.popitem())
    print("After last 2 pop")
    print_map(tuples)

    results2 = dict()
    results2.update({"1": "One1"})
    print(results2)

def try_obj_list():
    u1 = User("id-1", "password-1", True)
    u2 = User("id-2", "password-2", None)

    users = list()
    users.append(u1)
    users.append(u2)
    for usr in users:
        print(f'User {usr.id}, name {usr.name}, is-active {True == usr.active}')


if __name__ == '__main__':
    #print_hi('Mate')
    #try_set()
    #try_list()
    #try_map()
    try_obj_list()