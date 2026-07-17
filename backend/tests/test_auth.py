"""Authentication flow tests."""
import pytest

from app.application.services.auth_service import AuthError


def test_register_and_login(client):
    reg = client.post(
        "/api/v1/auth/register",
        json={"email": "alice@example.com", "full_name": "Alice", "password": "supersecret"},
    )
    assert reg.status_code == 201, reg.text
    assert reg.json()["email"] == "alice@example.com"

    login = client.post(
        "/api/v1/auth/login",
        json={"email": "alice@example.com", "password": "supersecret"},
    )
    assert login.status_code == 200, login.text
    body = login.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]
    assert body["refresh_token"]


def test_login_invalid_credentials(client):
    client.post(
        "/api/v1/auth/register",
        json={"email": "bob@example.com", "full_name": "Bob", "password": "supersecret"},
    )
    resp = client.post(
        "/api/v1/auth/login",
        json={"email": "bob@example.com", "password": "wrongpass"},
    )
    assert resp.status_code == 401


def test_duplicate_registration_rejected(auth_service):
    auth_service.register("carol@example.com", "Carol", "supersecret")
    with pytest.raises(AuthError):
        auth_service.register("carol@example.com", "Carol", "supersecret")
