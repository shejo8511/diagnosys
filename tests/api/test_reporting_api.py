from pathlib import Path

import pytest
from django.conf import settings

from exam.services.reports import GeneratedReport
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_report_action_reuses_service_without_exposing_path(
    domain_data, monkeypatch
):
    exam = domain_data["exam_a"]
    synthetic_path = Path(settings.MEDIA_ROOT, "internal", "must-not-leak.pdf")

    def fake_generate(**kwargs):
        assert kwargs["actor"] == domain_data["user_a"]
        assert kwargs["exam_id"] == exam.pk
        return GeneratedReport(
            exam=exam,
            content=b"%PDF-phase7",
            filename="phase7.pdf",
            path=synthetic_path,
        )

    monkeypatch.setattr("exam.api.views.generate_exam_report", fake_generate)
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{exam.pk}/report/",
        {},
        token,
    )
    assert response.status_code == 200
    assert response.json()["filename"] == "phase7.pdf"
    assert response.json()["report_url"].endswith(
        f"/api/v1/exams/{exam.pk}/report/file/"
    )
    assert "path" not in response.json()
    assert str(settings.MEDIA_ROOT) not in response.content.decode()


def test_foreign_report_action_is_denied_before_service(domain_data, monkeypatch):
    def must_not_run(**unused_kwargs):
        raise AssertionError("report service must not run")

    monkeypatch.setattr("exam.api.views.generate_exam_report", must_not_run)
    client = csrf_client(domain_data["user_a"])
    token = csrf_token(client)
    response = json_request(
        client,
        "post",
        f"/api/v1/exams/{domain_data['exam_b'].pk}/report/",
        {},
        token,
    )
    assert_error(response, 404, "not_found")


def test_report_file_is_authorized_by_exam_id(domain_data, client):
    relative = Path("exams", "usuarios", "phase2_user_a", "phase7-report.pdf")
    path = Path(settings.MEDIA_ROOT, relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"%PDF-1.4\nphase7\n%%EOF")
    domain_data["exam_a"].exam_url = "/media/" + relative.as_posix()
    domain_data["exam_a"].save()

    client.force_login(domain_data["user_a"])
    allowed = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/report/file/"
    )
    assert allowed.status_code == 200
    assert b"".join(allowed.streaming_content).startswith(b"%PDF-")

    client.force_login(domain_data["user_b"])
    denied = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/report/file/"
    )
    assert_error(denied, 404, "not_found")


def test_sample_image_route_validates_exam_sample_chain(domain_data, client):
    relative = Path("exams", "usuarios", "phase2_user_a", "phase7-sample.jpg")
    path = Path(settings.MEDIA_ROOT, relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\xff\xd8\xffphase7")
    domain_data["sample_a"].sample_url = relative.as_posix()
    domain_data["sample_a"].save()

    client.force_login(domain_data["user_a"])
    allowed = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/samples/"
        f"{domain_data['sample_a'].pk}/image/"
    )
    assert allowed.status_code == 200
    assert b"".join(allowed.streaming_content).startswith(b"\xff\xd8\xff")

    mismatched = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/samples/"
        f"{domain_data['sample_b'].pk}/image/"
    )
    assert_error(mismatched, 404, "not_found")


def test_domain_media_route_rejects_traversal_storage_value(domain_data, client):
    domain_data["sample_a"].sample_url = "../../outside.jpg"
    domain_data["sample_a"].save()
    client.force_login(domain_data["user_a"])
    response = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/samples/"
        f"{domain_data['sample_a'].pk}/image/"
    )
    assert_error(response, 404, "not_found")


def test_no_arbitrary_api_media_path_exists(domain_data, client):
    client.force_login(domain_data["user_a"])
    assert client.get("/api/v1/media/etc/passwd").status_code == 404
