from io import BytesIO
from pathlib import Path
from types import SimpleNamespace

import pytest
from django.conf import settings
from PIL import Image
from pypdf import PdfReader

from exam.views import ReportExam01, dateNowEcuador, render_to_pdf


pytestmark = [
    pytest.mark.characterization,
    pytest.mark.django_db(transaction=True),
    pytest.mark.pdf,
    pytest.mark.media,
    pytest.mark.integration,
]


def _prepare_pdf_directory(domain_data):
    exam = domain_data["exam_a"]
    directory = (
        Path(settings.MEDIA_EXAM_USUARIOS_ROOT)
        / domain_data["user_a"].username
        / f"{exam.pk}_{domain_data['patient_a'].identification}_{domain_data['exam_type'].name}_{dateNowEcuador()}"
    )
    directory.mkdir(parents=True, exist_ok=True)
    # This is an existing historical report location, not a lookup hint.
    exam.exam_url = "/media/" + (directory / "synthetic-legacy.pdf").relative_to(settings.MEDIA_ROOT).as_posix()
    exam.save(update_fields=["exam_url"])
    return directory


def test_pdf_renderer_returns_nonempty_pdf_response(domain_data):
    response = render_to_pdf(
        "reports/reportExam01.html",
        domain_data["user_a"].pk,
        {
            "patient": domain_data["patient_a"],
            "patientExam": domain_data["exam_a"],
            "company": domain_data["company_a"],
            "nameTypeExam": domain_data["exam_type"].name,
            "sample_exam": [],
            "logo": "",
            "logoExam": "",
            "rutaImg": "",
        },
    )
    assert response.status_code == 200
    assert response["Content-Type"] == "application/pdf"
    assert response.content.startswith(b"%PDF-")
    assert len(response.content) > 100


def test_pdf_renderer_preserves_synthetic_text_page_and_image_contract(
    domain_data
):
    image_root = Path(settings.MEDIA_ROOT) / "synthetic-report-assets"
    image_root.mkdir(parents=True, exist_ok=True)
    image_path = image_root / "phase5-synthetic-sample.png"
    Image.new("RGB", (12, 8), color=(20, 40, 60)).save(image_path, format="PNG")
    sample = SimpleNamespace(
        name=image_path.name,
        diagnostic="PHASE5 SYNTHETIC FINDING",
        resource_path=image_path,
    )

    response = render_to_pdf(
        "reports/reportExam01.html",
        domain_data["user_a"].pk,
        {
            "patient": domain_data["patient_a"],
            "patientExam": domain_data["exam_a"],
            "company": domain_data["company_a"],
            "nameTypeExam": domain_data["exam_type"].name,
            "sample_exam": [sample],
            "logo": "",
            "logoExam": "",
        },
    )

    assert response.status_code == 200
    assert response.content.startswith(b"%PDF-")
    reader = PdfReader(BytesIO(response.content))
    assert len(reader.pages) == 1

    text = " ".join(reader.pages[0].extract_text().split())
    assert "INFORME ENDOSCÓPICO" in text
    assert domain_data["patient_a"].identification in text
    assert domain_data["patient_a"].full_name in text
    assert domain_data["exam_type"].name in text
    assert sample.diagnostic in text

    resources = reader.pages[0]["/Resources"].get_object()
    xobjects = resources["/XObject"].get_object()
    assert any(
        item.get_object().get("/Subtype") == "/Image" for item in xobjects.values()
    )


def test_report_flow_persists_nonempty_pdf_in_temporary_tree(domain_data):
    expected_directory = _prepare_pdf_directory(domain_data)
    response = ReportExam01.getPDF(
        domain_data["user_a"].pk,
        domain_data["user_a"].username,
        str(domain_data["exam_a"].pk),
    )
    domain_data["exam_a"].refresh_from_db()
    pdf_path = Path(str(settings.BASE_DIR) + domain_data["exam_a"].exam_url)
    assert response.status_code == 200
    assert response["Content-Type"] == "application/pdf"
    assert pdf_path.parent == expected_directory
    assert pdf_path.exists()
    assert pdf_path.stat().st_size > 100
    assert pdf_path.read_bytes().startswith(b"%PDF-")


def test_owner_can_open_generated_pdf_endpoint(client, domain_data):
    _prepare_pdf_directory(domain_data)
    ReportExam01.getPDF(
        domain_data["user_a"].pk,
        domain_data["user_a"].username,
        str(domain_data["exam_a"].pk),
    )
    client.force_login(domain_data["user_a"])
    response = client.get(f"/exam/abrir_pdf/{domain_data['exam_a'].pk}/")
    content = b"".join(response.streaming_content)
    assert response.status_code == 200
    assert response["Content-Type"] == "application/pdf"
    assert content.startswith(b"%PDF-")
