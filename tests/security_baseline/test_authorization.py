import base64
from io import BytesIO
from pathlib import Path

import pytest
from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image

from patient.models import ExamSample, Patient, PatientExam


pytestmark = [pytest.mark.security_baseline, pytest.mark.django_db]

DENIED = {403, 404}
def _synthetic_rgb_png():
    output = BytesIO()
    Image.new("RGB", (2, 2), color=(20, 40, 60)).save(output, format="PNG")
    return output.getvalue()


def _temporary_media_files():
    return {
        path.relative_to(settings.MEDIA_ROOT)
        for path in Path(settings.MEDIA_ROOT).rglob("*")
        if path.is_file()
    }


def test_user_cannot_consult_other_company_edit_resource(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(f"/company/company_edit/{domain_data['company_b'].pk}/")
    assert response.status_code in DENIED


def test_user_cannot_edit_other_company_or_user(client, domain_data):
    client.force_login(domain_data["user_a"])
    original_company_name = domain_data["company_b"].company_name
    original_email = domain_data["user_b"].email
    logo = SimpleUploadedFile(
        "synthetic.png", _synthetic_rgb_png(), content_type="image/png"
    )
    response = client.post(
        f"/company/company_edit/{domain_data['company_b'].pk}/",
        {
            "company_name": "UNAUTHORIZED SYNTHETIC EDIT",
            "identification": domain_data["company_b"].identification,
            "identification_type": domain_data["company_b"].identification_type,
            "name": domain_data["company_b"].name,
            "last_name": domain_data["company_b"].last_name,
            "phone": domain_data["company_b"].phone,
            "address": domain_data["company_b"].address,
            "logo": logo,
            "country": domain_data["country_b"].pk,
            "province": domain_data["province_b"].pk,
            "city": domain_data["city_b"].pk,
            "username": domain_data["user_b"].username,
            "email": "unauthorized-edit@phase2.invalid",
            "first_name": domain_data["user_b"].first_name,
            "last_name": domain_data["user_b"].last_name,
        },
    )
    domain_data["company_b"].refresh_from_db()
    domain_data["user_b"].refresh_from_db()
    assert response.status_code in DENIED
    assert domain_data["company_b"].company_name == original_company_name
    assert domain_data["user_b"].email == original_email


def test_anonymous_actor_is_redirected_from_company_edit(client, domain_data):
    response = client.get(f"/company/company_edit/{domain_data['company_a'].pk}/")
    assert response.status_code == 302
    assert "signin" in response.url


def test_user_can_update_own_company_and_user(client, domain_data):
    client.force_login(domain_data["user_a"])
    logo = SimpleUploadedFile(
        "synthetic-own.png", _synthetic_rgb_png(), content_type="image/png"
    )
    response = client.post(
        f"/company/company_edit/{domain_data['company_a'].pk}/",
        {
            "company_name": "PHASE3A COMPANY A UPDATED",
            "identification": domain_data["company_a"].identification,
            "identification_type": domain_data["company_a"].identification_type,
            "name": domain_data["company_a"].name,
            "last_name": domain_data["company_a"].last_name,
            "phone": domain_data["company_a"].phone,
            "address": domain_data["company_a"].address,
            "logo": logo,
            "country": domain_data["country_a"].pk,
            "province": domain_data["province_a"].pk,
            "city": domain_data["city_a"].pk,
            "username": domain_data["user_a"].username,
            "email": "updated-user-a@phase3a.invalid",
            "first_name": domain_data["user_a"].first_name,
            "last_name": domain_data["user_a"].last_name,
        },
    )
    domain_data["company_a"].refresh_from_db()
    domain_data["user_a"].refresh_from_db()
    assert response.status_code == 302
    assert domain_data["company_a"].company_name == "PHASE3A COMPANY A UPDATED"
    assert domain_data["user_a"].email == "updated-user-a@phase3a.invalid"


def test_staff_without_global_permission_cannot_access_other_company(client, domain_data):
    domain_data["user_a"].is_staff = True
    domain_data["user_a"].save(update_fields=["is_staff"])
    client.force_login(domain_data["user_a"])
    response = client.get(f"/company/company_edit/{domain_data['company_b'].pk}/")
    assert response.status_code == 404


def test_superuser_can_access_company_for_platform_administration(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3a_platform_admin",
        email="platform-admin@phase3a.invalid",
        password="Phase3A-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    response = client.get(f"/company/company_edit/{domain_data['company_b'].pk}/")
    assert response.status_code == 200
    assert response.context["company"] == domain_data["company_b"]


def test_company_edit_nonexistent_id_returns_404(client, domain_data):
    client.force_login(domain_data["user_a"])
    missing_id = max(domain_data["company_a"].pk, domain_data["company_b"].pk) + 1000
    response = client.get(f"/company/company_edit/{missing_id}/")
    assert response.status_code == 404


def test_user_cannot_query_other_company_patient_via_search(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(
        "/patient/search_patient_ajax/",
        {"identification": domain_data["patient_b"].identification},
    )
    assert response.status_code == 200
    assert response.json() == {"success": False}


def test_user_patient_listing_excludes_other_company_patient(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/patient/list_patients/")
    assert domain_data["exam_b"] not in list(response.context["listPatientExam"])


def test_user_exam_listing_excludes_other_company_exam(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/exam/stream/listExams/")
    assert domain_data["exam_b"] not in list(response.context["page"].object_list)


def test_user_cannot_consult_other_company_exam_detail(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(f"/exam/stream/detailExams/{domain_data['exam_b'].pk}/")
    assert response.status_code in DENIED
    assert domain_data["patient_b"].full_name.encode() not in response.content


def test_user_cannot_select_other_company_sample(client, domain_data, monkeypatch):
    client.force_login(domain_data["user_a"])
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    response = client.post(
        "/exam/reports/examsSelect/",
        {
            "idExam": domain_data["exam_b"].pk,
            "diagnostic_general": "unauthorized synthetic diagnostic",
            "select": [f"{domain_data['sample_b'].pk},False"],
            "diagnostic": ["unauthorized synthetic sample diagnostic"],
        },
    )
    domain_data["sample_b"].refresh_from_db()
    domain_data["exam_b"].refresh_from_db()
    assert response.status_code in DENIED
    assert domain_data["sample_b"].select is False
    assert domain_data["sample_b"].diagnostic == ""
    assert domain_data["exam_b"].diagnostic_general == ""


@pytest.mark.media
def test_user_cannot_create_sample_against_other_company_exam(client, domain_data):
    client.force_login(domain_data["user_a"])
    before = ExamSample.objects.filter(patientexam=domain_data["exam_b"]).count()
    files_before = _temporary_media_files()
    response = client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_a"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_b"].pk,
            "examvideo": "data:image/png;base64,"
            + base64.b64encode(_synthetic_rgb_png()).decode(),
        },
    )
    assert response.status_code in DENIED
    assert ExamSample.objects.filter(patientexam=domain_data["exam_b"]).count() == before
    assert _temporary_media_files() == files_before


def test_patient_and_exam_creation_derive_company_from_authenticated_actor(
    client, domain_data
):
    client.force_login(domain_data["user_a"])
    response = client.post(
        "/exam/stream/streamExam/",
        {
            "identification": "P3BPAT0003",
            "birthday": "2000-03-04",
            "full_name": "Synthetic Phase3B Patient",
            "typeExam": domain_data["exam_type"].pk,
            "patient_id": domain_data["patient_b"].pk,
            "company": domain_data["company_b"].pk,
            "company_id": domain_data["company_b"].pk,
        },
    )
    patient = Patient.objects.get(identification="P3BPAT0003")
    exam = PatientExam.objects.get(patient=patient)
    assert response.status_code == 200
    assert patient.company == domain_data["company_a"]
    assert exam.company == domain_data["company_a"]
    assert not Patient.objects.filter(
        identification="P3BPAT0003", company=domain_data["company_b"]
    ).exists()


def test_staff_without_global_permission_cannot_read_other_exam(client, domain_data):
    domain_data["user_a"].is_staff = True
    domain_data["user_a"].save(update_fields=["is_staff"])
    client.force_login(domain_data["user_a"])
    response = client.get(f"/exam/stream/detailExams/{domain_data['exam_b'].pk}/")
    assert response.status_code == 404


def test_superuser_can_read_exam_for_platform_administration(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3b_exam_admin",
        email="phase3b-exam-admin@phase3b.invalid",
        password="Phase3B-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    response = client.get(f"/exam/stream/detailExams/{domain_data['exam_b'].pk}/")
    assert response.status_code == 200
    assert response.context["datailPatient"] == domain_data["patient_b"]


def test_superuser_can_search_patient_for_platform_administration(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3b_patient_admin",
        email="phase3b-patient-admin@phase3b.invalid",
        password="Phase3B-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    response = client.get(
        "/patient/search_patient_ajax/",
        {"identification": domain_data["patient_b"].identification},
    )
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["full_name"] == domain_data["patient_b"].full_name


def test_exam_detail_nonexistent_id_returns_404(client, domain_data):
    client.force_login(domain_data["user_a"])
    missing_id = max(domain_data["exam_a"].pk, domain_data["exam_b"].pk) + 1000
    response = client.get(f"/exam/stream/detailExams/{missing_id}/")
    assert response.status_code == 404


def test_anonymous_exam_detail_redirects_to_login(client, domain_data):
    response = client.get(f"/exam/stream/detailExams/{domain_data['exam_a'].pk}/")
    assert response.status_code == 302
    assert "signin" in response.url


def test_user_cannot_mix_own_exam_with_other_company_sample(
    client, domain_data, monkeypatch
):
    client.force_login(domain_data["user_a"])
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    response = client.post(
        "/exam/reports/examsSelect/",
        {
            "idExam": domain_data["exam_a"].pk,
            "diagnostic_general": "must not persist",
            "select": [f"{domain_data['sample_b'].pk},False"],
            "diagnostic": ["must not persist"],
        },
    )
    domain_data["sample_b"].refresh_from_db()
    domain_data["exam_a"].refresh_from_db()
    assert response.status_code == 404
    assert domain_data["sample_b"].select is False
    assert domain_data["sample_b"].diagnostic == ""
    assert domain_data["exam_a"].diagnostic_general == ""


def test_user_can_view_own_exam_samples_for_selection(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(
        "/exam/reports/examsSelect/", {"idExam": domain_data["exam_a"].pk}
    )
    assert response.status_code == 200
    assert response.context["idExam"] == str(domain_data["exam_a"].pk)
    assert list(response.context["listSamplesExam"]) == [domain_data["sample_a"]]


def test_user_cannot_view_other_company_exam_samples(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get(
        "/exam/reports/examsSelect/", {"idExam": domain_data["exam_b"].pk}
    )
    assert response.status_code == 404
    assert domain_data["patient_b"].full_name.encode() not in response.content


def test_exam_sample_selection_nonexistent_exam_returns_404(client, domain_data):
    client.force_login(domain_data["user_a"])
    missing_id = max(domain_data["exam_a"].pk, domain_data["exam_b"].pk) + 1000
    response = client.get("/exam/reports/examsSelect/", {"idExam": missing_id})
    assert response.status_code == 404


def test_user_can_update_own_exam_and_sample(client, domain_data, monkeypatch):
    client.force_login(domain_data["user_a"])
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    response = client.post(
        "/exam/reports/examsSelect/",
        {
            "idExam": domain_data["exam_a"].pk,
            "diagnostic_general": "authorized synthetic diagnostic",
            "select": [f"{domain_data['sample_a'].pk},False"],
            "diagnostic": ["authorized synthetic sample diagnostic"],
        },
    )
    domain_data["sample_a"].refresh_from_db()
    domain_data["exam_a"].refresh_from_db()
    assert response.status_code == 302
    assert domain_data["sample_a"].select is True
    assert domain_data["sample_a"].diagnostic == "authorized synthetic sample diagnostic"
    assert domain_data["exam_a"].diagnostic_general == "authorized synthetic diagnostic"


def test_superuser_can_update_sample_for_platform_administration(
    client, domain_data, django_user_model, monkeypatch
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3b_sample_admin",
        email="phase3b-sample-admin@phase3b.invalid",
        password="Phase3B-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    response = client.post(
        "/exam/reports/examsSelect/",
        {
            "idExam": domain_data["exam_b"].pk,
            "diagnostic_general": "authorized platform diagnostic",
            "select": [f"{domain_data['sample_b'].pk},False"],
            "diagnostic": ["authorized platform sample diagnostic"],
        },
    )
    domain_data["sample_b"].refresh_from_db()
    assert response.status_code == 302
    assert domain_data["sample_b"].select is True
    assert domain_data["sample_b"].diagnostic == "authorized platform sample diagnostic"


def test_nonexistent_sample_id_denies_entire_exam_update(
    client, domain_data, monkeypatch
):
    client.force_login(domain_data["user_a"])
    monkeypatch.setattr("exam.views.ReportExam01.getPDF", lambda *args, **kwargs: None)
    missing_id = max(domain_data["sample_a"].pk, domain_data["sample_b"].pk) + 1000
    response = client.post(
        "/exam/reports/examsSelect/",
        {
            "idExam": domain_data["exam_a"].pk,
            "diagnostic_general": "must not persist",
            "select": [f"{missing_id},False"],
            "diagnostic": ["must not persist"],
        },
    )
    domain_data["exam_a"].refresh_from_db()
    assert response.status_code == 404
    assert domain_data["exam_a"].diagnostic_general == ""


@pytest.mark.media
def test_capture_rejects_nested_patient_mismatch_before_processing(
    client, domain_data
):
    client.force_login(domain_data["user_a"])
    rows_before = ExamSample.objects.count()
    files_before = _temporary_media_files()
    response = client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_b"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_a"].pk,
            "examvideo": "not-valid-base64",
        },
    )
    assert response.status_code == 404
    assert ExamSample.objects.count() == rows_before
    assert _temporary_media_files() == files_before


@pytest.mark.media
def test_capture_nonexistent_exam_denied_before_image_processing(client, domain_data):
    client.force_login(domain_data["user_a"])
    rows_before = ExamSample.objects.count()
    files_before = _temporary_media_files()
    missing_id = max(domain_data["exam_a"].pk, domain_data["exam_b"].pk) + 1000
    response = client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_a"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": missing_id,
            "examvideo": "not-valid-base64",
        },
    )
    assert response.status_code == 404
    assert ExamSample.objects.count() == rows_before
    assert _temporary_media_files() == files_before


@pytest.mark.media
def test_authorized_capture_creates_coherent_sample_and_file(client, domain_data):
    client.force_login(domain_data["user_a"])
    rows_before = ExamSample.objects.count()
    files_before = _temporary_media_files()
    response = client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_a"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_a"].pk,
            "examvideo": "data:image/png;base64,"
            + base64.b64encode(_synthetic_rgb_png()).decode(),
        },
    )
    sample = ExamSample.objects.latest("pk")
    assert response.status_code == 200
    assert ExamSample.objects.count() == rows_before + 1
    assert (sample.patient, sample.patientexam, sample.company) == (
        domain_data["patient_a"],
        domain_data["exam_a"],
        domain_data["company_a"],
    )
    assert len(_temporary_media_files() - files_before) == 1


@pytest.mark.media
def test_superuser_can_capture_for_platform_administration(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3b_capture_admin",
        email="phase3b-capture-admin@phase3b.invalid",
        password="Phase3B-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    rows_before = ExamSample.objects.filter(patientexam=domain_data["exam_b"]).count()
    response = client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_b"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_b"].pk,
            "examvideo": "data:image/png;base64,"
            + base64.b64encode(_synthetic_rgb_png()).decode(),
        },
    )
    sample = ExamSample.objects.latest("pk")
    assert response.status_code == 200
    assert ExamSample.objects.filter(patientexam=domain_data["exam_b"]).count() == rows_before + 1
    assert (sample.patient, sample.patientexam, sample.company) == (
        domain_data["patient_b"],
        domain_data["exam_b"],
        domain_data["company_b"],
    )
