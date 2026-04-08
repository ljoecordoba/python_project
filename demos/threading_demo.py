"""Demonstrate threading with a simple worker thread and synchronization."""

import threading


def demo():
    result = {}

    def worker():
        result["val"] = "done"

    t = threading.Thread(target=worker)
    t.start()
    t.join()
    return result
