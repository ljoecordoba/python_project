"""Demonstrate custom iterator and generator patterns."""


class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        v = self.current
        self.current -= 1
        return v


def demo():
    cd = CountDown(3)
    return list(cd)
