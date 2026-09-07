import base64
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image
from django.conf import settings

from patient.models import ExamSample
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def _encoded_image():
    output = BytesIO()
    Image.new("RGB", (2, 2), color=(15, 25, 35)).save(output, format="PNG")
    return "data:image/png;base64," + base64.b64encode(output.getvalue()).decode()


def _media_files():
    return {
        path.relative_to(settings.MEDIA_ROOT)
        for path in Path(settings.MEDIA_ROOT).rglob("*")
        if path.is_file()
    }


def test_capture_requires_csrf_without_writing(domain_data):
    client = csrf_client(domain_data["user_a"])
    before_files = _media_files()
    before_rows = ExamSample.objects.count()
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_a'].pk}/capture/",
        {"image": _encoded_image()},
    )
    assert_error(response, 403, "permission_denied")
    assert ExamSample.objects.count() == before_rows
    assert _media_files() == before_files


def test_cross_tenant_capture_authorizes_before_processing(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    before_files = _media_files()
    before_rows = ExamSample.objects.count()
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_b'].pk}/capture/",
        {"image": "data:image/png;base64,not-valid"},
        token,
    )
    assert_error(response, 404, "not_found")
    assert ExamSample.objects.count() == before_rows
    assert _media_files() == before_files


def test_capture_uses_service_and_returns_domain_resource(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_a'].pk}/capture/",
        {"image": _encoded_image()},
        token,
    )
    assert response.status_code == 201
    sample = ExamSample.objects.get(pk=response.json()["id"])
    assert sample.patientexam == domain_data["exam_a"]
    assert sample.company == domain_data["company_a"]
    assert "/api/v1/exams/" in response.json()["image_url"]
    assert "sample_url" not in response.json()


def test_invalid_capture_payload_has_validation_contract(domain_data):
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_a'].pk}/capture/",
        {"image": "not-a-data-url"},
        token,
    )
    assert_error(response, 400, "validation_error")
