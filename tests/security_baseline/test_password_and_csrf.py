import base64
from io import BytesIO
from pathlib import Path

import pytest
from django.test import Client
from PIL import Image

from company.models import City, Country, Membership, Province
from exam.models import TypeExam
from patient.models import ExamSample, Patient


pytestmark = [pytest.mark.security_baseline, pytest.mark.django_db]

DENIED = {403, 404}


def _synthetic_rgb_data_url():
    output = BytesIO()
    Image.new("RGB", (2, 2), color=(20, 40, 60)).save(output, format="PNG")
    return "data:image/png;base64," + base64.b64encode(output.getvalue()).decode()


def _csrf_client_with_token(domain_data, endpoint="/", query=None):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.get(endpoint, query or {})
    assert response.status_code in {200, 302}
    assert "csrftoken" in csrf_client.cookies
    return csrf_client, csrf_client.cookies["csrftoken"].value


def test_user_cannot_change_other_users_password(client, domain_data, synthetic_password):
    client.force_login(domain_data["user_a"])
    response = client.post(
        f"/company/user/{domain_data['user_b'].pk}/change_password/",
        {
            "password": "Unauthorized-Synthetic-Replacement!",
            "password_confirmation": "Unauthorized-Synthetic-Replacement!",
        },
    )
    domain_data["user_a"].refresh_from_db()
    domain_data["user_b"].refresh_from_db()
    assert response.status_code in DENIED
    assert domain_data["user_a"].check_password(synthetic_password)
    assert domain_data["user_b"].check_password(synthetic_password)


def test_user_can_change_own_password(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.post(
        f"/company/user/{domain_data['user_a'].pk}/change_password/",
        {
            "password": "Phase3A-Synthetic-Self-Replacement!",
            "password_confirmation": "Phase3A-Synthetic-Self-Replacement!",
        },
    )
    domain_data["user_a"].refresh_from_db()
    assert response.status_code == 302
    assert domain_data["user_a"].check_password(
        "Phase3A-Synthetic-Self-Replacement!"
    )


def test_superuser_can_change_another_users_password(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3a_password_admin",
        email="password-admin@phase3a.invalid",
        password="Phase3A-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    response = client.post(
        f"/company/user/{domain_data['user_b'].pk}/change_password/",
        {
            "password": "Phase3A-Synthetic-Admin-Replacement!",
            "password_confirmation": "Phase3A-Synthetic-Admin-Replacement!",
        },
    )
    domain_data["user_b"].refresh_from_db()
    platform_admin.refresh_from_db()
    assert response.status_code == 302
    assert domain_data["user_b"].check_password(
        "Phase3A-Synthetic-Admin-Replacement!"
    )
    assert platform_admin.check_password("Phase3A-Synthetic-Admin-Password!")


def test_staff_without_global_permission_cannot_change_other_password(
    client, domain_data, synthetic_password
):
    domain_data["user_a"].is_staff = True
    domain_data["user_a"].save(update_fields=["is_staff"])
    client.force_login(domain_data["user_a"])
    response = client.post(
        f"/company/user/{domain_data['user_b'].pk}/change_password/",
        {
            "password": "Phase3A-Unauthorized-Staff-Replacement!",
            "password_confirmation": "Phase3A-Unauthorized-Staff-Replacement!",
        },
    )
    domain_data["user_a"].refresh_from_db()
    domain_data["user_b"].refresh_from_db()
    assert response.status_code == 404
    assert domain_data["user_a"].check_password(synthetic_password)
    assert domain_data["user_b"].check_password(synthetic_password)


def test_password_change_nonexistent_id_returns_404(client, domain_data):
    client.force_login(domain_data["user_a"])
    missing_id = max(domain_data["user_a"].pk, domain_data["user_b"].pk) + 1000
    response = client.post(
        f"/company/user/{missing_id}/change_password/",
        {"password": "Synthetic-New!", "password_confirmation": "Synthetic-New!"},
    )
    assert response.status_code == 404


def test_anonymous_password_change_is_redirected_and_preserves_target(
    client, domain_data, synthetic_password
):
    response = client.post(
        f"/company/user/{domain_data['user_b'].pk}/change_password/",
        {
            "password": "Phase3A-Anonymous-Replacement!",
            "password_confirmation": "Phase3A-Anonymous-Replacement!",
        },
    )
    domain_data["user_b"].refresh_from_db()
    assert response.status_code == 302
    assert "signin" in response.url
    assert domain_data["user_b"].check_password(synthetic_password)


def test_csrf_exempt_inventory_is_empty():
    root = Path(__file__).resolve().parents[2]
    audited_files = [root / "company" / "views.py", root / "exam" / "views.py"]
    count = sum(
        line.strip() == "@csrf_exempt"
        for source in audited_files
        for line in source.read_text(encoding="utf-8").splitlines()
    )
    assert count == 0


def test_membership_write_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.post(
        "/company/membership/membership/",
        {
            "name": "PHASE2 UNAUTHORIZED CSRF PLAN",
            "description": "Synthetic CSRF probe",
            "cost": "30.00",
            "connections": 3,
        },
    )
    assert response.status_code == 403
    assert not Membership.objects.filter(name="PHASE2 UNAUTHORIZED CSRF PLAN").exists()


@pytest.mark.parametrize("catalog", ["country", "province", "city"])
def test_location_catalog_write_without_csrf_is_rejected(domain_data, catalog):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    if catalog == "country":
        endpoint = "/company/location/country/country/"
        payload = {"name": "PHASE2 CSRF COUNTRY"}
        query = Country.objects.filter(name="PHASE2 CSRF COUNTRY")
    elif catalog == "province":
        endpoint = "/company/location/province/province/"
        payload = {
            "name": "PHASE2 CSRF PROVINCE",
            "country": domain_data["country_a"].pk,
        }
        query = Province.objects.filter(name="PHASE2 CSRF PROVINCE")
    else:
        endpoint = "/company/location/city/city/"
        payload = {
            "name": "PHASE2 CSRF CITY",
            "country": domain_data["country_a"].pk,
            "province": domain_data["province_a"].pk,
        }
        query = City.objects.filter(name="PHASE2 CSRF CITY")
    response = csrf_client.post(endpoint, payload)
    assert response.status_code == 403
    assert not query.exists()


def test_exam_selection_write_without_csrf_is_rejected(domain_data, monkeypatch):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    response = csrf_client.post(
        "/exam/reports/examsSelect/",
        {
            "idExam": domain_data["exam_a"].pk,
            "diagnostic_general": "synthetic csrf probe",
            "select": [f"{domain_data['sample_a'].pk},False"],
            "diagnostic": ["synthetic csrf probe"],
        },
    )
    domain_data["sample_a"].refresh_from_db()
    assert response.status_code == 403
    assert domain_data["sample_a"].select is False


def test_exam_type_edit_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    original_name = domain_data["exam_type"].name
    response = csrf_client.post(
        f"/exam/type_exam/type_exam_edit/{domain_data['exam_type'].pk}/",
        {"name": "PHASE2 UNAUTHORIZED TYPE EDIT", "description": "Synthetic CSRF probe"},
    )
    domain_data["exam_type"].refresh_from_db()
    assert response.status_code == 403
    assert domain_data["exam_type"].name == original_name


@pytest.mark.media
def test_capture_write_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    before = ExamSample.objects.filter(patientexam=domain_data["exam_a"]).count()
    response = csrf_client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_a"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_a"].pk,
            "examvideo": _synthetic_rgb_data_url(),
        },
    )
    assert response.status_code == 403
    assert ExamSample.objects.filter(patientexam=domain_data["exam_a"]).count() == before


