from app import create_app


def client():
    return create_app().test_client()

def test_health():
    r = client().get("/health")
    assert r.status_code == 200 and r.get_json() == {"status": "ok"}

def test_create_item():
    request = client().post("/api/items", json={"name": "New Product"})
    assert request.status_code == 201

def test_list_items():
    request = client().get("/api/items", json=[{"name": "New Product"}, {"name": "Another Product"}])
    assert request.status_code == 200

def test_get_item_id():
    request = client().post("/api/items", json={"name": "New Product"})
    item_id = request.get_json()["id"]
    assert client().get(f"/api/items/{item_id}").get_json()["name"] == "New Product"
