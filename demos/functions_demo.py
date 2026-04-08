"""Demonstrate functions, closures, and lambdas."""


def add(x, y):
    return x + y


def multiplier(factor):
    def mul(x):
        return x * factor

    return mul


def demo():
    twice = multiplier(2)
    squares = list(map(lambda x: x * x, range(5)))
    return {"add": add(2, 3), "twice_4": twice(4), "squares": squares}
