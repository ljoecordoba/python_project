"""Demonstrate asyncio basics with an event loop and coroutines."""

import asyncio


async def hello(delay: float, name: str):
    await asyncio.sleep(delay)
    return f"hello {name}"


def demo():
    async def run():
        res = await asyncio.gather(hello(0.01, "A"), hello(0.02, "B"))
        return res
    return asyncio.run(run())
