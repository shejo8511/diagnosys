import ast
from pathlib import Path

import pytest
from django.test import Client, override_settings
from django.urls import path


pytestmark = pytest.mark.security_baseline

SENSITIVE_SENTINELS = (
    "phase3d-synthetic-secret-value",
    "phase3d-synthetic-db-password",
    "Synthetic Patient Leakage Probe",
    "/phase3d/private/clinical/path",
)


def _synthetic_error(_request):
    raise RuntimeError(" ".join(SENSITIVE_SENTINELS))


urlpatterns = [path("synthetic-production-error/", _synthetic_error)]


@override_settings(
    DEBUG=False,
    ROOT_URLCONF=__name__,
    SECURE_SSL_REDIRECT=False,
)
def test_debug_false_unhandled_error_response_does_not_leak_sensitive_values():
    client = Client(raise_request_exception=False)
    response = client.get("/synthetic-production-error/")
    assert response.status_code == 500
    for sentinel in SENSITIVE_SENTINELS:
        assert sentinel.encode() not in response.content
    assert b"Traceback" not in response.content


def test_sensitive_modules_have_no_active_print_calls():
    project_root = Path(__file__).resolve().parents[2]
    relative_paths = [
        "user/views.py",
        "company/views.py",
        "patient/views.py",
        "exam/views.py",
    ]
    print_calls = []
    for relative_path in relative_paths:
        source_path = project_root / relative_path
        tree = ast.parse(source_path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "print"
            ):
                print_calls.append(f"{relative_path}:{node.lineno}")
    assert print_calls == []


def test_dead_celery_scaffold_is_absent():
    project_root = Path(__file__).resolve().parents[2]
    assert not (project_root / "exam_core/celery.py").exists()


@pytest.mark.django_db
def test_capture_internal_error_response_is_generic(client, domain_data, monkeypatch):
    internal_error = " ".join(SENSITIVE_SENTINELS)

    def fail_image_open(_stream):
        raise RuntimeError(internal_error)

    # Phase 6 moved image processing behind the HTTP-free capture service.
    # Keep exercising the same internal-error redaction boundary at its owner.
    monkeypatch.setattr("exam.services.capture.Image.open", fail_image_open)
    client.force_login(domain_data["user_a"])
    response = client.post(
        "/exam/guardar-captura/",
        {
            "identification": domain_data["patient_a"].identification,
            "typeExam": domain_data["exam_type"].name,
            "idExam": domain_data["exam_a"].pk,
            "examvideo": "data:image/png;base64,aGVsbG8=",
        },
    )
    assert response.status_code == 500
    assert response.json() == {
        "error": "Ocurrió un error al procesar la solicitud."
    }
    for sentinel in SENSITIVE_SENTINELS:
        assert sentinel.encode() not in response.content
