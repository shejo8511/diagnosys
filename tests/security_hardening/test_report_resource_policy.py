"""Bounded synthetic checks of the policy used by the actual report renderer."""

from io import BytesIO
from pathlib import Path
import struct
import sys
from tempfile import TemporaryFile
import zlib

from django.conf import settings
from django.test import override_settings
from PIL import Image
from pypdf import PdfReader
import pytest
from xhtml2pdf import pisa
from xhtml2pdf.config.resources import RenderBudget, RenderLimitError, ResourceAccessError
from xhtml2pdf.files import getFile

from exam.reporting import render_pdf_bytes, report_resource_policy
from exam.services.reports import ReportGenerationError, generate_exam_report
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


LIMITS = {
    "max_resource_bytes": 20 * 1024 * 1024, "max_local_bytes": 20 * 1024 * 1024,
    "max_image_pixels": 25_000_000, "max_resources": 100, "max_total_bytes": 50 * 1024 * 1024,
    "max_fetch_seconds": 10, "max_render_seconds": 60, "max_document_bytes": 10 * 1024 * 1024,
    "max_depth": 200,
}


@pytest.fixture(autouse=True)
def synthetic_roots(tmp_path, settings):
    settings.BASE_DIR = tmp_path
    settings.MEDIA_ROOT = str(tmp_path / "media")
    settings.STATIC_ROOT = str(tmp_path / "static")
    settings.MEDIA_EXAM_USUARIOS_ROOT = str(tmp_path / "media/exams/usuarios")
    settings.EXAMS_SAMPLE_ROOT = settings.MEDIA_EXAM_USUARIOS_ROOT
    settings.PDF_SAVE_ROOT = settings.MEDIA_EXAM_USUARIOS_ROOT
    Path(settings.MEDIA_ROOT).mkdir()
    Path(settings.STATIC_ROOT).mkdir()
    return tmp_path


@pytest.fixture
def no_connections():
    state = {"active": True, "attempts": 0}

    def audit(event, args):
        if state["active"] and event in {"socket.connect", "socket.getaddrinfo"}:
            state["attempts"] += 1
            raise AssertionError("REPORT_RESOURCE_MUST_NOT_OPEN_NETWORK_CONNECTION")

    sys.addaudithook(audit)
    try:
        yield state
        assert state["attempts"] == 0
    finally:
        state["active"] = False


def _png(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (12, 8), (20, 40, 60)).save(path)
    return path


def _templates(html):
    return [{"BACKEND": "django.template.backends.django.DjangoTemplates", "OPTIONS": {
        "loaders": [("django.template.loaders.locmem.Loader", {"reports/reportExam01.html": html})],
    }}]


def test_exact_server_policy_and_only_media_root():
    policy = report_resource_policy()
    assert policy.base_dir == Path(settings.MEDIA_ROOT).resolve()
    assert policy.extra_roots == ()
    assert policy.roots == (Path(settings.MEDIA_ROOT).resolve(),)
    assert not any((policy.allow_remote, policy.allow_private_networks,
                    policy.allow_local_outside_base, policy.allow_remote_pdf_backgrounds))
    assert {key: getattr(policy, key) for key in LIMITS} == LIMITS


@pytest.mark.parametrize("relative", ["synthetic-logo.png", "logos/nested/synthetic-logo.png"])
def test_authorized_media_is_read_and_reaches_pdf(relative, no_connections):
    image = _png(Path(settings.MEDIA_ROOT) / relative)
    policy = report_resource_policy()
    assert getFile(image, policy=policy).getData() == image.read_bytes()
    with override_settings(TEMPLATES=_templates('<p>SYNTHETIC REPORT</p><img src="{{ image }}">')):
        data = render_pdf_bytes("reports/reportExam01.html", {"image": str(image)})
    reader = PdfReader(BytesIO(data))
    assert len(reader.pages) == 1 and "SYNTHETIC REPORT" in reader.pages[0].extract_text()
    objects = reader.pages[0]["/Resources"]["/XObject"].get_object().values()
    assert any(obj.get_object().get("/Subtype") == "/Image" for obj in objects)


