import pytest
from fastapi.testclient import TestClient

from build_rest_api.main import create_app


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app())


def test_health_check(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_list_and_get_item(client: TestClient) -> None:
    created = client.post(
        "/items",
        json={"name": "Notebook", "description": "A lined notebook", "price": 4.5},
    )

    assert created.status_code == 201
    item = created.json()
    assert item["id"] > 0
    assert item["name"] == "Notebook"
    assert item["description"] == "A lined notebook"
    assert item["price"] == 4.5

    listed = client.get("/items")
    fetched = client.get(f"/items/{item['id']}")

    assert listed.status_code == 200
    assert item in listed.json()
    assert fetched.status_code == 200
    assert fetched.json() == item


def test_create_item_rejects_negative_price(client: TestClient) -> None:
    response = client.post("/items", json={"name": "Invalid", "price": -1})

    assert response.status_code == 422


def test_replace_and_delete_item(client: TestClient) -> None:
    created = client.post("/items", json={"name": "Old", "price": 2})
    item_id = created.json()["id"]

    replaced = client.put(
        f"/items/{item_id}",
        json={"name": "New", "description": "Updated", "price": 3},
    )
    deleted = client.delete(f"/items/{item_id}")
    missing = client.get(f"/items/{item_id}")

    assert replaced.status_code == 200
    assert replaced.json()["name"] == "New"
    assert deleted.status_code == 204
    assert missing.status_code == 404


def test_missing_item_returns_not_found(client: TestClient) -> None:
    response = client.get("/items/999999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}
