import pytest

from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_public_csrf_bootstrap_sets_cookie_and_returns_token():
    client = csrf_client()
    response = client.get("/api/v1/auth/csrf/")
    assert response.status_code == 200
    assert response.json()["csrf_token"]
    assert "csrftoken" in response.cookies


def test_session_creation_requires_csrf(domain_data, synthetic_password):
    client = csrf_client()
    response = json_request(
        client,
        "post",
        "/api/v1/auth/session/",
        {"username": domain_data["user_a"].username, "password": synthetic_password},
    )
    assert_error(response, 403, "permission_denied")


def test_session_login_and_current_user(domain_data, synthetic_password):
    client = csrf_client()
    token = csrf_token(client)
    login_response = json_request(
        client,
        "post",
        "/api/v1/auth/session/",
        {"username": domain_data["user_a"].username, "password": synthetic_password},
        token,
    )
    assert login_response.status_code == 200
    assert "password" not in login_response.json()
    current = client.get("/api/v1/users/current/")
    assert current.status_code == 200
    assert current.json()["id"] == domain_data["user_a"].pk


def test_invalid_session_credentials_are_sanitized(domain_data):
    client = csrf_client()
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        "/api/v1/auth/session/",
        {"username": domain_data["user_a"].username, "password": "wrong"},
        token,
    )
    assert_error(response, 403, "authentication_required")
    assert "wrong" not in response.content.decode()


def test_session_logout_requires_csrf(domain_data):
    client = csrf_client(domain_data["user_a"])
    denied = json_request(client, "delete", "/api/v1/auth/session/")
    assert_error(denied, 403, "permission_denied")
    assert client.get("/api/v1/users/current/").status_code == 200

    token = csrf_token(client)
    allowed = json_request(client, "delete", "/api/v1/auth/session/", token=token)
    assert allowed.status_code == 204
    assert_error(client.get("/api/v1/users/current/"), 403, "authentication_required")
