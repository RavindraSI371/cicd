from app import app as flask_app


def test_index_returns_200():
    client = flask_app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_index_contains_form():
    client = flask_app.test_client()
    response = client.get("/")
    assert b"greet-form" in response.data


def test_health_check():
    client = flask_app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_greet_with_name():
    client = flask_app.test_client()
    response = client.post("/api/greet", json={"name": "Ravi"})
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, Ravi!"}


def test_greet_without_name():
    client = flask_app.test_client()
    response = client.post("/api/greet", json={})
    assert response.status_code == 400