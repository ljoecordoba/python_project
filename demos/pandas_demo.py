"""Demonstrate pandas DataFrame basics (if pandas installed)."""

import pandas as pd


def demo():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    df["c"] = df["a"] + df["b"]
    return {"shape": df.shape, "sum_c": int(df["c"].sum())}
