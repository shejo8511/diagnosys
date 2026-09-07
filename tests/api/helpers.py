import json

from django.test import Client


def csrf_client(user=None):
    client = Client(enforce_csrf_checks=True)
    if user is not None:
        client.force_login(user)
    return client


def csrf_token(client):
    response = client.get("/api/v1/auth/csrf/")
    assert response.status_code == 200
    return response.json()["csrf_token"]


def json_request(client, method, path, payload=None, token=None, **extra):
    headers = dict(extra)
    if token is not None:
        headers["HTTP_X_CSRFTOKEN"] = token
    return getattr(client, method)(
        path,
        data=json.dumps(payload) if payload is not None else None,
        content_type="application/json",
        **headers,
    )


def assert_error(response, status_code, code):
    assert response.status_code == status_code
    assert response["Content-Type"].startswith("application/json")
    assert response.json()["error"]["code"] == code
    assert set(response.json()["error"]) == {"code", "message", "details"}
