"""A more complex Flask example: blueprint, simple auth, CRUD, and pagination."""

from flask import Flask, Blueprint, jsonify, request, abort
from dataclasses import asdict, dataclass
from typing import Optional


@dataclass
class Item:
    id: int
    name: str


def make_blueprint():
    bp = Blueprint("api", __name__)
    db = {"items": {}, "next_id": 1}

    def auth_required():
        auth = request.headers.get("Authorization")
        if auth != "Bearer secrettoken":
            abort(401)

    @bp.route("/items", methods=["POST"])
    def create_item():
        auth_required()
        payload = request.get_json() or {}
        _id = db["next_id"]
        db["next_id"] += 1
        item = Item(id=_id, name=payload.get("name", ""))
        db["items"][_id] = item
        return jsonify(asdict(item))

    @bp.route("/items", methods=["GET"])
    def list_items():
        auth_required()
        skip = int(request.args.get("skip", 0))
        limit = int(request.args.get("limit", 10))
        items = list(db["items"].values())[skip: skip + limit]
        return jsonify([asdict(i) for i in items])

    @bp.route("/items/<int:item_id>", methods=["GET"])
    def get_item(item_id):
        auth_required()
        it = db["items"].get(item_id)
        if not it:
            abort(404)
        return jsonify(asdict(it))

    @bp.route("/items/<int:item_id>", methods=["PUT"])
    def update_item(item_id):
        auth_required()
        if item_id not in db["items"]:
            abort(404)
        payload = request.get_json() or {}
        it = Item(id=item_id, name=payload.get("name", ""))
        db["items"][item_id] = it
        return jsonify(asdict(it))

    @bp.route("/items/<int:item_id>", methods=["DELETE"])
    def delete_item(item_id):
        auth_required()
        if item_id in db["items"]:
            del db["items"][item_id]
            return jsonify({"deleted": True})
        abort(404)

    return bp


def create_app():
    app = Flask(__name__)
    app.register_blueprint(make_blueprint(), url_prefix="/api")
    return app


def demo():
    app = create_app()
    client = app.test_client()
    headers = {"Authorization": "Bearer secrettoken"}
    # create
    r = client.post("/api/items", json={"name": "foo"}, headers=headers)
    assert r.status_code == 200
    it = r.get_json()
    # list
    r = client.get("/api/items", headers=headers)
    assert r.status_code == 200
    # get
    r = client.get(f"/api/items/{it['id']}", headers=headers)
    assert r.status_code == 200
    # update
    r = client.put(f"/api/items/{it['id']}", json={"name": "bar"}, headers=headers)
    assert r.status_code == 200 and r.get_json()["name"] == "bar"
    # delete
    r = client.delete(f"/api/items/{it['id']}", headers=headers)
    assert r.status_code == 200
    # unauth
    r = client.get("/api/items")
    assert r.status_code == 401
    return {"ok": True}
