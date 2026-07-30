

class Path:
    def __init__(self, current: int , element: int):
        self.current = current
        self.element = element

    def __repr__(self):
        return f"({self.current}, {self.element})"


def find_path(items: list[Path]) -> list[Path]:
    highest: Path = items[0]
    paths: dict[int, Path] = {}
    for item in items:
        paths[item.current] = item
        if item.element > highest.element:
            highest = item

    result: list[Path] = [highest]
    element = highest.element
    for _ in range(1, len(items)):
        next_element = paths.get(element)
        if next_element is None:
            raise RuntimeError("Unable to find path")
        else:
            result.append(next_element)
            element = next_element.element

    return result


if __name__ == "__main__":
    itms: list[Path] = [Path(4, 2),
                         Path(11, 9),
                         Path(1, 4),
                         Path(2, 5),
                         Path(9, 1)
                         ]
    print(find_path(itms))
