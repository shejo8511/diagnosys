"""Real PostgreSQL/PDF regressions for stable, tenant-authorized artifacts."""

import base64
from datetime import date
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

from django.conf import settings
from PIL import Image
from pypdf import PdfReader
import pytest

from exam.services.artifacts import (
    ArtifactReferenceError,
    resolve_exam_artifact_namespace,
    resolve_sample_resource_path,
)
from exam.services.capture import capture_exam_sample
from exam.services.reports import ReportGenerationError, generate_exam_report
from patient.models import PatientExam
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = [pytest.mark.django_db, pytest.mark.integration, pytest.mark.pdf, pytest.mark.media]


@pytest.fixture(autouse=True)
def synthetic_artifact_roots(tmp_path, settings):
    settings.BASE_DIR = tmp_path
    settings.MEDIA_ROOT = str(tmp_path / "media")
    settings.MEDIA_EXAM_USUARIOS_ROOT = str(tmp_path / "media/exams/usuarios")
    settings.EXAMS_SAMPLE_ROOT = settings.MEDIA_EXAM_USUARIOS_ROOT
    settings.PDF_SAVE_ROOT = settings.MEDIA_EXAM_USUARIOS_ROOT
    Path(settings.MEDIA_ROOT).mkdir()


def _image_bytes():
    output = BytesIO()
    Image.new("RGB", (13, 9), (20, 40, 60)).save(output, format="PNG")
    return output.getvalue()


def _assert_sample_in_pdf(content):
    reader = PdfReader(BytesIO(content))
    images = [obj.get_object() for page in reader.pages if "/XObject" in page["/Resources"]
              for obj in page["/Resources"]["/XObject"].values()]
    assert any(obj.get("/Subtype") == "/Image" and obj.get("/Width") == 13
               and obj.get("/Height") == 9 for obj in images)


def _report(data, **kwargs):
    actor = data["user_a"]
    return generate_exam_report(actor=actor, username=actor.username,
                                exam_id=data["exam_a"].pk, **kwargs)


def _update(data, payload):
    client = csrf_client(data["user_a"])
    token = csrf_token(client)
    endpoint = f"/api/v1/patients/{data['patient_a'].pk}/"
    etag = client.get(endpoint)["ETag"]
    response = json_request(client, "patch", endpoint, payload, token, HTTP_IF_MATCH=etag)
    assert response.status_code == 200
    assert response["ETag"] != etag
    return response


@pytest.fixture
def legacy_artifact(domain_data):
    """Persist the exact historical capture/report URL conventions, without discovery."""
    patient = domain_data["patient_a"]
    patient.identification = "OLD-ID"
    patient.save(update_fields=["identification"])
    exam = domain_data["exam_a"]
    folder = (f"{exam.pk}_OLD-ID_{domain_data['exam_type'].name}_2026-11-08")
    relative = Path("exams", "usuarios", domain_data["user_a"].username, folder)
    directory = Path(settings.MEDIA_ROOT) / relative
    directory.mkdir(parents=True, exist_ok=True)
    sample = domain_data["sample_a"]
    sample.name = "synthetic-legacy.png"
    sample.url_folder_sample = "/" + relative.as_posix()
    sample.sample_url = sample.url_folder_sample + "/" + sample.name
    sample.select = True
    sample.save()
    image = directory / sample.name
    image.write_bytes(_image_bytes())
    exam.exam_url = "/media/" + (relative / "synthetic-legacy.pdf").as_posix()
    exam.save(update_fields=["exam_url"])
    return domain_data, image, directory / "synthetic-legacy.pdf"


def test_identification_update_regenerates_real_pdf_with_same_legacy_image(legacy_artifact):
    data, image, output = legacy_artifact
    original = image.read_bytes()
    first = _report(data)
    _assert_sample_in_pdf(first.content)
    old_url = first.exam.exam_url
    _update(data, {"identification": "NEW-ID"})

    second = _report(data)

    _assert_sample_in_pdf(second.content)
    assert "NEW-ID" in PdfReader(BytesIO(second.content)).pages[0].extract_text()
    assert first.path == second.path == output
    assert second.exam.exam_url == old_url
    assert image.read_bytes() == original
    assert output.read_bytes() == second.content


def test_later_date_keeps_persisted_report_and_sample_paths(legacy_artifact, monkeypatch):
    data, image, output = legacy_artifact
    _report(data)
    monkeypatch.setattr("exam.services.exams.local_exam_date", lambda: date(2030, 1, 2))
    monkeypatch.setattr("exam.services.capture.local_exam_date", lambda: date(2030, 1, 2))
    later = _report(data)
    _assert_sample_in_pdf(later.content)
    assert later.path == output and image.is_file()


