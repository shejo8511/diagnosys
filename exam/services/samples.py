"""Sample persistence and diagnostic-selection write use cases."""

from django.core.exceptions import PermissionDenied
from django.db import transaction

from patient.models import ExamSample

from exam.selectors import get_exam_for_actor, samples_for_exam
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.services import record_event


@transaction.atomic
def create_exam_sample(
    *,
    actor,
    exam_id,
    name,
    url_folder_sample,
    sample_url,
    save_date,
    expected_patient_id=None,
    expected_type_exam_id=None,
    expected_company_id=None,
):
    """Create a sample from an authorized exam and its coherent relation graph."""
    exam = get_exam_for_actor(actor, exam_id)
    expected = (
        (expected_patient_id, exam.patient_id),
        (expected_type_exam_id, exam.type_exam_id),
        (expected_company_id, exam.company_id),
    )
    if any(value is not None and int(value) != actual for value, actual in expected):
        raise PermissionDenied("The supplied sample graph does not match the exam.")

    sample = ExamSample.objects.create(
        name=name,
        patient=exam.patient,
        type_exam=exam.type_exam,
        patientexam=exam,
        company=exam.company,
        url_folder_sample=url_folder_sample,
        sample_url=sample_url,
        save_date=save_date,
        create_by=actor,
        update_by=actor,
    )
    record_event(
        event_type=AuditEventType.SAMPLE_CREATED,
        actor=actor,
        company_id=exam.company_id,
        resource_type=AuditResourceType.SAMPLE,
        resource_id=sample.pk,
    )
    return sample


@transaction.atomic
def update_exam_report_state(
    *,
    actor,
    exam_id,
    selected_sample_ids,
    sample_diagnostics,
    diagnostic_general,
    exam_reason=None,
    results=None,
    additional_procedures=None,
):
    """Authorize the complete sample set, then atomically update report state."""
    exam = get_exam_for_actor(actor, exam_id)
    selected_ids = [int(sample_id) for sample_id in selected_sample_ids]
    diagnostic_by_id = {
        int(sample_id): diagnostic
        for sample_id, diagnostic in sample_diagnostics.items()
    }
    requested_ids = set(selected_ids) | set(diagnostic_by_id)
    authorized = {
        sample.pk: sample
        for sample in samples_for_exam(actor, exam).filter(pk__in=requested_ids)
    }
    if set(authorized) != requested_ids:
        raise ExamSample.DoesNotExist

    for sample_id in selected_ids:
        sample = authorized[sample_id]
        sample.select = True
        sample.save()
    for sample_id, diagnostic in diagnostic_by_id.items():
        sample = authorized[sample_id]
        sample.diagnostic = diagnostic
        sample.save()

    exam.diagnostic_general = diagnostic_general
    if exam.type_exam.name in {"GASTROSCOPIA", "COLONOSCOPIA"}:
        exam.exam_reason = exam_reason
        exam.results = results
        exam.additional_procedures = additional_procedures
    else:
        exam.exam_reason = ""
        exam.results = ""
        exam.additional_procedures = ""
    exam.save()
    record_event(
        event_type=AuditEventType.SAMPLE_STATE_CHANGED,
        actor=actor,
        company_id=exam.company_id,
        resource_type=AuditResourceType.EXAM,
        resource_id=exam.pk,
    )
    return exam
