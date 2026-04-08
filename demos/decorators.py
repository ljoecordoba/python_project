"""Demonstrate decorators: simple wrapper, timing, and memoization."""

import functools
import time


def timing(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        result = func(*args, **kwargs)
        t1 = time.perf_counter()
        return {"result": result, "elapsed": t1 - t0}

    return wrapper


def memoize(func):
    cache = {}

    @functools.wraps(func)
    def wrapper(n):
        if n in cache:
            return cache[n]
        v = func(n)
        cache[n] = v
        return v

    return wrapper


@memoize
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


@timing
def demo():
    # compute a small fibonacci number to show memoization + timing
    return fib(20)