@pytest.mark.parametrize("kind", ["outside", "traversal", "symlink", "file_uri", "source", "settings", "sqlite", "parent", "static"])
def test_unauthorized_local_resource_is_denied(kind, tmp_path):
    root = Path(settings.MEDIA_ROOT)
    outside = tmp_path / "synthetic-outside.bin"
    outside.write_bytes(b"synthetic private bytes")
    if kind == "traversal":
        target = root / ".." / outside.name
    elif kind == "symlink":
        target = root / "synthetic-escape.bin"
        target.symlink_to(outside)
    elif kind == "file_uri":
        target = outside.as_uri()
    elif kind in {"source", "settings"}:
        # Authorization is tested without reading application source contents.
        project = Path(__file__).resolve().parents[2]
        target = project / ("exam/reporting.py" if kind == "source" else "exam_core/settings.py")
    elif kind == "sqlite":
        target = tmp_path / "db.sqlite3"
        target.write_bytes(b"synthetic marker; not a database")
    elif kind == "parent":
        target = root.parent
    elif kind == "static":
        target = _png(Path(settings.STATIC_ROOT) / "synthetic-unused.png")
    else:
        target = outside
    policy = report_resource_policy()
    assert getFile(target, policy=policy).getData() is None
    if kind != "file_uri":
        with pytest.raises(ResourceAccessError):
            policy.check_path(target)
    assert outside.read_bytes() == b"synthetic private bytes"


@pytest.mark.parametrize("kind", ["empty", "relative", "missing", "file", "symlink", "project", "base", "home", "filesystem"])
def test_invalid_or_broad_configured_root_fails_closed(kind, tmp_path, settings):
    root = Path(settings.MEDIA_ROOT)
    if kind == "file":
        candidate = tmp_path / "synthetic-file"
        candidate.write_bytes(b"synthetic")
    elif kind == "symlink":
        candidate = tmp_path / "synthetic-link"
        candidate.symlink_to(root, target_is_directory=True)
    else:
        candidate = {"empty": "", "relative": "media", "missing": tmp_path / "absent",
                     "project": Path(__file__).resolve().parents[2], "base": tmp_path,
                     "home": Path.home(), "filesystem": Path("/")}[kind]
    settings.MEDIA_ROOT = str(candidate)
    with pytest.raises((ValueError, OSError)):
        report_resource_policy()
    assert render_pdf_bytes("unused-template.html", {}) is None


@pytest.mark.parametrize("url", [
    "http://example.invalid/synthetic", "https://example.invalid/synthetic", "http://localhost/synthetic",
    "http://127.0.0.1/synthetic", "http://[::1]/synthetic", "http://10.0.0.1/synthetic",
    "http://192.168.0.1/synthetic", "http://169.254.169.254/synthetic",
])
def test_remote_resource_denied_before_dns_or_connection(url, no_connections):
    policy = report_resource_policy()
    with pytest.raises(ResourceAccessError):
        policy.check_url(url)
    assert getFile(url, policy=policy).getData() is None


def test_redirect_source_and_private_target_are_both_denied(no_connections):
    # The local-only policy cannot open even the first redirecting connection.
    policy = report_resource_policy()
    for url in ("https://example.invalid/redirect", "http://169.254.169.254/synthetic-target"):
        assert getFile(url, policy=policy).getData() is None


def test_sparse_oversized_local_file_is_denied_before_read():
    policy = report_resource_policy()
    path = Path(settings.MEDIA_ROOT) / "synthetic-oversized.bin"
    with path.open("wb") as stream:
        stream.truncate(policy.max_local_bytes + 1)
    assert getFile(path, policy=policy).getData() is None


