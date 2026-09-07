import pytest
from django.contrib.auth import get_user_model

from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_current_company_representation_is_scoped_and_explicit(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get("/api/v1/company/current/")
    assert response.status_code == 200
    assert response.json()["id"] == domain_data["company_a"].pk
    assert "logo" not in response.json()
    assert "user" not in response.json()


def test_company_patch_requires_csrf_and_calls_service(domain_data):
    client = csrf_client(domain_data["user_a"])
    payload = {
        "company": {"company_name": "PHASE7 API COMPANY"},
        "user": {"email": "phase7-company@phase7.invalid"},
    }
    denied = json_request(client, "patch", "/api/v1/company/current/", payload)
    assert_error(denied, 403, "permission_denied")
    domain_data["company_a"].refresh_from_db()
    assert domain_data["company_a"].company_name != "PHASE7 API COMPANY"

    token = csrf_token(client)
    allowed = json_request(
        client, "patch", "/api/v1/company/current/", payload, token
    )
    assert allowed.status_code == 200
    domain_data["company_a"].refresh_from_db()
    domain_data["user_a"].refresh_from_db()
    assert domain_data["company_a"].company_name == "PHASE7 API COMPANY"
    assert domain_data["user_a"].email == "phase7-company@phase7.invalid"


def test_company_patch_rejects_incoherent_location(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "patch",
        "/api/v1/company/current/",
        {"company": {"province_id": domain_data["province_b"].pk}},
        token,
    )
    assert_error(response, 404, "not_found")


def test_password_action_denies_cross_tenant_and_never_exposes_hash(
    domain_data, synthetic_password
):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/users/{domain_data['user_b'].pk}/password/",
        {"password": "Phase7-Denied!", "password_confirmation": "Phase7-Denied!"},
        token,
    )
    assert_error(response, 404, "not_found")
    domain_data["user_b"].refresh_from_db()
    assert domain_data["user_b"].check_password(synthetic_password)


def test_password_action_hashes_authorized_change(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    password = "Phase7-Authorized-Password!"
    response = json_request(
        client,
        "post",
        f"/api/v1/users/{domain_data['user_a'].pk}/password/",
        {"password": password, "password_confirmation": password},
        token,
    )
    assert response.status_code == 200
    assert "password" not in response.json()
    domain_data["user_a"].refresh_from_db()
    assert domain_data["user_a"].check_password(password)


def test_superuser_preserves_platform_password_management(domain_data):
    admin = get_user_model().objects.create_superuser(
        username="phase7_admin",
        email="admin@phase7.invalid",
        password="Phase7-Admin-Password!",
    )
    client = csrf_client(admin)
    token = csrf_token(client)
    password = "Phase7-Admin-Managed!"
    response = json_request(
        client,
        "post",
        f"/api/v1/users/{domain_data['user_b'].pk}/password/",
        {"password": password, "password_confirmation": password},
        token,
    )
    assert response.status_code == 200
    domain_data["user_b"].refresh_from_db()
    assert domain_data["user_b"].check_password(password)
