from pathlib import Path

import pytest
from django.conf import settings
from django.http import Http404


pytestmark = [pytest.mark.security_baseline, pytest.mark.django_db, pytest.mark.media]

DENIED = {403, 404}
SYNTHETIC_PDF = b"%PDF-1.4\n% synthetic Phase 2 private PDF\n%%EOF\n"
SYNTHETIC_MEDIA = b"synthetic Phase 3C private image bytes"


def _attach_private_pdf(exam, filename):
    path = Path(settings.MEDIA_ROOT) / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(SYNTHETIC_PDF)
    exam.exam_url = f"/media/{filename}"
    exam.save(update_fields=["exam_url"])
    return path


def _attach_private_sample(sample, filename):
    path = Path(settings.MEDIA_ROOT) / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(SYNTHETIC_MEDIA)
    sample.sample_url = filename
    sample.save(update_fields=["sample_url"])
    return path


def _response_content(response):
    return b"".join(response.streaming_content) if response.streaming else response.content


@pytest.mark.pdf
def test_anonymous_user_cannot_download_private_pdf(client, domain_data):
    _attach_private_pdf(domain_data["exam_b"], "private/phase2-b.pdf")
    response = client.get(f"/exam/abrir_pdf/{domain_data['exam_b'].pk}/")
    content = b"".join(response.streaming_content) if response.streaming else response.content
    assert response.status_code == 302
    assert "signin" in response.url
    assert not content.startswith(b"%PDF-")


@pytest.mark.pdf
def test_user_cannot_download_other_company_pdf(client, domain_data):
    client.force_login(domain_data["user_a"])
    _attach_private_pdf(domain_data["exam_b"], "private/phase2-cross-company.pdf")
    response = client.get(f"/exam/abrir_pdf/{domain_data['exam_b'].pk}/")
    content = b"".join(response.streaming_content) if response.streaming else response.content
    assert response.status_code in DENIED
    assert not content.startswith(b"%PDF-")


@pytest.mark.pdf
def test_owner_can_download_own_company_pdf(client, domain_data):
    client.force_login(domain_data["user_a"])
    _attach_private_pdf(domain_data["exam_a"], "private/phase3b-own.pdf")
    response = client.get(f"/exam/abrir_pdf/{domain_data['exam_a'].pk}/")
    content = b"".join(response.streaming_content)
    assert response.status_code == 200
    assert response["Content-Type"] == "application/pdf"
    assert content.startswith(b"%PDF-")


@pytest.mark.pdf
def test_staff_without_global_permission_cannot_download_other_pdf(
    client, domain_data
):
    domain_data["user_a"].is_staff = True
    domain_data["user_a"].save(update_fields=["is_staff"])
    client.force_login(domain_data["user_a"])
    _attach_private_pdf(domain_data["exam_b"], "private/phase3b-staff-denied.pdf")
    response = client.get(f"/exam/abrir_pdf/{domain_data['exam_b'].pk}/")
    assert response.status_code == 404
    assert not response.content.startswith(b"%PDF-")


@pytest.mark.pdf
def test_superuser_can_download_pdf_for_platform_administration(
    client, domain_data, django_user_model
):
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3b_pdf_admin",
        email="phase3b-pdf-admin@phase3b.invalid",
        password="Phase3B-Synthetic-Admin-Password!",
    )
    client.force_login(platform_admin)
    _attach_private_pdf(domain_data["exam_b"], "private/phase3b-admin.pdf")
    response = client.get(f"/exam/abrir_pdf/{domain_data['exam_b'].pk}/")
    content = b"".join(response.streaming_content)
    assert response.status_code == 200
    assert content.startswith(b"%PDF-")


@pytest.mark.pdf
def test_pdf_nonexistent_exam_returns_404(client, domain_data):
    client.force_login(domain_data["user_a"])
    missing_id = max(domain_data["exam_a"].pk, domain_data["exam_b"].pk) + 1000
    response = client.get(f"/exam/abrir_pdf/{missing_id}/")
    assert response.status_code == 404
    assert not response.content.startswith(b"%PDF-")


@pytest.mark.pdf
def test_user_cannot_generate_other_company_pdf(domain_data):
    from exam.views import ReportExam01

    files_before = {
        path.relative_to(settings.MEDIA_ROOT)
        for path in Path(settings.MEDIA_ROOT).rglob("*")
        if path.is_file()
    }
    original_exam_url = domain_data["exam_b"].exam_url
    with pytest.raises(Http404):
        ReportExam01.getPDF(
            domain_data["user_a"].pk,
            domain_data["user_a"].username,
            str(domain_data["exam_b"].pk),
        )
    domain_data["exam_b"].refresh_from_db()
    files_after = {
        path.relative_to(settings.MEDIA_ROOT)
        for path in Path(settings.MEDIA_ROOT).rglob("*")
        if path.is_file()
    }
    assert domain_data["exam_b"].exam_url == original_exam_url
    assert files_after == files_before


def test_anonymous_user_cannot_download_private_media(client, domain_data):
    filename = "private/phase3c-anonymous.jpg"
    _attach_private_sample(domain_data["sample_a"], filename)
    response = client.get(f"/media/{filename}")
    assert response.status_code == 302
    assert "signin" in response.url
    assert _response_content(response) != SYNTHETIC_MEDIA


def test_user_cannot_download_other_company_media(client, domain_data):
    filename = "private/phase3c-cross-company.jpg"
    _attach_private_sample(domain_data["sample_b"], filename)
    client.force_login(domain_data["user_a"])
    response = client.get(f"/media/{filename}")
    assert response.status_code == 404
    assert _response_content(response) != SYNTHETIC_MEDIA


def test_owner_can_download_own_company_media(client, domain_data):
    filename = "private/phase3c-owner.jpg"
    _attach_private_sample(domain_data["sample_a"], filename)
    client.force_login(domain_data["user_a"])
    response = client.get(f"/media/{filename}")
    assert response.status_code == 200
    assert _response_content(response) == SYNTHETIC_MEDIA


def test_superuser_can_download_tenant_media(client, domain_data, django_user_model):
    filename = "private/phase3c-platform-admin.jpg"
    _attach_private_sample(domain_data["sample_b"], filename)
    platform_admin = django_user_model.objects.create_superuser(
        username="phase3c_media_admin",
        email="phase3c-media-admin@example.invalid",
        password="Phase3C-Only-Synthetic-Password!",
    )
    client.force_login(platform_admin)
    response = client.get(f"/media/{filename}")
    assert response.status_code == 200
    assert _response_content(response) == SYNTHETIC_MEDIA


def test_authenticated_user_cannot_download_unreferenced_media(client, domain_data):
    filename = "private/phase3c-unreferenced.jpg"
    media_file = Path(settings.MEDIA_ROOT) / filename
    media_file.parent.mkdir(parents=True, exist_ok=True)
    media_file.write_bytes(SYNTHETIC_MEDIA)
    client.force_login(domain_data["user_a"])
    response = client.get(f"/media/{filename}")
    assert response.status_code == 404
    assert _response_content(response) != SYNTHETIC_MEDIA


def test_basic_media_path_traversal_is_not_served(client, domain_data):
    outside = Path(settings.BASE_DIR) / "outside-synthetic.txt"
    outside.write_text("synthetic traversal sentinel", encoding="utf-8")
    client.force_login(domain_data["user_a"])
    response = client.get("/media/../outside-synthetic.txt")
    assert response.status_code in DENIED
    assert b"synthetic traversal sentinel" not in response.content
