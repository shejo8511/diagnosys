"""Synthetic contracts for the optional report logo; no resolver overrides."""

import base64
from datetime import date
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from django.conf import settings
from django.template.loader import get_template
from PIL import Image
from pypdf import PdfReader
import pytest
from reportlab.pdfgen.canvas import Canvas
from xhtml2pdf import pisa
from xhtml2pdf.config.resources import ResourceAccessError, ResourceAccessPolicy, default_policy
from xhtml2pdf.files import NetworkFileUri, getFile

from company.models import Company
from exam.reporting import render_pdf_bytes, report_resource_policy
from exam.services.exams import local_exam_date
from exam.services.reports import generate_exam_report


TEMPLATE = "reports/reportExam01.html"


def _png():
    output = BytesIO()
    Image.new("RGB", (12, 8), (20, 40, 60)).save(output, format="PNG")
    return output.getvalue()


EXAM_LOGO = "data:image/png;base64," + base64.b64encode(_png()).decode()


def _context(logo):
    return {
        "logo": logo,
        "logoExam": EXAM_LOGO,
        "company": SimpleNamespace(
            company_name="SYNTHETIC COMPANY", name="Synthetic", last_name="Clinician",
            address="Synthetic address", phone="0000000000",
            city=SimpleNamespace(name="Synthetic city"), country=SimpleNamespace(name="Synthetic country"),
            enable_custom_signature=False,
        ),
        "patient": SimpleNamespace(full_name="SYNTHETIC REPORT PERSON", identification="SYNTHETIC-ID", age=30),
        "patientExam": SimpleNamespace(date_exam=date(2026, 1, 1), diagnostic_general="SYNTHETIC FINDING"),
        "nameTypeExam": "SYNTHETIC EXAM", "sample_exam": [], "rutaImg": "",
    }


def _observed_render(context):
    html = get_template(TEMPLATE).render(context)
    calls = []

    def observe(uri, base):
        # Observe the public callback without remapping or authorizing resources.
        calls.append(uri)
        return uri

    output = BytesIO()
    result = pisa.pisaDocument(
        BytesIO(html.encode("utf-8")), output, encoding="utf-8", link_callback=observe,
        resource_policy=report_resource_policy(),
    )
    assert result.err == 0
    assert output.getvalue().startswith(b"%PDF-") and len(output.getvalue()) > 100
    return html, calls, PdfReader(BytesIO(output.getvalue()))


def _report_contract(reader):
    assert len(reader.pages) == 1
    text = " ".join(reader.pages[0].extract_text().split())
    assert all(value in text for value in ("INFORME ENDOSCÓPICO", "SYNTHETIC REPORT PERSON", "SYNTHETIC FINDING"))


@pytest.fixture
def report_media_directory():
    root = Path(settings.MEDIA_ROOT)
    assert root.is_relative_to(settings.BASE_DIR)
    root.mkdir(parents=True, exist_ok=True)
    return root


@pytest.fixture(autouse=True)
def configured_report_media(report_media_directory):
    """The isolated settings own this root, including for tests without a DB."""


@pytest.fixture
def local_report_assets(report_media_directory):
    with TemporaryDirectory(prefix="synthetic-report-assets-", dir=report_media_directory) as directory:
        yield Path(directory)


@pytest.mark.parametrize("kind", ["none", "empty_string", "empty_model_field"])
def test_absent_background_is_omitted_and_not_requested(kind):
    logo = {"none": None, "empty_string": "", "empty_model_field": Company().logo}[kind]
    assert not logo
    html, calls, reader = _observed_render(_context(logo))
    assert "background-image" not in html
    assert all(empty not in html for empty in ("url('')", 'url("")', "url()"))
    assert calls == [EXAM_LOGO]
    _report_contract(reader)
    actual = render_pdf_bytes(TEMPLATE, _context(logo))
    _report_contract(PdfReader(BytesIO(actual)))


@pytest.mark.parametrize("name", ["synthetic-logo.png", "another-synthetic-logo.png"])
def test_valid_background_declaration_and_image_are_preserved(local_report_assets, name):
    asset = local_report_assets / name
    asset.write_bytes(_png())
    html, calls, reader = _observed_render(_context(str(asset)))
    assert f"background-image: url('{asset}');" in html
    assert calls == [str(asset), str(asset), EXAM_LOGO]
    _report_contract(reader)
    # Company logo occurs in the background and header, plus the exam logo.
    assert reader.pages[0].get_contents().get_data().count(b" Do") == 3
    assert asset.read_bytes() == _png()


def test_nonempty_missing_background_is_still_resolved_and_warned(local_report_assets, caplog):
    missing = local_report_assets / "synthetic-missing.png"
    html, calls, reader = _observed_render(_context(str(missing)))
    assert f"background-image: url('{missing}');" in html
    assert calls == [str(missing), str(missing), EXAM_LOGO]
    assert any(record.levelname == "WARNING" and "image" in record.getMessage().lower()
               for record in caplog.records)
    assert not missing.exists()
    _report_contract(reader)


def test_whitespace_resource_is_not_reclassified_as_absent():
    html = get_template(TEMPLATE).render(_context("   "))
    assert "background-image: url('   ');" in html


