"""Exam creation/reuse application services."""

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import transaction

from company.selectors import company_for_actor
from patient.authorization import patients_accessible_by
from patient.models import PatientExam
from patient.services import get_or_create_patient

from exam.selectors import get_exam_type
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.services import record_event


def local_exam_date():
    return datetime.now(ZoneInfo("America/Guayaquil")).date()


@dataclass(frozen=True)
class ExamSession:
    company: object
    patient: object
    exam: PatientExam
    type_exam: object
    media_directory: Path | None


@transaction.atomic
def get_or_create_patient_exam(
    *, actor, patient_id, type_exam_id, company_id, exam_date=None
):
    """Reuse the current same-day exam or create a coherent authorized graph."""
    company = company_for_actor(actor)
    if company is None or company.pk != int(company_id):
        raise PermissionDenied("The company is outside the actor's scope.")
    patient = patients_accessible_by(actor).get(pk=patient_id, company=company)
    type_exam = get_exam_type(type_exam_id)
    exam_date = exam_date or local_exam_date()

    exam = PatientExam.objects.filter(
        patient=patient,
        type_exam=type_exam,
        company=company,
        date_exam=exam_date,
    ).first()
    if exam is not None:
        record_event(
            event_type=AuditEventType.EXAM_REUSED,
            actor=actor,
            company_id=company.pk,
            resource_type=AuditResourceType.EXAM,
            resource_id=exam.pk,
        )
        return exam

    exam = PatientExam.objects.create(
        patient=patient,
        type_exam=type_exam,
        company=company,
        date_exam=exam_date,
        create_by=actor,
        update_by=actor,
    )
    record_event(
        event_type=AuditEventType.EXAM_CREATED,
        actor=actor,
        company_id=company.pk,
        resource_type=AuditResourceType.EXAM,
        resource_id=exam.pk,
    )
    return exam


@transaction.atomic
def start_exam_session(
    *, actor, identification, full_name, birthday, type_exam_id
):
    """Create/reuse the patient and exam, then prepare the legacy media folder."""
    company = company_for_actor(actor)
    if company is None:
        raise PermissionDenied("The actor has no manageable company.")
    type_exam = get_exam_type(type_exam_id)
    patient = get_or_create_patient(
        actor=actor,
        company_id=company.pk,
        identification=identification,
        full_name=full_name,
        birthday=birthday,
    )
    exam = get_or_create_patient_exam(
        actor=actor,
        patient_id=patient.pk,
        type_exam_id=type_exam.pk,
        company_id=company.pk,
    )

    user_root = Path(settings.MEDIA_EXAM_USUARIOS_ROOT, actor.username)
    media_directory = None
    if user_root.is_dir():
        media_directory = user_root / (
            f"{exam.pk}_{identification}_{type_exam.name.upper()}_{local_exam_date()}"
        )
        media_directory.mkdir(exist_ok=True)

    return ExamSession(
        company=company,
        patient=patient,
        exam=exam,
        type_exam=type_exam,
        media_directory=media_directory,
    )