def test_renaming_exam_type_preserves_existing_artifacts(legacy_artifact):
    data, image, output = legacy_artifact
    first = _report(data)
    data["exam_type"].name = "RENAMED SYNTHETIC EXAM"
    data["exam_type"].save(update_fields=["name"])
    renamed = _report(data)
    _assert_sample_in_pdf(renamed.content)
    text = " ".join(PdfReader(BytesIO(renamed.content)).pages[0].extract_text().split())
    assert "RENAMED SYNTHETIC EXAM" in text
    assert renamed.path == first.path == output and image.is_file()


@pytest.mark.parametrize("payload", [{"full_name": "Synthetic changed name"}, {"birthday": "2000-03-04"}])
def test_other_mutable_patient_fields_do_not_change_artifact_identity(legacy_artifact, payload):
    data, image, output = legacy_artifact
    first = _report(data)
    _update(data, payload)
    changed = _report(data)
    _assert_sample_in_pdf(changed.content)
    assert changed.path == first.path == output and image.is_file()


def test_regeneration_overwrites_same_report_and_audit_failure_restores_bytes(legacy_artifact):
    data, image, output = legacy_artifact
    first = _report(data)
    _update(data, {"full_name": "Synthetic revised report content"})
    second = _report(data)
    assert first.path == second.path == output
    assert second.content != first.content and output.read_bytes() == second.content
    with patch("exam.services.reports.record_event", side_effect=RuntimeError("SYNTHETIC_AUDIT_FAILURE")):
        with pytest.raises(RuntimeError, match="SYNTHETIC_AUDIT_FAILURE"):
            _report(data)
    assert output.read_bytes() == second.content
    data["exam_a"].refresh_from_db()
    assert data["exam_a"].exam_url == second.exam.exam_url
    assert image.is_file()


def test_renderer_failure_preserves_previous_report_and_reference(legacy_artifact):
    data, image, output = legacy_artifact
    first = _report(data)
    with pytest.raises(ReportGenerationError, match="renderer returned no content"):
        _report(data, renderer=lambda *args: None)
    assert output.read_bytes() == first.content and image.is_file()
    data["exam_a"].refresh_from_db()
    assert data["exam_a"].exam_url == first.exam.exam_url


@pytest.mark.parametrize("report_first", [False, True])
def test_new_capture_and_report_share_immutable_namespace(domain_data, report_first):
    data = domain_data
    exam = data["exam_a"]
    assert not exam.exam_url
    if report_first:
        _report(data)
    captured = capture_exam_sample(
        actor=data["user_a"], exam_id=exam.pk,
        identification=data["patient_a"].identification, type_exam_name=data["exam_type"].name,
        encoded_image="data:image/png;base64," + base64.b64encode(_image_bytes()).decode(),
    )
    captured.sample.select = True
    captured.sample.save(update_fields=["select"])
    report = _report(data)
    _assert_sample_in_pdf(report.content)
    expected = Path(settings.MEDIA_EXAM_USUARIOS_ROOT) / f"company-{exam.company_id}" / f"exam-{exam.pk}"
    assert captured.image_path.parent == report.path.parent == expected
    assert report.path.name == "report.pdf"
    assert captured.sample.url_folder_sample == "/" + expected.relative_to(settings.MEDIA_ROOT).as_posix()
    assert resolve_sample_resource_path(report.exam, captured.sample) == captured.image_path
    _update(data, {"identification": "NEW-ID", "full_name": "Synthetic new name", "birthday": "2001-02-03"})
    assert _report(data).path == report.path


def test_new_capture_uses_existing_report_namespace_without_moving_legacy_image(legacy_artifact):
    data, image, output = legacy_artifact
    _report(data)
    _update(data, {"identification": "NEW-ID"})
    capture = capture_exam_sample(actor=data["user_a"], exam_id=data["exam_a"].pk,
        identification="NEW-ID", type_exam_name=data["exam_type"].name,
        encoded_image="data:image/png;base64," + base64.b64encode(_image_bytes()).decode())
    assert capture.image_path.parent == output.parent
    assert image.is_file()


def test_missing_sample_url_uses_only_persisted_folder_and_name(legacy_artifact):
    data, image, unused_output = legacy_artifact
    sample = data["sample_a"]
    sample.sample_url = ""
    sample.save(update_fields=["sample_url"])
    assert resolve_sample_resource_path(data["exam_a"], sample) == image
    _assert_sample_in_pdf(_report(data).content)


