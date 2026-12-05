from app import create_app

def client():
    return create_app().test_client()

def test_health():
    # Check the health endpoint to ensure the API is running
    response = client().get("/health")
    assert response.status_code == 200 and response.get_json() == {"status": "ok"}

def test_create_item():
    # Create a new item and check that the response status code is 201 (Created)
    response = client().post("/api/items", json={"name": "New Product"})
    assert response.status_code == 201

def test_list_items():
    # list all items, should return an empty list initially
    response = client().get("/api/items", json=[{"name": "New Product"}, {"name": "Another Product"}])
    assert response.status_code == 200

def test_get_item_id():
    # Create a new item and retrieve it by ID to ensure the API is functioning correctly.
    response = client().post("/api/items", json={"name": "New Product"})
    # Get the ID of the newly created item from the response
    item_id = response.get_json()["id"]
    assert client().get(f"/api/items/{item_id}").get_json()["name"] == "New Product"
