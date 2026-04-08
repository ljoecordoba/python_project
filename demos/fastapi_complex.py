"""A more complex FastAPI example: CRUD, auth dependency, pagination, background task."""

from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks, Header
from fastapi.testclient import TestClient
from pydantic import BaseModel
from typing import List, Optional


class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None


class Item(ItemCreate):
    id: int


def get_current_user(authorization: Optional[str] = Header(None)):
    # Very small auth simulation: expect header 'Authorization: Bearer secrettoken'
    if authorization != "Bearer secrettoken":
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"user": "demo"}


def create_app():
    app = FastAPI()

    db = {"items": {}, "next_id": 1}

    def create_item_obj(data: ItemCreate):
        _id = db["next_id"]
        db["next_id"] += 1
        item = Item(id=_id, **data.model_dump())
        db["items"][_id] = item
        return item

    @app.post("/items", response_model=Item)
    def create_item(item: ItemCreate, background_tasks: BackgroundTasks, auth: dict = Depends(get_current_user)):
        created = create_item_obj(item)
        # background task example
        background_tasks.add_task(lambda i: None, created.id)
        return created

    @app.get("/items", response_model=List[Item])
    def list_items(skip: int = 0, limit: int = 10, auth: dict = Depends(get_current_user)):
        items = list(db["items"].values())[skip: skip + limit]
        return items

    @app.get("/items/{item_id}", response_model=Item)
    def get_item(item_id: int, auth: dict = Depends(get_current_user)):
        item = db["items"].get(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Not found")
        return item

    @app.put("/items/{item_id}", response_model=Item)
    def update_item(item_id: int, payload: ItemCreate, auth: dict = Depends(get_current_user)):
        if item_id not in db["items"]:
            raise HTTPException(status_code=404)
        new = Item(id=item_id, **payload.model_dump())
        db["items"][item_id] = new
        return new

    @app.delete("/items/{item_id}")
    def delete_item(item_id: int, auth: dict = Depends(get_current_user)):
        if item_id in db["items"]:
            del db["items"][item_id]
            return {"deleted": True}
        raise HTTPException(status_code=404)

    return app


def demo():
    app = create_app()
    with TestClient(app) as client:
        headers = {"Authorization": "Bearer secrettoken"}
        # create
        r = client.post("/items", json={"name": "item1"}, headers=headers)
        assert r.status_code == 200
        it = r.json()
        # list
        r = client.get("/items", headers=headers)
        assert r.status_code == 200
        # get
        r = client.get(f"/items/{it['id']}", headers=headers)
        assert r.status_code == 200
        # update
        r = client.put(f"/items/{it['id']}", json={"name": "item1-upd"}, headers=headers)
        assert r.status_code == 200 and r.json()["name"] == "item1-upd"
        # delete
        r = client.delete(f"/items/{it['id']}", headers=headers)
        assert r.status_code == 200 and r.json()["deleted"] is True
        # unauth
        r = client.get("/items")
        assert r.status_code == 401
        return {"ok": True}
