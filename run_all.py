"""Runner to execute all demos and print results."""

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


def run_all():
    demos = [
        variables.demo,
        control_flow.demo,
        functions_demo.demo,
        classes_demo.demo,
        exceptions_demo.demo,
        lambda: file_io_demo.demo(),
        comprehensions_generators.demo,
        decorators.demo,
        lambda: context_managers.demo(),
        iterators.demo,
        typing_demo.demo,
        lambda: asyncio_demo.demo(),
        threading_demo.demo,
        regex_demo.demo,
        sqlite_demo.demo,
        logging_demo.demo,
        pydantic_demo.demo,
        pandas_demo.demo,
        flask_demo.demo,
        lambda: fastapi_demo.demo(),
        fastapi_complex.demo,
        flask_complex.demo,
    ]

    results = {}
    for fn in demos:
        name = fn.__module__ + "." + fn.__name__
        try:
            results[name] = fn()
        except Exception as e:
            results[name] = f"ERROR: {e}"

    for k, v in results.items():
        print(k, "->", v)


if __name__ == "__main__":
    run_all()
