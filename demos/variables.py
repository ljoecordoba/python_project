"""Demonstrate basic variables and types."""


def demo():
    a = 10
    b = 2.5
    c = "hello"
    d = True
    lst = [1, 2, 3]
    dct = {"x": 1, "y": 2}
    # Demonstrate simple operations
    return {
        "sum": a + b,
        "concat": c + " world",
        "bool_and": d and False,
        "first_list": lst[0],
        "dict_x": dct["x"],
    }
