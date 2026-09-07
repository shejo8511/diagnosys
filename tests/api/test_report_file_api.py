from pathlib import Path

import pytest
from django.conf import settings
from django.contrib.auth import get_user_model

from patient.models import PatientExam
from tests.api.helpers import assert_error


pytestmark = [pytest.mark.django_db, pytest.mark.media, pytest.mark.pdf]

SYNTHETIC_PDF = b"%PDF-1.4\n% Phase 8E synthetic report\n%%EOF\n"


def _endpoint(exam_id):
    return f"/api/v1/exams/{exam_id}/report/file/"


def _attach_pdf(exam, filename):
    relative = Path("phase8e", filename)
    path = Path(settings.MEDIA_ROOT, relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(SYNTHETIC_PDF)
    exam.exam_url = "/media/" + relative.as_posix()
    exam.save(update_fields=["exam_url"])
    return path


def _response_content(response):
    return b"".join(response.streaming_content) if response.streaming else response.content


def test_authorized_report_file_is_private_inline_and_read_only(domain_data, client):
    exam = domain_data["exam_a"]
    path = _attach_pdf(exam, "identifier-must-not-reach-browser.pdf")
    client.force_login(domain_data["user_a"])
    row_before = PatientExam.objects.values().get(pk=exam.pk)
    files_before = {
        item.relative_to(settings.MEDIA_ROOT): item.read_bytes()
        for item in Path(settings.MEDIA_ROOT).rglob("*")
        if item.is_file()
    }

    response = client.get(_endpoint(exam.pk))

    assert response.status_code == 200
    assert response["Content-Type"] == "application/pdf"
    assert response["Content-Length"] == str(len(SYNTHETIC_PDF))
    assert response["Content-Disposition"] == 'inline; filename="clinical-report.pdf"'
    assert response["Cache-Control"] == "private, no-store"
    assert response["Pragma"] == "no-cache"
    assert response["X-Content-Type-Options"] == "nosniff"
    assert "ETag" not in response
    assert "Last-Modified" not in response
    assert _response_content(response) == SYNTHETIC_PDF
    assert path.read_bytes() == SYNTHETIC_PDF
    assert PatientExam.objects.values().get(pk=exam.pk) == row_before
    assert {
        item.relative_to(settings.MEDIA_ROOT): item.read_bytes()
        for item in Path(settings.MEDIA_ROOT).rglob("*")
        if item.is_file()
    } == files_before


def test_anonymous_report_file_request_is_denied(domain_data, client):
    _attach_pdf(domain_data["exam_a"], "anonymous-denied.pdf")

    response = client.get(_endpoint(domain_data["exam_a"].pk))

    assert_error(response, 403, "authentication_required")
    assert SYNTHETIC_PDF not in response.content


def test_cross_tenant_report_file_request_is_neutral_404(domain_data, client):
    _attach_pdf(domain_data["exam_b"], "cross-tenant-denied.pdf")
    client.force_login(domain_data["user_a"])

    response = client.get(_endpoint(domain_data["exam_b"].pk))

    assert_error(response, 404, "not_found")
    assert SYNTHETIC_PDF not in response.content


def test_missing_report_file_is_neutral_404(domain_data, client):
    domain_data["exam_a"].exam_url = None
    domain_data["exam_a"].save(update_fields=["exam_url"])
    client.force_login(domain_data["user_a"])

    response = client.get(_endpoint(domain_data["exam_a"].pk))

    assert_error(response, 404, "not_found")


def test_missing_exam_report_file_is_neutral_404(domain_data, client):
    client.force_login(domain_data["user_a"])
    missing_id = max(domain_data["exam_a"].pk, domain_data["exam_b"].pk) + 1000

    response = client.get(_endpoint(missing_id))

    assert_error(response, 404, "not_found")


def test_superuser_report_file_scope_remains_platform_wide(domain_data, client):
    _attach_pdf(domain_data["exam_b"], "platform-scope.pdf")
    platform_admin = get_user_model().objects.create_superuser(
        username="phase8e_report_admin",
        email="report-admin@phase8e.invalid",
        password="Phase8E-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)

    response = client.get(_endpoint(domain_data["exam_b"].pk))

    assert response.status_code == 200
    assert _response_content(response) == SYNTHETIC_PDF


def test_report_file_rejects_traversal_storage_value(domain_data, client):
    outside = Path(settings.BASE_DIR, "phase8e-outside.pdf")
    outside.write_bytes(SYNTHETIC_PDF)
    domain_data["exam_a"].exam_url = "../../phase8e-outside.pdf"
    domain_data["exam_a"].save(update_fields=["exam_url"])
    client.force_login(domain_data["user_a"])

    response = client.get(_endpoint(domain_data["exam_a"].pk))

    assert_error(response, 404, "not_found")
    assert SYNTHETIC_PDF not in response.content
