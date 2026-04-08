# Hello World Python Project

This is a minimal Python project that prints "Hello, world!" and includes a pytest.

How to run:

1. Run the script:

```bash
python hello.py
```

2. Run tests (after installing pytest):

```bash
pip install -r requirements.txt
pytest -q

# Python Course Demo Project

This repository is a learning playground that starts from a simple "Hello, world!" and progressively demonstrates
Python language features, standard library usage, and backend patterns (Flask and FastAPI), up to more advanced
topics like Pydantic and Pandas.

This is intentionally self-contained and focused on small, testable examples. Every demo exposes a `demo()`
function and the test suite exercises them so you can safely run and extend the code.

## Quick start

Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the full test suite:

```bash
pytest -q
```

Run the simple script:

```bash
python hello.py
```

Run all demos (prints results for each demo):

```bash
python run_all.py
```

Notes:
- Tests use the venv's Python; if you configured the workspace environment, use that Python executable.
- The `run_all.py` runner calls `demo()` for each module; some demos use test clients or temporary files so they are safe to run locally.

## Project layout

- `hello.py` — minimal Hello World script.
- `run_all.py` — executes every demo's `demo()` and prints results.
- `requirements.txt` — pinned learning dependencies used by demos and tests.
- `tests/` — pytest tests that exercise all demos.
- `demos/` — package with many demo modules (see below).

## Demos (catalog)

Each file under `demos/` contains a `demo()` function that returns a small representative value. Import or call
these functions when you want to see the pattern in action.

Core language and standard library:
- `variables.py` — basic variables and types.
- `control_flow.py` — `if`, `for`, `while` examples.
- `functions_demo.py` — functions, closures, lambdas.
- `classes_demo.py` — dataclasses and simple classes.
- `exceptions_demo.py` — try/except handling.
- `file_io_demo.py` — file read/write (works with a provided tmp path).
- `comprehensions_generators.py` — comprehensions and generators.
- `decorators.py` — timing and memoization examples.
- `context_managers.py` — `with` and custom context managers.
- `iterators.py` — implementing `__iter__`/`__next__`.
- `typing_demo.py` — typing hints, `TypedDict`, `dataclass` examples.
- `asyncio_demo.py` — simple async tasks with `asyncio.run()`.
- `threading_demo.py` — basic threading worker example.
- `regex_demo.py` — `re` usage.
- `sqlite_demo.py` — SQLite in-memory usage.
- `logging_demo.py` — basic logging configuration.

Data and validation:
- `pydantic_demo.py` — Pydantic model validation and parsing.
- `pandas_demo.py` — small DataFrame operations (requires `pandas`).

Web backends and examples:
- `flask_demo.py` — minimal Flask app and test client.
- `fastapi_demo.py` — minimal FastAPI app and TestClient.
- `flask_complex.py` — more complex Flask example with blueprint, basic auth, CRUD, and pagination.
- `fastapi_complex.py` — more complex FastAPI example with Pydantic models, auth dependency, CRUD, background task.

Other:
- `airflow_sample_dag.py` — an example DAG file for instructional purposes (not executed in tests — Airflow is not installed).

## Running backend demos interactively

- The demos use test clients (Flask `test_client` and FastAPI `TestClient`) so they run synchronously inside `demo()`.
- To run a FastAPI app as a real server (for manual exploration):

```bash
# run the app from a Python REPL or create a small ASGI entrypoint
uvicorn demos.fastapi_demo:create_app --factory --reload
```

- For Flask, create an app variable and use `flask run` or the app's `run` method in development.

## Tests

The `tests/` folder contains pytest tests for each demo. Every test imports the demo and asserts the expected small behavior.

Run all tests with:

```bash
pytest -q
```

If you add new demos, add a corresponding test that exercises the `demo()` function.

## Notes about dependencies and environment

- `pandas` and `pydantic` were added for data and validation demos. `fastapi`, `uvicorn`, `httpx`, and `flask` are included
	for backend examples. These are only used by the demo modules and the tests.
- The `airflow_sample_dag.py` file is an example DAG and requires an Airflow installation to run; it is intentionally not imported by tests.

## Next steps / Course ideas

- Add SQLAlchemy + Alembic examples (models, migrations, tests using SQLite memory).
- Add JWT-based auth examples for FastAPI and Flask, and role-based access control.
- Create Jupyter notebooks for interactive exploration of `pandas` and data manipulation.
- Add CI (GitHub Actions) to run tests and linting on pushes and pull requests.

## Contributing

Feel free to add demos, tests, or exercises. Keep each demo small, with a single responsibility and a matching pytest that
verifies the demo runs deterministically.

---

If you'd like, I can now:
- Add SQLAlchemy + Alembic examples and tests.
- Add JWT auth examples for both frameworks.
- Generate Jupyter notebooks for the `pandas` demos.

Tell me which of the above (or other) you'd like next and I'll add it.
