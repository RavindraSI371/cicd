from app import app as flask_app


def test_index_returns_200():
    client = flask_app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_index_says_hello():
    client = flask_app.test_client()
    response = client.get("/")
    assert b"Hello, CI/CD!" in response.data