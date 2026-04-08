"""Demonstrate context managers using 'with' and custom context manager."""

from contextlib import contextmanager


@contextmanager
def open_and_count(path, mode="w"):
    f = open(path, mode)
    try:
        yield f
    finally:
        f.close()


class DemoCtx:
    def __enter__(self):
        return "entered"

    def __exit__(self, exc_type, exc, tb):
        return False


def demo(tmp_path=None):
    base = tmp_path or "."
    p = str(base) + "/ctx.txt"
    with open_and_count(p) as f:
        f.write("ok\n")
    with DemoCtx() as v:
        inner = v
    return {"path": p, "ctx_entered": inner}
