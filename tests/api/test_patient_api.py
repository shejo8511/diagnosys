import pytest
from django.contrib.auth import get_user_model

from patient.models import Patient
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_patient_list_is_paginated_and_tenant_scoped(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get("/api/v1/patients/")
    assert response.status_code == 200
    assert set(response.json()) == {"count", "next", "previous", "results"}
    assert [row["id"] for row in response.json()["results"]] == [
        domain_data["patient_a"].pk
    ]
    assert "company" not in response.json()["results"][0]


def test_patient_detail_hides_cross_tenant_existence(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get(f"/api/v1/patients/{domain_data['patient_b'].pk}/")
    assert_error(response, 404, "not_found")


def test_patient_creation_requires_csrf_and_derives_company(domain_data):
    client = csrf_client(domain_data["user_a"])
    payload = {
        "identification": "P7PAT0001",
        "full_name": "Phase7 Synthetic Patient",
        "birthday": "2000-01-02",
        "company_id": domain_data["company_b"].pk,
    }
    denied = json_request(client, "post", "/api/v1/patients/", payload)
    assert_error(denied, 403, "permission_denied")
    assert not Patient.objects.filter(identification="P7PAT0001").exists()

    token = csrf_token(client)
    created = json_request(client, "post", "/api/v1/patients/", payload, token)
    assert created.status_code == 201
    patient = Patient.objects.get(identification="P7PAT0001")
    assert patient.company == domain_data["company_a"]
    assert "company" not in created.json()


def test_patient_post_reuses_existing_company_identifier(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        "/api/v1/patients/",
        {
            "identification": domain_data["patient_a"].identification,
            "full_name": "Ignored on reuse",
            "birthday": "2001-01-01",
        },
        token,
    )
    assert response.status_code == 200
    assert response.json()["id"] == domain_data["patient_a"].pk
    assert Patient.objects.filter(
        company=domain_data["company_a"],
        identification=domain_data["patient_a"].identification,
    ).count() == 1


def test_patient_filter_and_sort_are_applied_within_scope(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get(
        "/api/v1/patients/?search=P2PAT0001&ordering=full_name"
    )
    assert response.status_code == 200
    assert response.json()["count"] == 1
    assert response.json()["results"][0]["id"] == domain_data["patient_a"].pk


def test_superuser_patient_read_scope_remains_platform_wide(domain_data, client):
    admin = get_user_model().objects.create_superuser(
        username="phase7_patient_admin",
        email="patient-admin@phase7.invalid",
        password="Phase7-Admin-Password!",
    )
    client.force_login(admin)
    response = client.get("/api/v1/patients/?ordering=full_name")
    assert response.status_code == 200
    assert {row["id"] for row in response.json()["results"]} == {
        domain_data["patient_a"].pk,
        domain_data["patient_b"].pk,
    }