def test_video_stream_write_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.post(
        "/exam/stream/videoStream/",
        {
            "identification": "P2CSRFV001",
            "birthday": "2000-01-01",
            "full_name": "Synthetic CSRF Video Patient",
            "typeExam": domain_data["exam_type"].pk,
        },
    )
    assert response.status_code == 403
    assert not Patient.objects.filter(identification="P2CSRFV001").exists()


def test_stream_exam_write_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.post(
        "/exam/stream/streamExam/",
        {
            "identification": "P2CSRFS001",
            "birthday": "2000-01-01",
            "full_name": "Synthetic CSRF Stream Patient",
            "typeExam": domain_data["exam_type"].pk,
        },
    )
    assert response.status_code == 403
    assert not Patient.objects.filter(identification="P2CSRFS001").exists()


def test_password_change_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.post(
        f"/company/user/{domain_data['user_a'].pk}/change_password/",
        {"password": "Synthetic-New!", "password_confirmation": "Synthetic-New!"},
    )
    assert response.status_code == 403


def test_logout_without_csrf_is_rejected_and_preserves_session(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.post("/user/signout/")
    assert response.status_code == 403
    assert csrf_client.session["_auth_user_id"] == str(domain_data["user_a"].pk)


def test_exam_type_write_without_csrf_is_rejected(domain_data):
    csrf_client = Client(enforce_csrf_checks=True)
    csrf_client.force_login(domain_data["user_a"])
    response = csrf_client.post(
        "/exam/type_exam/type_exam/",
        {"name": "PHASE2 CSRF TYPE", "description": "Synthetic CSRF probe"},
    )
    assert response.status_code == 403
    assert not TypeExam.objects.filter(name="PHASE2 CSRF TYPE").exists()


def test_logout_with_valid_csrf_token_succeeds(domain_data):
    csrf_client, token = _csrf_client_with_token(domain_data)
    response = csrf_client.post(
        "/user/signout/",
        HTTP_X_CSRFTOKEN=token,
    )
    assert response.status_code == 302
    assert response.url == "/user/signin/"
    assert "_auth_user_id" not in csrf_client.session


@pytest.mark.parametrize("catalog", ["membership", "country", "province", "city"])
def test_catalog_mutation_with_valid_csrf_token_succeeds(domain_data, catalog):
    if catalog == "membership":
        endpoint = "/company/membership/membership/"
        payload = {
            "name": "PHASE3C VALID CSRF PLAN",
            "description": "Synthetic valid-token plan",
            "cost": "31.00",
            "connections": 3,
        }
        query = Membership.objects.filter(name="PHASE3C VALID CSRF PLAN")
    elif catalog == "country":
        endpoint = "/company/location/country/country/"
        payload = {"name": "PHASE3C VALID CSRF COUNTRY"}
        query = Country.objects.filter(name="PHASE3C VALID CSRF COUNTRY")
    elif catalog == "province":
        endpoint = "/company/location/province/province/"
        payload = {
            "name": "PHASE3C VALID CSRF PROVINCE",
            "country": domain_data["country_a"].pk,
        }
        query = Province.objects.filter(name="PHASE3C VALID CSRF PROVINCE")
    else:
        endpoint = "/company/location/city/city/"
        payload = {
            "name": "PHASE3C VALID CSRF CITY",
            "country": domain_data["country_a"].pk,
            "province": domain_data["province_a"].pk,
        }
        query = City.objects.filter(name="PHASE3C VALID CSRF CITY")

    csrf_client, token = _csrf_client_with_token(domain_data, endpoint)
    response = csrf_client.post(endpoint, payload, HTTP_X_CSRFTOKEN=token)
    assert response.status_code in {200, 302}
    assert query.exists()


def test_exam_selection_with_valid_csrf_token_succeeds(domain_data, monkeypatch):
    endpoint = "/exam/reports/examsSelect/"
    csrf_client, token = _csrf_client_with_token(
        domain_data, endpoint, {"idExam": domain_data["exam_a"].pk}
    )
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    response = csrf_client.post(
        endpoint,
        {
            "idExam": domain_data["exam_a"].pk,
            "diagnostic_general": "valid csrf diagnostic",
            "select": [f"{domain_data['sample_a'].pk},False"],
            "diagnostic": ["valid csrf sample diagnostic"],
        },
        HTTP_X_CSRFTOKEN=token,
    )
    domain_data["sample_a"].refresh_from_db()
    assert response.status_code == 302
    assert domain_data["sample_a"].select is True


def test_exam_type_edit_with_valid_csrf_token_succeeds(domain_data):
    endpoint = f"/exam/type_exam/type_exam_edit/{domain_data['exam_type'].pk}/"
    csrf_client, token = _csrf_client_with_token(domain_data, endpoint)
    response = csrf_client.post(
        endpoint,
        {
            "name": "PHASE3C VALID TYPE EDIT",
            "description": "Synthetic valid-token edit",
        },
        HTTP_X_CSRFTOKEN=token,
    )
    domain_data["exam_type"].refresh_from_db()
    assert response.status_code == 302
    assert domain_data["exam_type"].name == "PHASE3C VALID TYPE EDIT"


@pytest.mark.media
def test_capture_with_valid_csrf_header_succeeds(domain_data):
    csrf_client, token = _csrf_client_with_token(domain_data)
    before = ExamSample.objects.filter(patientexam=domain_data["exam_a"]).count()
    response = csrf_client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_a"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_a"].pk,
            "examvideo": _synthetic_rgb_data_url(),
        },
        HTTP_X_CSRFTOKEN=token,
    )
    assert response.status_code == 200
    assert ExamSample.objects.filter(patientexam=domain_data["exam_a"]).count() == before + 1


@pytest.mark.parametrize(
    ("endpoint", "identification"),
    [
        ("/exam/stream/videoStream/", "P3CCSRFV01"),
        ("/exam/stream/streamExam/", "P3CCSRFS01"),
    ],
)
def test_patient_exam_creation_with_valid_csrf_token_succeeds(
    domain_data, endpoint, identification
):
    csrf_client, token = _csrf_client_with_token(domain_data)
    response = csrf_client.post(
        endpoint,
        {
            "identification": identification,
            "birthday": "2000-01-01",
            "full_name": "Synthetic Valid CSRF Patient",
            "typeExam": domain_data["exam_type"].pk,
        },
        HTTP_X_CSRFTOKEN=token,
    )
    assert response.status_code == 200
    assert Patient.objects.filter(
        identification=identification, company=domain_data["company_a"]
    ).exists()
