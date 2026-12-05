---

import pytest


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_all_users(api_request):
    response = api_request.get("/users")
    assert response.status == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_single_user(api_request):
    response = api_request.get("/users/1")
    assert response.status == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data


def test_get_all_posts(api_request):
    response = api_request.get("/posts")
    assert response.status == 200
    data = response.json()
    assert len(data) == 100


def test_get_single_post(api_request):
    response = api_request.get("/posts/1")
    assert response.status == 200
    data = response.json()
    assert "id" in data
    assert "title" in data
    assert "body" in data
    assert "userId" in data


def test_create_post(api_request):
    payload = {
        "title": "Playwright API Test",
        "body": "Created via Playwright request",
        "userId": 1
    }
    response = api_request.post("/posts", data=payload)
    assert response.status == 201
    data = response.json()
    assert "id" in data


def test_update_post(api_request):
    payload = {
        "id": 1,
        "title": "Updated via Playwright",
        "body": "Full update via PUT",
        "userId": 1
    }
    response = api_request.put("/posts/1", data=payload)
    assert response.status == 200
    data = response.json()
    assert data["title"] == "Updated via Playwright"


def test_patch_post(api_request):
    payload = {"title": "Patched via Playwright"}
    response = api_request.patch("/posts/1", data=payload)
    assert response.status == 200
    data = response.json()
    assert data["title"] == "Patched via Playwright"


def test_delete_post(api_request):
    response = api_request.delete("/posts/1")
    assert response.status == 200


def test_invalid_endpoint(api_request):
    response = api_request.get("/invalid-endpoint")
    assert response.status == 404

---
