import base64
import json
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image
from django.conf import settings
from django.db import OperationalError

from company.services import change_managed_user_password
from exam.services.capture import capture_exam_sample
from exam.services.exams import local_exam_date, start_exam_session
from exam.services.reports import generate_exam_report
from exam.services.samples import update_exam_report_state
from patient.models import Patient
from patient.services import get_or_create_patient
from security_audit.catalog import AuditEventType
from security_audit.models import AuditEvent
from tests.api.helpers import csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def _encoded_png():
    output = BytesIO()
    Image.new("RGB", (2, 2), color=(22, 44, 66)).save(output, format="PNG")
    return "data:image/png;base64," + base64.b64encode(output.getvalue()).decode()


def test_patient_create_and_reuse_events_are_transaction_bound(domain_data):
    values = {
        "actor": domain_data["user_a"],
        "company_id": domain_data["company_a"].pk,
        "identification": "P9AUD0001",
        "full_name": "Phase9 Synthetic Audit Patient",
        "birthday": "2000-01-02",
    }
    created = get_or_create_patient(**values)
    reused = get_or_create_patient(**values)

    assert reused.pk == created.pk
    events = list(AuditEvent.objects.order_by("pk"))
    assert [event.event_type for event in events] == [
        AuditEventType.PATIENT_CREATED,
        AuditEventType.PATIENT_REUSED,
    ]
    assert {event.resource_id for event in events} == {str(created.pk)}


def test_business_write_rolls_back_when_mandatory_audit_fails(
    domain_data, monkeypatch
):
    def unavailable_audit_store(**unused_values):
        raise OperationalError("synthetic audit outage")

    monkeypatch.setattr(AuditEvent.objects, "create", unavailable_audit_store)
    with pytest.raises(OperationalError):
        get_or_create_patient(
            actor=domain_data["user_a"],
            company_id=domain_data["company_a"].pk,
            identification="P9ROLL0001",
            full_name="Phase9 Rollback Patient",
            birthday="2000-01-02",
        )

    assert not Patient.objects.filter(identification="P9ROLL0001").exists()


def test_current_exam_sample_capture_and_report_services_emit_events(domain_data):
    # A selected sample is a real resource; report generation must not silently omit it.
    sample_path = Path(settings.MEDIA_ROOT) / str(domain_data["sample_a"].sample_url)
    sample_path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (2, 2), (20, 40, 60)).save(sample_path, format="JPEG")
    session = start_exam_session(
        actor=domain_data["user_a"],
        identification=domain_data["patient_a"].identification,
        full_name=domain_data["patient_a"].full_name,
        birthday="1990-01-01",
        type_exam_id=domain_data["exam_type"].pk,
    )
    update_exam_report_state(
        actor=domain_data["user_a"],
        exam_id=session.exam.pk,
        selected_sample_ids=[domain_data["sample_a"].pk],
        sample_diagnostics={domain_data["sample_a"].pk: "synthetic diagnostic"},
        diagnostic_general="synthetic general diagnostic",
    )
    capture_exam_sample(
        actor=domain_data["user_a"],
        exam_id=session.exam.pk,
        identification=domain_data["patient_a"].identification,
        type_exam_name=domain_data["exam_type"].name,
        encoded_image=_encoded_png(),
    )
    report_folder = Path(
        settings.MEDIA_EXAM_USUARIOS_ROOT,
        domain_data["user_a"].username,
        f"{session.exam.pk}_{domain_data['patient_a'].identification}_"
        f"{domain_data['exam_type'].name}_{local_exam_date()}",
    )
    report_folder.mkdir(parents=True, exist_ok=True)
    generate_exam_report(
        actor=domain_data["user_a"],
        username=domain_data["user_a"].username,
        exam_id=session.exam.pk,
        renderer=lambda unused_template, unused_context: b"%PDF-1.4\nphase9\n%%EOF\n",
    )

    event_types = set(AuditEvent.objects.values_list("event_type", flat=True))
    assert {
        AuditEventType.PATIENT_REUSED,
        AuditEventType.EXAM_REUSED,
        AuditEventType.SAMPLE_STATE_CHANGED,
        AuditEventType.SAMPLE_CREATED,
        AuditEventType.CAPTURE_CREATED,
        AuditEventType.REPORT_GENERATED,
    }.issubset(event_types)


