"""Show Pydantic model usage (validate and parse data)."""

from pydantic import BaseModel, ValidationError


class Person(BaseModel):
    id: int
    name: str
    age: int = 0


def demo():
    data = {"id": 1, "name": "Bob", "age": 30}
    p = Person(**data)
    try:
        Person(**{"id": "x", "name": 1})
    except ValidationError:
        # expected
        pass
    return {"person": p.model_dump()}
