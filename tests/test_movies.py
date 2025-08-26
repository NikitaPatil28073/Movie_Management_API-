import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_movie_success():
    payload = {
        "title": "Inception",
        "director": "Christopher Nolan",
        "releaseYear": 2010,
        "genre": "Sci-Fi",
        "rating": 9
    }
    r = client.post("/movies", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == "Inception"
    assert data["rating"] == 9
    assert "id" in data

def test_create_movie_validation_error():
    payload = {
        "title": "",
        "rating": 15
    }
    r = client.post("/movies", json=payload)
    assert r.status_code == 422  # Pydantic validation error

def test_get_movie_not_found():
    r = client.get("/movies/999999")
    assert r.status_code == 404
    assert r.json()["detail"] == "Movie not found"

def test_crud_flow():
    payload = {
        "title": "The Matrix",
        "director": "Wachowski",
        "releaseYear": 1999,
        "genre": "Sci-Fi",
        "rating": 10
    }
    r = client.post("/movies", json=payload)
    assert r.status_code == 201
    created = r.json()
    movie_id = created["id"]

    r = client.get(f"/movies/{movie_id}")
    assert r.status_code == 200
    assert r.json()["title"] == "The Matrix"

    upd = {"rating": 9}
    r = client.put(f"/movies/{movie_id}", json=upd)
    assert r.status_code == 200
    assert r.json()["rating"] == 9

    r = client.get("/movies?page=1&limit=10")
    assert r.status_code == 200
    data = r.json()
    assert "items" in data and isinstance(data["items"], list)
    assert data["page"] == 1

    r = client.delete(f"/movies/{movie_id}")
    assert r.status_code == 204

    r = client.get(f"/movies/{movie_id}")
    assert r.status_code == 404
