from pathlib import Path

import pytest
from django.conf import settings

from patient.models import ExamSample, PatientExam
from tests.api.helpers import assert_error


pytestmark = [pytest.mark.django_db, pytest.mark.media]

SYNTHETIC_JPEG = b"\xff\xd8\xff\xe0phase8d-synthetic-jpeg\xff\xd9"


def _endpoint(exam_id, sample_id):
    return f"/api/v1/exams/{exam_id}/samples/{sample_id}/image/"


def _attach_jpeg(sample, filename):
    relative = Path("phase8d", filename)
    path = Path(settings.MEDIA_ROOT, relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(SYNTHETIC_JPEG)
    sample.sample_url = relative.as_posix()
    sample.save(update_fields=["sample_url"])
    return path


def _response_content(response):
    return b"".join(response.streaming_content) if response.streaming else response.content


def test_authorized_sample_image_has_private_headers_and_neutral_filename(
    domain_data, client
):
    _attach_jpeg(domain_data["sample_a"], "authorized.jpg")
    client.force_login(domain_data["user_a"])

    response = client.get(
        _endpoint(domain_data["exam_a"].pk, domain_data["sample_a"].pk)
    )

    assert response.status_code == 200
    assert response["Content-Type"] == "image/jpeg"
    assert response["Content-Length"] == str(len(SYNTHETIC_JPEG))
    assert response["Content-Disposition"] == 'inline; filename="sample-image.jpg"'
    assert response["Cache-Control"] == "private, no-store"
    assert response["Pragma"] == "no-cache"
    assert response["X-Content-Type-Options"] == "nosniff"
    assert _response_content(response) == SYNTHETIC_JPEG


def test_anonymous_sample_image_request_is_denied(domain_data, client):
    _attach_jpeg(domain_data["sample_a"], "anonymous-denied.jpg")

    response = client.get(
        _endpoint(domain_data["exam_a"].pk, domain_data["sample_a"].pk)
    )

    assert_error(response, 403, "authentication_required")
    assert SYNTHETIC_JPEG not in response.content


def test_cross_tenant_sample_image_request_is_neutral_404(domain_data, client):
    _attach_jpeg(domain_data["sample_b"], "cross-tenant-denied.jpg")
    client.force_login(domain_data["user_a"])

    response = client.get(
        _endpoint(domain_data["exam_b"].pk, domain_data["sample_b"].pk)
    )

    assert_error(response, 404, "not_found")
    assert SYNTHETIC_JPEG not in response.content


def test_same_tenant_exam_sample_mismatch_is_neutral_404(domain_data, client):
    other_exam = PatientExam.objects.create(
        patient=domain_data["patient_a"],
        type_exam=domain_data["exam_type"],
        company=domain_data["company_a"],
        date_exam=domain_data["exam_a"].date_exam,
        create_by=domain_data["user_a"],
        update_by=domain_data["user_a"],
    )
    other_sample = ExamSample.objects.create(
        name="nested-mismatch.jpg",
        patient=domain_data["patient_a"],
        type_exam=domain_data["exam_type"],
        patientexam=other_exam,
        company=domain_data["company_a"],
        url_folder_sample="/phase8d",
        sample_url="phase8d/nested-mismatch.jpg",
        save_date=domain_data["sample_a"].save_date,
        create_by=domain_data["user_a"],
        update_by=domain_data["user_a"],
    )
    client.force_login(domain_data["user_a"])

    response = client.get(
        _endpoint(domain_data["exam_a"].pk, other_sample.pk)
    )

    assert_error(response, 404, "not_found")


def test_missing_authorized_sample_file_is_neutral_404(domain_data, client):
    domain_data["sample_a"].sample_url = "phase8d/does-not-exist.jpg"
    domain_data["sample_a"].save(update_fields=["sample_url"])
    client.force_login(domain_data["user_a"])

    response = client.get(
        _endpoint(domain_data["exam_a"].pk, domain_data["sample_a"].pk)
    )

    assert_error(response, 404, "not_found")
