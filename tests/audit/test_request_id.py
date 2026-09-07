from uuid import UUID

import pytest

from security_audit.catalog import AuditEventType
from security_audit.models import AuditEvent
from tests.api.helpers import csrf_client, csrf_token, json_request


def test_server_generates_request_id_and_ignores_external_value(client):
    injected = "patient-name\r\nX-Injected: true"
    response = client.get("/phase9-not-found", HTTP_X_REQUEST_ID=injected)

    assert response.status_code == 404
    generated = response["X-Request-ID"]
    assert str(UUID(generated)) == generated
    assert injected not in generated


@pytest.mark.django_db
def test_api_response_and_audit_event_share_request_id(
    domain_data, synthetic_password
):
    client = csrf_client()
    token = csrf_token(client)

    response = json_request(
        client,
        "post",
        "/api/v1/auth/session/",
        {
            "username": domain_data["user_a"].username,
            "password": synthetic_password,
        },
        token,
        HTTP_X_REQUEST_ID="untrusted-external-id",
    )

    assert response.status_code == 200
    event = AuditEvent.objects.get(event_type=AuditEventType.AUTH_LOGIN_SUCCESS)
    assert str(event.request_id) == response["X-Request-ID"]
    assert event.actor_user_id == domain_data["user_a"].pk
    assert event.company_id == domain_data["company_a"].pk
