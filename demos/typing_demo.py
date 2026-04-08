"""Demonstrate basic typing hints and TypedDict/dataclass examples."""

from dataclasses import dataclass
from typing import TypedDict, List


class UserDict(TypedDict):
    id: int
    name: str


@dataclass
class User:
    id: int
    name: str


def demo():
    u: UserDict = {"id": 1, "name": "Alice"}
    users: List[User] = [User(**u)]
    return {"typed": u, "users": [user.name for user in users]}
