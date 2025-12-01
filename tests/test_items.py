from fastapi import status


def test_create_item_success(client):
    payload = {"name": "Item 1", "description": "Test item"}
    response = client.post("/items", json=payload)

    assert response.status_code == status.HTTP_201_CREATED
    body = response.json()
    assert body["id"] == 1
    assert body["name"] == payload["name"]
    assert body["description"] == payload["description"]


def test_list_items_returns_all_items(client):
    # создаём два айтема
    client.post("/items", json={"name": "Item 1", "description": None})
    client.post("/items", json={"name": "Item 2", "description": "Desc"})

    response = client.get("/items")

    assert response.status_code == status.HTTP_200_OK
    items = response.json()
    assert len(items) == 2
    assert {item["name"] for item in items} == {"Item 1", "Item 2"}


def test_get_item_by_id(client):
    client.post("/items", json={"name": "Item 1", "description": None})

    response = client.get("/items/1")

    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body["id"] == 1
    assert body["name"] == "Item 1"


def test_get_non_existing_item_returns_404(client):
    response = client.get("/items/999")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["detail"] == "Item not found"


def test_delete_item_success(client):
    client.post("/items", json={"name": "Item 1", "description": None})

    delete_response = client.delete("/items/1")
    assert delete_response.status_code == status.HTTP_204_NO_CONTENT

    # проверяем что больше не существует
    get_response = client.get("/items/1")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND
