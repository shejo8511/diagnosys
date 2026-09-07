from datetime import date

import pytest

from patient.models import Patient
from tests.api.helpers import assert_error


pytestmark = pytest.mark.django_db


def test_patient_page_size_is_capped_at_one_hundred(domain_data, client):
    Patient.objects.bulk_create(
        [
            Patient(
                full_name=f"Phase7 Pagination {index:03d}",
                identification=f"P7{index:08d}"[-10:],
                company=domain_data["company_a"],
                birthday=date(2000, 1, 1),
                age=26,
                create_by=domain_data["user_a"],
                update_by=domain_data["user_a"],
            )
            for index in range(105)
        ]
    )
    client.force_login(domain_data["user_a"])
    response = client.get("/api/v1/patients/?page_size=999999")
    assert response.status_code == 200
    assert response.json()["count"] == 106
    assert len(response.json()["results"]) == 100


def test_invalid_ordering_uses_validation_error_contract(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get("/api/v1/exams/?ordering=company__user__password")
    assert_error(response, 400, "validation_error")
    assert "password" not in response.content.decode()


def test_patient_list_query_count_remains_bounded(
    domain_data, client, django_assert_max_num_queries
):
    client.force_login(domain_data["user_a"])
    with django_assert_max_num_queries(8):
        response = client.get("/api/v1/patients/")
        assert response.status_code == 200
        assert response.json()["results"][0]["full_name"]


def test_unexpected_error_is_sanitized(domain_data, client, monkeypatch):
    client.force_login(domain_data["user_a"])
    client.raise_request_exception = False

    def fail_safely(unused_actor):
        raise RuntimeError("/private/path secret-patient-value")

    monkeypatch.setattr("patient.api.views.patients_for_actor", fail_safely)
    response = client.get("/api/v1/patients/")
    assert_error(response, 500, "server_error")
    body = response.content.decode()
    assert "/private/path" not in body
    assert "secret-patient-value" not in body
