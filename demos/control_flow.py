"""Demonstrate control flow: if, for, while."""


def demo(n=5):
    evens = []
    for i in range(n):
        if i % 2 == 0:
            evens.append(i)

    # while loop example
    i = 0
    total = 0
    while i < n:
        total += i
        i += 1

    # conditional expression
    parity = "even" if n % 2 == 0 else "odd"

    return {"evens": evens, "total": total, "parity": parity}
