"""Demonstrate exceptions and context managers."""


def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def demo():
    good = safe_div(10, 2)
    bad = safe_div(1, 0)
    return {"good": good, "bad": bad}
