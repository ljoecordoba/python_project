"""Demonstrate use of the 're' module for simple pattern matching and substitution."""

import re


def demo():
    txt = "The rain in SPAIN"
    m = re.findall(r"\b[A-Z]+\b", txt)
    replaced = re.sub(r"SPAIN", "Spain", txt)
    return {"caps": m, "replaced": replaced}