def test_image_pixel_limit_is_checked_before_pixel_decoding(caplog):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    # Header only; a pixel allocation would be incorrect for this fixture.
    header = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 5001, 5000, 8, 2, 0, 0, 0))
    header += chunk(b"IDAT", zlib.compress(b"\x00")) + chunk(b"IEND", b"")
    path = Path(settings.MEDIA_ROOT) / "synthetic-pixel-limit.png"
    path.write_bytes(header)
    decodes = []
    previous = sys.getprofile()

    def observe(frame, event, arg):
        if event == "call" and frame.f_code.co_name == "load" and "/PIL/" in frame.f_code.co_filename:
            decodes.append(True)

    try:
        sys.setprofile(observe)
        output = BytesIO()
        result = pisa.pisaDocument(BytesIO(f'<p>SYNTHETIC</p><img src="{path}">'.encode()), output,
                                   resource_policy=report_resource_policy())
    finally:
        sys.setprofile(previous)
    assert result.err == 0
    assert not decodes
    assert any("pixels" in record.getMessage() for record in caplog.records)
    assert "/XObject" not in PdfReader(BytesIO(output.getvalue())).pages[0]["/Resources"]


def test_resource_count_limit_uses_active_server_value():
    budget = RenderBudget(report_resource_policy())
    for index in range(100):
        budget.admit(index, "synthetic")
        budget.charge(index, 1, "synthetic")
    with pytest.raises(ResourceAccessError):
        budget.admit(100, "synthetic")
    assert len(budget.charged) == 100


def test_total_bytes_limit_uses_active_server_value_without_large_allocations():
    budget = RenderBudget(report_resource_policy())
    for index, size in enumerate((20 * 1024 * 1024, 20 * 1024 * 1024, 10 * 1024 * 1024)):
        budget.charge(index, size, "synthetic")
    with pytest.raises(ResourceAccessError):
        budget.charge(3, 1, "synthetic")
    assert budget.total_bytes == 50 * 1024 * 1024


def test_document_byte_limit_raises_render_limit_error():
    policy = report_resource_policy()
    with TemporaryFile(dir=settings.MEDIA_ROOT) as source:
        source.truncate(policy.max_document_bytes + 1)
        source.seek(0)
        with pytest.raises(RenderLimitError):
            pisa.pisaDocument(source, BytesIO(), resource_policy=policy)


def test_document_depth_limit_raises_render_limit_error():
    html = b"<div>" * 201 + b"SYNTHETIC" + b"</div>" * 201
    with pytest.raises(RenderLimitError):
        pisa.pisaDocument(BytesIO(html), BytesIO(), resource_policy=report_resource_policy())


@pytest.mark.django_db
@pytest.mark.parametrize("entry", ["service", "api"])
def test_render_limit_failure_is_safe_and_does_not_persist_report(domain_data, entry):
    exam = domain_data["exam_a"]
    actor = domain_data["user_a"]
    previous_url = exam.exam_url
    before = {str(path.relative_to(settings.MEDIA_ROOT)): path.read_bytes()
              for path in Path(settings.MEDIA_ROOT).rglob("*") if path.is_file()}
    html = "<div>" * 201 + "SYNTHETIC PRIVATE REPORT TEXT" + "</div>" * 201
    with override_settings(TEMPLATES=_templates(html)):
        if entry == "service":
            with pytest.raises(ReportGenerationError, match="renderer returned no content"):
                generate_exam_report(actor=actor, username=actor.username, exam_id=exam.pk)
        else:
            client = csrf_client(actor)
            response = json_request(client, "post", f"/api/v1/exams/{exam.pk}/report/", {}, csrf_token(client))
            assert_error(response, 409, "invalid_state")
            assert "SYNTHETIC PRIVATE REPORT TEXT" not in response.content.decode()
            assert str(settings.MEDIA_ROOT) not in response.content.decode()
    exam.refresh_from_db()
    assert exam.exam_url == previous_url
    after = {str(path.relative_to(settings.MEDIA_ROOT)): path.read_bytes()
             for path in Path(settings.MEDIA_ROOT).rglob("*") if path.is_file()}
    assert before == after
