
import sys
from pathlib import Path

import pytest

# Add app/ to Python's import path.
ROOT_DIR = Path(__file__).resolve().parents[1]
APP_DIR = ROOT_DIR / "app"
sys.path.insert(0, str(APP_DIR))

from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config.update(TESTING=True)

    with flask_app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_valid_user_lookup(client):
    response = client.get("/user?username=tola")

    assert response.status_code == 200
    assert response.get_json()["username"] == "tola"


def test_inactive_user_returns_404(client):
    response = client.get("/user?username=dara")

    assert response.status_code == 404
    assert response.get_json()["error"] == "User not found"


def test_invalid_username_returns_400(client):
    response = client.get("/user?username=bad%20input")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_sql_injection_returns_400(client):
    payload = "' OR 1=1 --"

    response = client.get(
        "/user",
        query_string={"username": payload}
    )

    assert response.status_code == 400
    assert "error" in response.get_json()
