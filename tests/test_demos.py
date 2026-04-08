from pathlib import Path

from demos import (
    variables,
    control_flow,
    functions_demo,
    classes_demo,
    exceptions_demo,
    file_io_demo,
    comprehensions_generators,
    decorators,
    context_managers,
    iterators,
    typing_demo,
    asyncio_demo,
    threading_demo,
    regex_demo,
    sqlite_demo,
    logging_demo,
    pydantic_demo,
    pandas_demo,
    flask_demo,
    fastapi_demo,
    fastapi_complex,
    flask_complex,
)


def test_variables():
    out = variables.demo()
    assert "sum" in out and "concat" in out


def test_control_flow():
    out = control_flow.demo(6)
    assert out["parity"] == "even"


def test_functions_demo():
    out = functions_demo.demo()
    assert out["add"] == 5


def test_classes_demo():
    out = classes_demo.demo()
    assert out["count"] == 2


def test_exceptions_demo():
    out = exceptions_demo.demo()
    assert out["good"] == 5


def test_file_io_demo(tmp_path: Path):
    out = file_io_demo.demo(tmp_path)
    assert "line1" in out["content"]


def test_comprehensions_generators():
    out = comprehensions_generators.demo(4)
    assert out["squares"] == [0, 1, 4, 9]


def test_decorators():
    out = decorators.demo()
    # timing wrapper returns a dict when applied
    assert isinstance(out, dict)


def test_context_managers(tmp_path: Path):
    out = context_managers.demo(tmp_path)
    assert out["ctx_entered"] == "entered"


def test_iterators():
    out = iterators.demo()
    assert out == [3, 2, 1, 0]


def test_typing_demo():
    out = typing_demo.demo()
    assert out["users"] == ["Alice"]


def test_asyncio_demo():
    out = asyncio_demo.demo()
    assert isinstance(out, list) and len(out) == 2


def test_threading_demo():
    out = threading_demo.demo()
    assert out.get("val") == "done"


def test_regex_demo():
    out = regex_demo.demo()
    assert out["replaced"].endswith("Spain")


def test_sqlite_demo():
    out = sqlite_demo.demo()
    assert out["item"] == "apple"


def test_logging_demo():
    out = logging_demo.demo()
    assert out["logged"] is True


def test_pydantic_demo():
    out = pydantic_demo.demo()
    assert out["person"]["name"] == "Bob"


def test_pandas_demo():
    out = pandas_demo.demo()
    assert out["shape"] == (3, 3)


def test_flask_demo():
    out = flask_demo.demo()
    assert out["pong"] is True


def test_fastapi_demo():
    out = fastapi_demo.demo()
    assert out["pong"] is True


def test_fastapi_complex():
    out = fastapi_complex.demo()
    assert out["ok"] is True


def test_flask_complex():
    out = flask_complex.demo()
    assert out["ok"] is True
