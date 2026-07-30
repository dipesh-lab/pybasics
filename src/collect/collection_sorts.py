from sortedcontainers import SortedSet

class Pair:
    def __init__(self, left, right):
        self._left = left
        self._right = right

    def __repr__(self) -> str:
        return f"({self.left}, {self.right})"

    @property
    def left(self):
        return self._left

    @property
    def right(self):
        return self._right

def sort_list():
    items: list[str] = ["task_id_5", "task_id_10", "task_id_2", "task_id_7", "task_id_1", "task_id_6", "task_id_9", "task_id_4", "task_id_3", "task_id_8"]
    print(len(items))
    print(items)

    items.sort()
    print(items)
    items.sort(reverse=True)
    print(items)


def sort_list_objects():
    pair1 = Pair(1, "task_id_1")
    pair2 = Pair(2, "task_id_2")
    pair3 = Pair(3, "task_id_3")
    pair4 = Pair(4, "task_id_4")
    pair5 = Pair(5, "task_id_5")

    items: list[Pair] = [pair1, pair2, pair3, pair4, pair5]
    print(len(items))
    items.sort(key=lambda x: x.left, reverse=False)
    print(items)

def sort_set_objects():
    pair1 = Pair(1, "task_id_1")
    pair2 = Pair(2, "task_id_2")
    pair3 = Pair(3, "task_id_3")
    pair4 = Pair(4, "task_id_4")
    pair5 = Pair(5, "task_id_5")

    items: set[Pair] = {pair1, pair2, pair3, pair4}
    items.add(pair5)
    print(items)
    items2 = sorted(items, key=lambda x: x.left, reverse=True)
    print(items2)


def sort_set_objects2():
    pair1 = Pair(1, "task_id_1")
    pair2 = Pair(2, "task_id_2")
    pair3 = Pair(3, "task_id_3")
    pair4 = Pair(4, "task_id_4")
    pair5 = Pair(5, "task_id_5")

    items = SortedSet(key = lambda i: -i.left)
    items.add(pair1)
    items.add(pair2)
    items.add(pair3)
    items.add(pair4)
    items.add(pair5)
    print(items)


def sort_map():
    data: dict[str, int] = {"D": 4, "A": 1, "B": 2, "C": 3}
    print(len(data))
    for k,v in data.items():
        print(f"[{k}: {v}]")

    print(data.keys())
    for key in data.keys():
        print(f"({key}: {data[key]})")

    for k in sorted(data.keys()):
        print(f"({k}: {data[k]})")


if __name__ == "__main__":
    sort_list()
    sort_list_objects()
    sort_set_objects()
    sort_set_objects2()
    sort_map()