def test_missing_selected_sample_is_controlled_without_discovery_or_alternate_lookup(legacy_artifact):
    data, image, output = legacy_artifact
    previous = _report(data)
    sample = data["sample_a"]
    sample.sample_url = sample.url_folder_sample + "/missing.png"
    sample.save(update_fields=["sample_url"])
    with patch.object(Path, "glob", side_effect=AssertionError("NO_DISCOVERY")), \
         patch.object(Path, "rglob", side_effect=AssertionError("NO_DISCOVERY")), \
         patch.object(Path, "iterdir", side_effect=AssertionError("NO_DISCOVERY")):
        with pytest.raises(ReportGenerationError, match="artifacts are unavailable"):
            _report(data)
        client = csrf_client(data["user_a"])
        response = json_request(client, "post", f"/api/v1/exams/{data['exam_a'].pk}/report/", {}, csrf_token(client))
        assert_error(response, 409, "invalid_state")
    assert output.read_bytes() == previous.content
    assert image.is_file()  # Folder/name identifies an existing image, but is not a URL fallback.


def test_cross_tenant_denied_before_any_artifact_resolution(domain_data):
    actor = domain_data["user_b"]
    with patch("exam.services.reports.resolve_report_output_path", side_effect=AssertionError("NO_MEDIA_ACCESS")):
        with pytest.raises(PatientExam.DoesNotExist):
            generate_exam_report(actor=actor, username=actor.username, exam_id=domain_data["exam_a"].pk)


@pytest.mark.parametrize("reference", [
    "../../outside.png", "/media/exams/usuarios/../outside.png",
    "/media/exams/usuarios/%2e%2e/outside.png", "file:///tmp/synthetic.png",
    "http://127.0.0.1/synthetic.png", "http://10.0.0.1/synthetic.png",
    "http://[::1]/synthetic.png", "https://example.invalid/synthetic.png",
    "//example.invalid/synthetic.png", "/etc/passwd", "/media/db.sqlite3",
    "/media/exams/usuarios/db.sqlite3", "/media/exams/usuarios/source.py",
    "/media/exams/usuarios/private.key", "/media/exams/usuarios/private.pem",
])
def test_unsafe_persisted_sample_reference_fails_closed(legacy_artifact, reference):
    data, unused_image, unused_output = legacy_artifact
    sample = data["sample_a"]
    sample.sample_url = reference
    sample.save(update_fields=["sample_url"])
    with patch("socket.getaddrinfo", side_effect=AssertionError("NO_NETWORK")), \
         patch("socket.create_connection", side_effect=AssertionError("NO_NETWORK")):
        with pytest.raises(ReportGenerationError, match="artifacts are unavailable"):
            _report(data)


def test_sample_symlink_escape_fails_without_reading_target(legacy_artifact, tmp_path):
    data, image, unused_output = legacy_artifact
    outside = tmp_path / "synthetic-outside.png"
    outside.write_bytes(_image_bytes())
    image.unlink()
    image.symlink_to(outside)
    with pytest.raises(ReportGenerationError):
        _report(data)
    assert outside.read_bytes() == _image_bytes()


@pytest.mark.parametrize("kind", ["report", "capture", "directory"])
def test_new_artifact_symlink_cannot_redirect_writes(domain_data, tmp_path, kind):
    exam = domain_data["exam_a"]
    namespace = resolve_exam_artifact_namespace(exam)
    outside = tmp_path / "synthetic-protected"
    outside.mkdir()
    if kind == "directory":
        namespace.parent.mkdir(parents=True, exist_ok=True)
        namespace.symlink_to(outside, target_is_directory=True)
    else:
        namespace.mkdir(parents=True, exist_ok=True)
        target = outside / "synthetic.bin"
        target.write_bytes(b"unchanged synthetic bytes")
        (namespace / ("report.pdf" if kind == "report" else "sample-2.jpg")).symlink_to(target)
    if kind == "capture":
        with pytest.raises(ArtifactReferenceError):
            capture_exam_sample(actor=domain_data["user_a"], exam_id=exam.pk,
                identification=domain_data["patient_a"].identification,
                type_exam_name=domain_data["exam_type"].name,
                encoded_image="data:image/png;base64," + base64.b64encode(_image_bytes()).decode())
    else:
        with pytest.raises(ReportGenerationError):
            _report(domain_data)
    if kind != "directory":
        assert target.read_bytes() == b"unchanged synthetic bytes"


def test_incoherent_sample_graph_rejected_before_path_access(domain_data):
    with patch("exam.services.artifacts._reference_path", side_effect=AssertionError("NO_MEDIA_ACCESS")):
        with pytest.raises(ArtifactReferenceError, match="sample graph"):
            resolve_sample_resource_path(domain_data["exam_a"], domain_data["sample_b"])
