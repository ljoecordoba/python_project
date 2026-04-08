"""Demonstrate basic logging usage."""

import logging


def demo():
    logger = logging.getLogger("demo")
    # configure for demo purposes
    handler = logging.StreamHandler()
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.info("info message")
    # remove handler to avoid duplicate logs in repeated runs
    logger.removeHandler(handler)
    return {"logged": True}
