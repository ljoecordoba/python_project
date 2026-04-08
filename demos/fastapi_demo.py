"""Demonstrate a minimal FastAPI app and a test client using httpx."""

from fastapi import FastAPI
from fastapi.testclient import TestClient


def create_app():
    app = FastAPI()

    @app.get("/ping")
    async def ping():
        return {"pong": True}

    return app


def demo():
    app = create_app()
    # Use FastAPI's TestClient (sync) for a simple demo
    with TestClient(app) as client:
        r = client.get("/ping")
        return r.json()
