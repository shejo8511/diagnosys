import base64
from io import BytesIO
from pathlib import Path

import pytest
from django.conf import settings
from PIL import Image

from patient.models import ExamSample


pytestmark = [
    pytest.mark.characterization,
    pytest.mark.django_db,
    pytest.mark.media,
    pytest.mark.integration,
]

def _synthetic_rgb_png():
    output = BytesIO()
    Image.new("RGB", (2, 2), color=(20, 40, 60)).save(output, format="PNG")
    return output.getvalue()


def _capture_payload(domain_data):
    return {
        "identification": domain_data["patient_a"].identification,
        "typeExam": domain_data["exam_type"].name,
        "idExam": domain_data["exam_a"].pk,
        "examvideo": "data:image/png;base64,"
        + base64.b64encode(_synthetic_rgb_png()).decode(),
    }


def test_capture_post_creates_sample_and_temporary_jpeg(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.post("/exam/guardar-captura/", _capture_payload(domain_data))
    assert response.status_code == 200
    assert response.json()["success"] is True
    sample = ExamSample.objects.filter(patientexam=domain_data["exam_a"]).exclude(
        pk=domain_data["sample_a"].pk
    ).get()
    assert sample.patientexam == domain_data["exam_a"]
    assert sample.company == domain_data["company_a"]
    stored_file = Path(settings.MEDIA_ROOT) / str(sample.sample_url).lstrip("/")
    assert stored_file.exists()
    assert stored_file.read_bytes().startswith(b"\xff\xd8\xff")


def test_capture_response_references_saved_sample_url(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.post("/exam/guardar-captura/", _capture_payload(domain_data))
    sample = ExamSample.objects.filter(patientexam=domain_data["exam_a"]).exclude(
        pk=domain_data["sample_a"].pk
    ).get()
    assert response.json()["imageUrl"] == sample.sample_url.url


def test_capture_get_returns_method_not_allowed_contract(client, domain_data):
    client.force_login(domain_data["user_a"])
    response = client.get("/exam/guardar-captura/")
    assert response.status_code == 405
    assert response.json() == {"error": "Método no permitido"}


def test_capture_requires_authenticated_session(client, domain_data):
    response = client.post("/exam/guardar-captura/", _capture_payload(domain_data))
    assert response.status_code == 302
    assert ExamSample.objects.filter(patientexam=domain_data["exam_a"]).count() == 1
