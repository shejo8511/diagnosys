import pytest
from django.contrib.auth import get_user_model

from patient.models import ExamSample, PatientExam
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_exam_list_and_detail_are_tenant_scoped(domain_data, client):
    client.force_login(domain_data["user_a"])
    listing = client.get("/api/v1/exams/")
    assert listing.status_code == 200
    assert [row["id"] for row in listing.json()["results"]] == [
        domain_data["exam_a"].pk
    ]
    detail = client.get(f"/api/v1/exams/{domain_data['exam_a'].pk}/")
    assert detail.status_code == 200
    assert detail.json()["samples"][0]["id"] == domain_data["sample_a"].pk
    assert "sample_url" not in detail.json()["samples"][0]
    assert "exam_url" not in detail.json()


def test_exam_detail_hides_foreign_resource(domain_data, client):
    client.force_login(domain_data["user_a"])
    response = client.get(f"/api/v1/exams/{domain_data['exam_b'].pk}/")
    assert_error(response, 404, "not_found")


def test_start_exam_requires_csrf_and_derives_company(domain_data):
    client = csrf_client(domain_data["user_a"])
    payload = {
        "identification": "P7EXAM001",
        "full_name": "Phase7 Exam Patient",
        "birthday": "1999-02-03",
        "type_exam_id": domain_data["exam_type"].pk,
        "company_id": domain_data["company_b"].pk,
    }
    denied = json_request(client, "post", "/api/v1/exams/start/", payload)
    assert_error(denied, 403, "permission_denied")
    assert not PatientExam.objects.filter(patient__identification="P7EXAM001").exists()

    token = csrf_token(client)
    allowed = json_request(client, "post", "/api/v1/exams/start/", payload, token)
    assert allowed.status_code == 200
    exam = PatientExam.objects.get(patient__identification="P7EXAM001")
    assert exam.company == domain_data["company_a"]
    assert exam.patient.company == domain_data["company_a"]


def test_report_state_rejects_foreign_nested_sample_before_write(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_a'].pk}/report-state/",
        {
            "selected_sample_ids": [domain_data["sample_b"].pk],
            "sample_diagnostics": {str(domain_data["sample_b"].pk): "denied"},
            "diagnostic_general": "must not persist",
        },
        token,
    )
    assert_error(response, 404, "not_found")
    domain_data["exam_a"].refresh_from_db()
    domain_data["sample_b"].refresh_from_db()
    assert domain_data["exam_a"].diagnostic_general == ""
    assert domain_data["sample_b"].diagnostic == ""


def test_report_state_uses_sample_service_for_authorized_graph(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_a'].pk}/report-state/",
        {
            "selected_sample_ids": [domain_data["sample_a"].pk],
            "sample_diagnostics": {str(domain_data["sample_a"].pk): "Phase7 finding"},
            "diagnostic_general": "Phase7 diagnosis",
        },
        token,
    )
    assert response.status_code == 200
    domain_data["exam_a"].refresh_from_db()
    domain_data["sample_a"].refresh_from_db()
    assert domain_data["exam_a"].diagnostic_general == "Phase7 diagnosis"
    assert domain_data["sample_a"].select is True


def test_superuser_exam_read_scope_remains_platform_wide(domain_data, client):
    admin = get_user_model().objects.create_superuser(
        username="phase7_exam_admin",
        email="exam-admin@phase7.invalid",
        password="Phase7-Admin-Password!",
    )
    client.force_login(admin)
    response = client.get("/api/v1/exams/")
    assert response.status_code == 200
    assert {row["id"] for row in response.json()["results"]} == {
        domain_data["exam_a"].pk,
        domain_data["exam_b"].pk,
    }
