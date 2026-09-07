import pytest
from django.test import override_settings

from security_audit.catalog import AuditEventType, RateScope
from security_audit.models import AuditEvent
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


def _policies(limit=1, window_seconds=300):
    return {
        scope: {"limit": limit, "window_seconds": window_seconds}
        for scope in RateScope.values
    }


pytestmark = pytest.mark.django_db


@override_settings(RATE_LIMIT_POLICIES=_policies())
def test_api_login_returns_standard_429_and_retry_after(domain_data, rate_limit_clock):
    client = csrf_client()
    token = csrf_token(client)
    payload = {"username": domain_data["user_a"].username, "password": "wrong"}
    first = json_request(client, "post", "/api/v1/auth/session/", payload, token)
    second = json_request(client, "post", "/api/v1/auth/session/", payload, token)

    assert first.status_code == 403
    assert_error(second, 429, "rate_limited")
    assert int(second["Retry-After"]) == 290
    assert AuditEvent.objects.filter(
        event_type=AuditEventType.RATE_LIMIT_BLOCKED
    ).count() == 1


@override_settings(RATE_LIMIT_POLICIES=_policies())
def test_legacy_login_denial_is_sanitized_and_bounded(
    domain_data, client, rate_limit_clock
):
    payload = {"username": domain_data["user_a"].username, "password": "wrong"}
    assert client.post("/user/signin/", payload).status_code == 200
    denied = client.post("/user/signin/", payload)

    assert denied.status_code == 429
    assert int(denied["Retry-After"]) == 290
    body = denied.content.decode()
    assert domain_data["user_a"].username not in body
    assert "wrong" not in body


@override_settings(RATE_LIMIT_POLICIES=_policies())
def test_all_high_risk_api_scopes_are_independently_enforced(
    domain_data, rate_limit_clock
):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    attempts = [
        (
            "/api/v1/users/%s/password/" % domain_data["user_a"].pk,
            {},
        ),
        ("/api/v1/patients/", {}),
        ("/api/v1/exams/start/", {}),
        (f"/api/v1/exams/{domain_data['exam_a'].pk}/capture/", {}),
        (f"/api/v1/exams/{domain_data['exam_b'].pk}/report/", {}),
    ]
    for endpoint, payload in attempts:
        first = json_request(client, "post", endpoint, payload, token)
        assert first.status_code != 429
        denied = json_request(client, "post", endpoint, payload, token)
        assert_error(denied, 429, "rate_limited")
        assert int(denied["Retry-After"]) == 290


@override_settings(RATE_LIMIT_POLICIES=_policies())
def test_legacy_denial_does_not_enumerate_credentials(
    domain_data, client, rate_limit_clock
):
    denied_bodies = []
    for username in (domain_data["user_a"].username, "phase11a-does-not-exist"):
        payload = {"username": username, "password": "wrong"}
        assert client.post("/user/signin/", payload).status_code == 200
        denied = client.post("/user/signin/", payload)
        assert denied.status_code == 429
        assert int(denied["Retry-After"]) == 290
        assert username not in denied.content.decode()
        assert "wrong" not in denied.content.decode()
        denied_bodies.append(denied.content)
    assert denied_bodies[0] == denied_bodies[1]
