import pytest
from django.contrib import admin

from security_audit.models import AuditEvent


def test_audit_model_has_no_editable_admin_registration():
    assert AuditEvent not in admin.site._registry


@pytest.mark.django_db
def test_no_normal_user_audit_api_is_exposed(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get("/api/v1/audit/events/")
    assert response.status_code == 404
