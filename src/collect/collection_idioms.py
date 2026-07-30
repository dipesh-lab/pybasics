
def itr_with_index():
    data: list[str] = ["Hello", "Bud", "how", "are", "you"]

    # Iterate through index and value
    for i, val in enumerate(data):
        print(i, val)

    # Iterate to print entries
    for val in enumerate(data):
        print(val)

    # Iterate to values
    for val in data:
        print(val)


def swap():
    v1 = "I'm v1"
    v2 = 101

    print(f'Before swap v1 {v1}, v2 {v2}')
    v1, v2 = v2, v1
    print(f'After swap v1 {v1}, v2 {v2}')

def unpack():
    first, *rest, second = [1, 2, 3, 4, 5, 6]
    print(first, rest, second)

def file_read():
    with open("/home/tom/projects/pythonworkspace/pybasics/pyproject.toml", "r") as file:
        content = file.read()
        print(content)


if __name__ == "__main__":
    itr_with_index()
    # inline iteration
    vals: list[int] = [x ** 2 for x in range(10)]
    print(vals)

    val_dict: dict[int, int] = {x: x ** 2 for x in range(5)}
    print(val_dict)
    swap()
    unpack()
    #file_read()