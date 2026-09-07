import base64
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image
from django.conf import settings
from django.core.exceptions import PermissionDenied

from exam.services.capture import capture_exam_sample
from exam.services.exams import get_or_create_patient_exam, local_exam_date, start_exam_session
from exam.services.reports import generate_exam_report
from exam.services.samples import update_exam_report_state
from patient.models import ExamSample, PatientExam


pytestmark = pytest.mark.django_db


def _encoded_png():
    output = BytesIO()
    Image.new("RGB", (2, 2), color=(20, 40, 60)).save(output, format="PNG")
    return "data:image/png;base64," + base64.b64encode(output.getvalue()).decode()


def _media_files():
    return {
        path.relative_to(settings.MEDIA_ROOT)
        for path in Path(settings.MEDIA_ROOT).rglob("*")
        if path.is_file()
    }


def test_start_exam_service_reuses_existing_graph(domain_data):
    session = start_exam_session(
        actor=domain_data["user_a"],
        identification=domain_data["patient_a"].identification,
        full_name=domain_data["patient_a"].full_name,
        birthday="1990-01-01",
        type_exam_id=domain_data["exam_type"].pk,
    )
    assert session.patient == domain_data["patient_a"]
    assert session.exam == domain_data["exam_a"]


def test_exam_creation_service_denies_foreign_company(domain_data):
    with pytest.raises(PermissionDenied):
        get_or_create_patient_exam(
            actor=domain_data["user_a"],
            patient_id=domain_data["patient_b"].pk,
            type_exam_id=domain_data["exam_type"].pk,
            company_id=domain_data["company_b"].pk,
        )
    assert PatientExam.objects.filter(company=domain_data["company_b"]).count() == 1


def test_report_state_service_updates_authorized_exam_and_sample(domain_data):
    update_exam_report_state(
        actor=domain_data["user_a"],
        exam_id=domain_data["exam_a"].pk,
        selected_sample_ids=[domain_data["sample_a"].pk],
        sample_diagnostics={domain_data["sample_a"].pk: "Phase6 finding"},
        diagnostic_general="Phase6 diagnostic",
    )
    domain_data["sample_a"].refresh_from_db()
    domain_data["exam_a"].refresh_from_db()
    assert domain_data["sample_a"].select is True
    assert domain_data["sample_a"].diagnostic == "Phase6 finding"
    assert domain_data["exam_a"].diagnostic_general == "Phase6 diagnostic"


def test_report_state_service_denies_mixed_sample_before_any_write(domain_data):
    with pytest.raises(ExamSample.DoesNotExist):
        update_exam_report_state(
            actor=domain_data["user_a"],
            exam_id=domain_data["exam_a"].pk,
            selected_sample_ids=[domain_data["sample_b"].pk],
            sample_diagnostics={domain_data["sample_b"].pk: "Must not persist"},
            diagnostic_general="Must not persist",
        )
    domain_data["exam_a"].refresh_from_db()
    domain_data["sample_b"].refresh_from_db()
    assert domain_data["exam_a"].diagnostic_general == ""
    assert domain_data["sample_b"].diagnostic == ""


def test_capture_service_authorizes_before_decoding(domain_data):
    before = _media_files()
    with pytest.raises(PatientExam.DoesNotExist):
        capture_exam_sample(
            actor=domain_data["user_a"],
            exam_id=domain_data["exam_b"].pk,
            identification=domain_data["patient_b"].identification,
            type_exam_name=domain_data["exam_type"].name,
            encoded_image="not-valid-base64",
        )
    assert _media_files() == before


def test_capture_service_returns_non_http_result_and_coherent_sample(domain_data):
    result = capture_exam_sample(
        actor=domain_data["user_a"],
        exam_id=domain_data["exam_a"].pk,
        identification=domain_data["patient_a"].identification,
        type_exam_name=domain_data["exam_type"].name,
        encoded_image=_encoded_png(),
    )
    assert result.sample.patientexam == domain_data["exam_a"]
    assert result.sample.company == domain_data["company_a"]
    assert result.image_path.read_bytes().startswith(b"\xff\xd8\xff")
    assert not hasattr(result, "status_code")


def test_report_service_returns_bytes_and_persists_current_path(domain_data):
    exam = domain_data["exam_a"]
    folder = Path(
        settings.MEDIA_EXAM_USUARIOS_ROOT,
        domain_data["user_a"].username,
        f"{exam.pk}_{domain_data['patient_a'].identification}_{domain_data['exam_type'].name}_{local_exam_date()}",
    )
    folder.mkdir(parents=True, exist_ok=True)
    result = generate_exam_report(
        actor=domain_data["user_a"],
        username=domain_data["user_a"].username,
        exam_id=exam.pk,
        renderer=lambda unused_template, unused_context: b"%PDF-1.4\nphase6\n%%EOF\n",
    )
    exam.refresh_from_db()
    assert result.content.startswith(b"%PDF-")
    assert result.path.is_file()
    assert exam.exam_url.endswith(result.filename)
    assert not hasattr(result, "status_code")
