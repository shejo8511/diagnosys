"""React uses these existing session boundaries; all values are synthetic."""

import json
from uuid import UUID

import pytest
from django.conf import settings
from django.contrib.sessions.models import Session

from security_audit.catalog import AuditEventType
from security_audit.models import AuditEvent
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_auth_audit_correlates_each_api_response_without_credentials(
    domain_data, synthetic_password
):
    client = csrf_client()
    actor = domain_data["user_a"]
    attempts = [
        ("post", {"username": actor.username, "password": "Phase10-wrong!"}, 403,
         AuditEventType.AUTH_LOGIN_FAILURE, None),
        ("post", {"username": actor.username, "password": synthetic_password}, 200,
         AuditEventType.AUTH_LOGIN_SUCCESS, actor.pk),
        ("delete", None, 204, AuditEventType.AUTH_LOGOUT, actor.pk),
    ]
    identifiers = set()
    for method, payload, status, event_type, actor_id in attempts:
        response = json_request(
            client, method, "/api/v1/auth/session/", payload, csrf_token(client),
            HTTP_X_REQUEST_ID="untrusted-phase10-id",
        )
        assert response.status_code == status
        request_id = UUID(response["X-Request-ID"])
        identifiers.add(request_id)
        event = AuditEvent.objects.get(event_type=event_type, request_id=request_id)
        assert event.actor_user_id == actor_id
        assert event.company_id == (domain_data["company_a"].pk if actor_id else None)
        assert event.source == "API"
        assert event.metadata == {}

    assert len(identifiers) == 3
    serialized = json.dumps(list(AuditEvent.objects.values()), default=str)
    for private_value in (actor.username, synthetic_password, "Phase10-wrong!",
                          str(client.cookies.get(settings.SESSION_COOKIE_NAME, ""))):
        if private_value:
            assert private_value not in serialized


def test_unknown_and_incorrect_credentials_have_identical_public_errors(domain_data):
    client = csrf_client()
    responses = [
        json_request(
            client, "post", "/api/v1/auth/session/",
            {"username": username, "password": "Phase10-wrong!"}, csrf_token(client),
        )
        for username in (domain_data["user_a"].username, "phase10-absent-account")
    ]
    for response in responses:
        assert_error(response, 403, "authentication_required")
    assert responses[0].json() == responses[1].json()


def test_login_rotates_anonymous_session_and_csrf_secret(domain_data, synthetic_password):
    client = csrf_client()
    session = client.session
    session["phase10_synthetic_marker"] = True
    session.save()
    old_key = session.session_key
    token = csrf_token(client)
    old_csrf = client.cookies[settings.CSRF_COOKIE_NAME].value

    response = json_request(
        client, "post", "/api/v1/auth/session/",
        {"username": domain_data["user_a"].username, "password": synthetic_password},
        token,
    )

    assert response.status_code == 200
    assert client.session.session_key != old_key
    assert not Session.objects.filter(session_key=old_key).exists()
    assert client.cookies[settings.CSRF_COOKIE_NAME].value != old_csrf
    assert response.cookies[settings.SESSION_COOKIE_NAME]["httponly"]
    assert response.cookies[settings.SESSION_COOKIE_NAME]["samesite"] == "Lax"


def test_confirmed_logout_invalidates_server_session_and_old_cookie(domain_data):
    client = csrf_client(domain_data["user_a"])
    old_key = client.session.session_key
    response = json_request(client, "delete", "/api/v1/auth/session/", token=csrf_token(client))

    assert response.status_code == 204
    assert not Session.objects.filter(session_key=old_key).exists()
    client.cookies[settings.SESSION_COOKIE_NAME] = old_key
    assert_error(client.get("/api/v1/users/current/"), 403, "authentication_required")
    assert_error(client.get("/api/v1/patients/"), 403, "authentication_required")