@pytest.mark.django_db
@pytest.mark.parametrize("name", [None, "", "logos/synthetic-missing.png", "   "])
def test_service_normalizes_only_absent_model_logo(domain_data, name):
    company = domain_data["company_a"]
    company.logo = name
    company.save(update_fields=["logo"])
    exam = domain_data["exam_a"]
    actor = domain_data["user_a"]
    directory = Path(settings.MEDIA_EXAM_USUARIOS_ROOT, actor.username,
                     f"{exam.pk}_{exam.patient.identification}_{exam.type_exam.name}_{local_exam_date()}")
    directory.mkdir(parents=True, exist_ok=True)
    contexts = []

    def capture(template, context):
        assert template == TEMPLATE
        contexts.append(context)
        return b"%PDF-1.4\n% synthetic context-only test\n%%EOF\n"

    generate_exam_report(actor=actor, username=actor.username, exam_id=exam.pk, renderer=capture)
    assert len(contexts) == 1
    expected = f"{settings.MEDIA_ROOT}/{name}" if name else None
    assert contexts[0]["logo"] == expected
    html = get_template(TEMPLATE).render(contexts[0])
    if name:
        assert f"background-image: url('{expected}');" in html
    else:
        assert "background-image" not in html


def test_unrelated_valid_pdf_background_is_preserved(local_report_assets):
    background = local_report_assets / "synthetic-background.pdf"
    data = BytesIO()
    canvas = Canvas(data)
    canvas.drawString(50, 50, "SYNTHETIC BACKGROUND")
    canvas.save()
    background.write_bytes(data.getvalue())
    html = f"<style>@page {{background-image: url('{background}')}}</style><p>SYNTHETIC FOREGROUND</p>"
    output = BytesIO()
    result = pisa.pisaDocument(BytesIO(html.encode()), output, resource_policy=report_resource_policy())
    assert result.err == 0
    reader = PdfReader(BytesIO(output.getvalue()))
    assert len(reader.pages) == 1
    text = reader.pages[0].extract_text()
    assert "SYNTHETIC BACKGROUND" in text and "SYNTHETIC FOREGROUND" in text


def test_default_policy_denies_traversal_and_arbitrary_local_file(local_report_assets, tmp_path, caplog):
    outside = tmp_path / "synthetic-private.bin"
    outside.write_bytes(b"synthetic private bytes")
    policy = default_policy(local_report_assets)
    traversal = local_report_assets / ".." / "synthetic-outside-root.bin"
    for target in (traversal, outside):
        with pytest.raises(ResourceAccessError):
            policy.check_path(target)
        assert getFile(target, policy=policy).getData() is None
    assert any("Blocked by the resource policy" in record.getMessage() for record in caplog.records)
    assert outside.read_bytes() == b"synthetic private bytes"


@pytest.mark.parametrize("host", ["127.0.0.1", "10.0.0.1", "192.168.0.1", "169.254.169.254"])
def test_default_policy_denies_private_network_before_request(host, local_report_assets):
    url = f"http://{host}/synthetic-not-requested"
    policy = default_policy(local_report_assets)
    with pytest.raises(ResourceAccessError):
        policy.check_url(url)
    assert getFile(url, policy=policy).getData() is None


def test_redirect_target_is_checked_before_second_request(local_report_assets):
    class SyntheticRedirectTransport(NetworkFileUri):
        # A test-only transport: no HTTP connection, no upstream monkeypatch.
        def _request(self, uri):
            self.requests.append(uri)
            return None, False, "http://127.0.0.1/synthetic-private-target"

    public = "http://93.184.216.34/synthetic-redirect"
    resource = SyntheticRedirectTransport(public, None, policy=default_policy(local_report_assets))
    resource.requests = []
    with pytest.raises(ResourceAccessError):
        resource.get_httplib(public)
    assert resource.requests == [public]


def test_oversized_local_resource_is_denied(local_report_assets, caplog):
    asset = local_report_assets / "synthetic-oversized.bin"
    asset.write_bytes(b"x" * 33)
    policy = ResourceAccessPolicy(base_dir=local_report_assets, allow_remote=False,
                                  max_resource_bytes=32, max_local_bytes=32)
    assert getFile(asset, policy=policy).getData() is None
    assert any("Blocked by the resource policy" in record.getMessage() for record in caplog.records)


@pytest.mark.parametrize("root_setting", ["MEDIA_ROOT"])
def test_configured_report_asset_is_rendered_without_policy_override(root_setting):
    # settings_test confines these roots to its owned temporary filesystem.
    root = Path(getattr(settings, root_setting))
    assert root.is_relative_to(settings.BASE_DIR)
    with TemporaryDirectory(prefix="synthetic-report-", dir=_make_directory(root)) as directory:
        asset = Path(directory) / "synthetic-configured-logo.png"
        asset.write_bytes(_png())
        context = _context(str(asset))
        context["logoExam"] = ""
        result = render_pdf_bytes(TEMPLATE, context)
        reader = PdfReader(BytesIO(result))
        _report_contract(reader)
        resources = reader.pages[0]["/Resources"].get_object()
        assert "/XObject" in resources, "CONFIGURED_REPORT_ASSET_MISSING_FROM_PDF"
        images = [item.get_object() for item in resources["/XObject"].get_object().values()]
        assert any(item.get("/Subtype") == "/Image" for item in images)


def _make_directory(path):
    path.mkdir(parents=True, exist_ok=True)
    return path
