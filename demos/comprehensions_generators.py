"""Demonstrate list/dict/set comprehensions and simple generators."""


def squares_generator(n):
    for i in range(n):
        yield i * i


def demo(n=5):
    squares = [i * i for i in range(n)]
    sq_set = {i * i for i in range(n)}
    sq_dict = {i: i * i for i in range(n)}
    gen = list(squares_generator(n))
    return {"squares": squares, "set": sq_set, "dict": sq_dict, "gen": gen}
