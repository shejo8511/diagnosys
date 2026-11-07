"""Fresh interpreters protect the report execution boundary and cold liveness."""

import json
import os
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
PROBE = r'''
import asyncio
import builtins
from io import BytesIO
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path.cwd()))
action = sys.argv[1]
import django
from django.db.backends.base.base import BaseDatabaseWrapper

if action != "authorized_report":
    def forbidden(*args, **kwargs):
        raise AssertionError("IMPORT_OR_LIVENESS_MUST_NOT_ACCESS_DATABASE")
    for method in ("connect", "ensure_connection", "cursor"):
        setattr(BaseDatabaseWrapper, method, forbidden)
django.setup()

def heavy_modules():
    return sorted(name for name in sys.modules if
        name.split(".")[0] in {"xhtml2pdf", "pyhanko", "pyhanko_certvalidator"}
        or name == "cryptography.hazmat.primitives.serialization.ssh")

assert not heavy_modules(), "PDF_STACK_LOADED_DURING_SETUP"
elapsed = None
if action == "health":
    from asgiref.testing import ApplicationCommunicator
    from exam_core.asgi import application
    async def cold_request():
        scope = {"type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1",
            "method": "GET", "scheme": "http", "path": "/health/live/",
            "raw_path": b"/health/live/", "query_string": b"",
            "headers": [(b"host", b"localhost")],
            "server": ("127.0.0.1", 8000), "client": ("127.0.0.1", 40000)}
        client = ApplicationCommunicator(application, scope)
        started = time.monotonic()
        try:
            await client.send_input({"type": "http.request", "body": b"", "more_body": False})
            start = await client.receive_output(timeout=3)
            assert start["type"] == "http.response.start" and start["status"] == 200
            body = b""
            while True:
                message = await client.receive_output(timeout=3)
                assert message["type"] == "http.response.body"
                body += message.get("body", b"")
                if not message.get("more_body", False):
                    break
            await client.wait(timeout=3)
            assert json.loads(body) == {"status": "ok"}
            assert client.future.done() and not client.future.cancelled()
            duration = time.monotonic() - started
            assert duration <= 3, "COLD_HEALTH_EXCEEDED_THREE_SECONDS"
            return duration
        finally:
            client.stop(exceptions=False)
    elapsed = asyncio.run(cold_request())
else:
    started = time.monotonic()
    import exam_core.urls
    elapsed = time.monotonic() - started
    assert elapsed <= 3, "COLD_URLCONF_EXCEEDED_THREE_SECONDS"
    assert not heavy_modules(), "URLCONF_IMPORTED_PDF_STACK"
    if action.startswith("patient_"):
        from django.urls import resolve
        path = "/api/v1/patients/" if action == "patient_list" else "/api/v1/patients/1/"
        match = resolve(path)
        assert match.func.view_class.__module__ == "patient.api.views"
        if action == "patient_update":
            assert callable(match.func.view_class.patch)
    elif action == "import_error":
        from exam.reporting import render_pdf_bytes
        original_import = builtins.__import__
        def deny_pdf(name, *args, **kwargs):
            if name == "xhtml2pdf":
                raise ModuleNotFoundError("SYNTHETIC_PDF_IMPORT_FAILURE")
            return original_import(name, *args, **kwargs)
        builtins.__import__ = deny_pdf
        try:
            render_pdf_bytes("unused.html", {})
        except ModuleNotFoundError as error:
            assert str(error) == "SYNTHETIC_PDF_IMPORT_FAILURE"
        else:
            raise AssertionError("PDF_IMPORT_ERROR_WAS_SWALLOWED")
        finally:
            builtins.__import__ = original_import
    elif action == "authorized_report":
        from django.conf import settings
        from django.contrib.auth import get_user_model
        from exam.services.exams import local_exam_date
        from exam.services.reports import generate_exam_report
        from patient.models import PatientExam
        actor = get_user_model().objects.get(pk=int(sys.argv[2]))
        exam = PatientExam.objects.get(pk=int(sys.argv[3]))
        directory = Path(settings.MEDIA_EXAM_USUARIOS_ROOT, actor.username,
            f"{exam.pk}_{exam.patient.identification}_{exam.type_exam.name}_{local_exam_date()}")
        directory.mkdir(parents=True, exist_ok=True)
        assert not heavy_modules()
        result = generate_exam_report(actor=actor, username=actor.username, exam_id=exam.pk)
        assert "xhtml2pdf" in sys.modules
        # Signing is optional upstream; an unsigned report must keep it lazy.
        assert "pyhanko" not in sys.modules and "pyhanko_certvalidator" not in sys.modules
        assert result.content.startswith(b"%PDF-") and len(result.content) > 100
        assert result.path.read_bytes() == result.content
        assert result.path.is_relative_to(settings.BASE_DIR)
        exam.refresh_from_db()
        assert Path(str(settings.BASE_DIR) + exam.exam_url) == result.path
        from pypdf import PdfReader
        assert len(PdfReader(BytesIO(result.content)).pages) == 1
    else:
        assert action == "urlconf"
if action != "authorized_report":
    assert not heavy_modules(), "NON_REPORT_PATH_IMPORTED_PDF_STACK"
print(json.dumps({"status": "PASS", "action": action, "cold_seconds": elapsed,
                  "report_stack_loaded": bool(heavy_modules())}))
'''


def _fresh_probe(action, *identifiers):
    result = subprocess.run(
        [sys.executable, "-B", "-c", PROBE, action, *map(str, identifiers)],
        cwd=ROOT,
        env=os.environ.copy(),
        capture_output=True,
        text=True,
        timeout=30,
    )
    # Never include captured report contents, paths or database settings in errors.
    assert result.returncode == 0, f"Fresh-process {action} probe failed"
    rows = [json.loads(line) for line in result.stdout.splitlines() if line.startswith('{"status":')]
    assert len(rows) == 1 and rows[0]["status"] == "PASS"
    return rows[0]


@pytest.mark.parametrize("action", ["urlconf", "health", "patient_list", "patient_detail", "patient_update"])
def test_non_report_cold_path_does_not_import_pdf_stack(action):
    assert _fresh_probe(action)["report_stack_loaded"] is False


def test_report_import_error_propagates_at_execution_boundary():
    assert _fresh_probe("import_error")["report_stack_loaded"] is False


@pytest.mark.django_db(transaction=True)
@pytest.mark.pdf
def test_fresh_authorized_report_loads_renderer_and_preserves_pdf(domain_data):
    row = _fresh_probe("authorized_report", domain_data["user_a"].pk, domain_data["exam_a"].pk)
    assert row["report_stack_loaded"] is True
