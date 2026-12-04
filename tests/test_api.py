from app import create_app


def client():
    return create_app().test_client()


def test_health():
    r = client().get("/health")
    assert r.status_code == 200 and r.get_json() == {"status": "ok"}


def test_items_crud():
    c = client()
    r = c.post("/api/items", json={"name": "a"})
    assert r.status_code == 201
    item_id = r.get_json()["id"]
    assert c.get(f"/api/items/{item_id}").get_json()["name"] == "a"
    assert c.post("/api/items", json={}).status_code == 400
    assert c.delete(f"/api/items/{item_id}").status_code == 204
    assert c.get(f"/api/items/{item_id}").status_code == 404
