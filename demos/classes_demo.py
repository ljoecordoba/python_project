"""Demonstrate basic classes and dataclasses."""

from dataclasses import dataclass


@dataclass
class Point:
    x: float
    y: float

    def move(self, dx: float, dy: float):
        return Point(self.x + dx, self.y + dy)


class Counter:
    def __init__(self):
        self.count = 0

    def inc(self):
        self.count += 1
        return self.count


def demo():
    p = Point(1.0, 2.0)
    p2 = p.move(3.0, 4.0)
    c = Counter()
    c.inc()
    c.inc()
    return {"p": (p.x, p.y), "p2": (p2.x, p2.y), "count": c.count}
