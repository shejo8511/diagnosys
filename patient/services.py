"""Patient-domain rules and HTTP-independent write use cases."""

from datetime import date, datetime

from django.db import transaction

from company.authorization import companies_manageable_by

from .models import Patient
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.services import record_event


def calculate_age(birthday):
    """Calculate the current whole-year age using the existing calendar rule."""
    if isinstance(birthday, str):
        birthday = datetime.strptime(birthday, "%Y-%m-%d").date()
    today = date.today()
    return today.year - birthday.year - (
        (today.month, today.day) < (birthday.month, birthday.day)
    )


@transaction.atomic
def get_or_create_patient(
    *, actor, company_id, identification, full_name, birthday
):
    """Reuse a company identifier or create an authorized patient record."""
    company = companies_manageable_by(actor).get(pk=company_id)
    patient = Patient.objects.filter(
        identification=identification, company=company
    ).first()
    if patient is not None:
        record_event(
            event_type=AuditEventType.PATIENT_REUSED,
            actor=actor,
            company_id=company.pk,
            resource_type=AuditResourceType.PATIENT,
            resource_id=patient.pk,
        )
        return patient

    patient = Patient.objects.create(
        full_name=full_name,
        identification=identification,
        company=company,
        birthday=birthday,
        age=calculate_age(birthday),
        create_by=actor,
        update_by=actor,
    )
    record_event(
        event_type=AuditEventType.PATIENT_CREATED,
        actor=actor,
        company_id=company.pk,
        resource_type=AuditResourceType.PATIENT,
        resource_id=patient.pk,
    )
    return patient
