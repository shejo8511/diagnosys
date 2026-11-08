"""Authorized report generation and persistence without HTTP responses."""

from dataclasses import dataclass
from pathlib import Path

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import transaction

from exam.reporting import render_pdf_bytes
from exam.selectors import get_exam_for_actor, samples_for_exam
from exam.services.artifacts import (
    ArtifactReferenceError,
    ReportSample,
    media_reference,
    resolve_report_output_path,
    resolve_sample_resource_path,
)
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.services import record_event


class ReportGenerationError(RuntimeError):
    """The configured PDF renderer did not produce a valid payload."""


@dataclass(frozen=True)
class GeneratedReport:
    exam: object
    content: bytes
    filename: str
    path: Path


@transaction.atomic
def generate_exam_report(
    *, actor, username, exam_id, renderer=render_pdf_bytes
):
    """Generate an authorized PDF, persist it, and update the exam URL."""
    if username != actor.username:
        raise PermissionDenied("The report path must belong to the actor.")
    exam = get_exam_for_actor(actor, exam_id)
    patient = exam.patient
    type_exam = exam.type_exam
    try:
        report_path = resolve_report_output_path(exam)
        report_samples = [
            ReportSample(sample.name, sample.diagnostic, resolve_sample_resource_path(exam, sample))
            for sample in samples_for_exam(actor, exam).filter(select=True)
        ]
    except (ArtifactReferenceError, OSError):
        raise ReportGenerationError("Report artifacts are unavailable.") from None
    filename = report_path.name

    company = exam.company
    content = renderer(
        "reports/reportExam01.html",
        {
            "patient": patient,
            "patientExam": exam,
            "logo": f"{settings.MEDIA_ROOT}/{company.logo}" if company.logo else None,
            "logoExam": f"{settings.MEDIA_ROOT}/{type_exam.type_exam_url}",
            "company": company,
            "nameTypeExam": type_exam.name,
            "sample_exam": report_samples,
        },
    )
    if content is None:
        raise ReportGenerationError("The PDF renderer returned no content.")

    report_path.parent.mkdir(parents=True, exist_ok=True)
    previous_content = report_path.read_bytes() if report_path.is_file() else None
    try:
        report_path.write_bytes(content)
        exam.exam_url = exam.exam_url or media_reference(report_path, include_media_prefix=True)
        exam.save()
        record_event(
            event_type=AuditEventType.REPORT_GENERATED,
            actor=actor,
            company_id=exam.company_id,
            resource_type=AuditResourceType.REPORT,
            resource_id=exam.pk,
        )
    except Exception:
        if previous_content is None:
            report_path.unlink(missing_ok=True)
        else:
            report_path.write_bytes(previous_content)
        raise

    return GeneratedReport(
        exam=exam,
        content=content,
        filename=filename,
        path=report_path,
    )