def test_password_change_and_authentication_events(domain_data, synthetic_password):
    change_managed_user_password(
        actor=domain_data["user_a"],
        target_user_id=domain_data["user_a"].pk,
        new_password="Phase9-New-Synthetic-Password!",
    )
    assert AuditEvent.objects.filter(
        event_type=AuditEventType.PASSWORD_CHANGED,
        resource_id=str(domain_data["user_a"].pk),
    ).exists()

    client = csrf_client()
    token = csrf_token(client)
    denied = json_request(
        client,
        "post",
        "/api/v1/auth/session/",
        {"username": domain_data["user_b"].username, "password": "wrong"},
        token,
    )
    assert denied.status_code == 403
    assert AuditEvent.objects.filter(
        event_type=AuditEventType.AUTH_LOGIN_FAILURE,
        actor_user_id__isnull=True,
    ).exists()

    token = csrf_token(client)
    allowed = json_request(
        client,
        "post",
        "/api/v1/auth/session/",
        {"username": domain_data["user_b"].username, "password": synthetic_password},
        token,
    )
    assert allowed.status_code == 200
    token = csrf_token(client)
    logout = json_request(client, "delete", "/api/v1/auth/session/", token=token)
    assert logout.status_code == 204
    assert AuditEvent.objects.filter(event_type=AuditEventType.AUTH_LOGOUT).exists()


def test_clinical_image_and_report_access_are_audited_after_authorization(
    domain_data, client
):
    image_path = Path(settings.MEDIA_ROOT, "phase9", "synthetic-image.jpg")
    report_path = Path(settings.MEDIA_ROOT, "phase9", "synthetic-report.pdf")
    image_path.parent.mkdir(parents=True, exist_ok=True)
    image_path.write_bytes(b"\xff\xd8\xffphase9\xff\xd9")
    report_path.write_bytes(b"%PDF-1.4\nphase9\n%%EOF\n")
    domain_data["sample_a"].sample_url = "phase9/synthetic-image.jpg"
    domain_data["sample_a"].save(update_fields=["sample_url"])
    domain_data["exam_a"].exam_url = "phase9/synthetic-report.pdf"
    domain_data["exam_a"].save(update_fields=["exam_url"])
    client.force_login(domain_data["user_a"])

    image_response = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/samples/"
        f"{domain_data['sample_a'].pk}/image/"
    )
    report_response = client.get(
        f"/api/v1/exams/{domain_data['exam_a'].pk}/report/file/"
    )

    assert image_response.status_code == report_response.status_code == 200
    image_event = AuditEvent.objects.get(
        event_type=AuditEventType.CLINICAL_MEDIA_VIEWED
    )
    report_event = AuditEvent.objects.get(event_type=AuditEventType.REPORT_VIEWED)
    assert str(image_event.request_id) == image_response["X-Request-ID"]
    assert str(report_event.request_id) == report_response["X-Request-ID"]


def test_audit_payload_does_not_copy_submitted_sensitive_values(
    domain_data, synthetic_password
):
    sentinels = [
        "Phase9 Highly Sensitive Patient",
        "P9SENS0001",
        "Phase9-Secret-Password!",
        "Phase9 clinical result sentinel",
        synthetic_password,
    ]
    get_or_create_patient(
        actor=domain_data["user_a"],
        company_id=domain_data["company_a"].pk,
        identification=sentinels[1],
        full_name=sentinels[0],
        birthday="2000-01-02",
    )
    change_managed_user_password(
        actor=domain_data["user_a"],
        target_user_id=domain_data["user_a"].pk,
        new_password=sentinels[2],
    )
    update_exam_report_state(
        actor=domain_data["user_a"],
        exam_id=domain_data["exam_a"].pk,
        selected_sample_ids=[domain_data["sample_a"].pk],
        sample_diagnostics={domain_data["sample_a"].pk: sentinels[3]},
        diagnostic_general=sentinels[3],
    )

    serialized_events = json.dumps(
        list(AuditEvent.objects.values()), default=str, sort_keys=True
    )
    for sentinel in sentinels:
        assert sentinel not in serialized_events
