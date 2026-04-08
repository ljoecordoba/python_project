"""Demonstrate a minimal Flask app and test client usage."""

from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.get("/ping")
    def ping():
        return jsonify({"pong": True})

    return app


def demo():
    app = create_app()
    with app.test_client() as c:
        r = c.get("/ping")
        return r.get_json()
