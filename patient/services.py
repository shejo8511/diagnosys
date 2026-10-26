"""Patient-domain rules and HTTP-independent write use cases."""

from datetime import date, datetime

from django.core.exceptions import ValidationError
from django.db import transaction

from company.authorization import companies_manageable_by

from .models import Patient
from .authorization import patients_accessible_by
from .concurrency import PatientIdentificationConflict, require_patient_revision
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
    company = lock_patient_company(actor=actor, company_id=company_id)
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


def lock_patient_company(*, actor, company_id):
    """All Patient create/update services lock Company before Patient rows.

    Call only inside transaction.atomic. Exact identifier equality is unchanged;
    no normalization or uniqueness constraint is introduced at the domain layer.
    """
    return companies_manageable_by(actor).select_for_update().get(pk=company_id)


@transaction.atomic
def update_patient(*, actor, patient_id, expected_etag, values):
    """Authorized, serialized mutation with mandatory transaction-bound audit."""
    scope = patients_accessible_by(actor).filter(enabled=True)
    company_id = scope.values_list('company_id', flat=True).get(pk=patient_id)
    lock_patient_company(actor=actor, company_id=company_id)
    patient = scope.select_for_update().get(pk=patient_id, company_id=company_id)
    require_patient_revision(patient, expected_etag)

    mutable = {'identification', 'full_name', 'birthday'}
    if not isinstance(values, dict) or not set(values).issubset(mutable):
        raise ValidationError('Unsupported Patient update fields.')
    cleaned = {}
    errors = {}
    for name, value in values.items():
        field = Patient._meta.get_field(name)
        try:
            # PATCH retains the established API's non-null, nonblank fields.
            if value is None or value == '':
                raise ValidationError('This field may not be empty.')
            cleaned[name] = field.clean(value, patient)
        except ValidationError as exc:
            errors[name] = exc.messages
    if errors:
        raise ValidationError(errors)

    if 'identification' in cleaned and Patient.objects.filter(
        company_id=company_id, identification=cleaned['identification']
    ).exclude(pk=patient.pk).exists():
        raise PatientIdentificationConflict

    changed = {name for name, value in cleaned.items() if getattr(patient, name) != value}
    if not changed:
        return patient

    for name in changed:
        setattr(patient, name, cleaned[name])
    if 'birthday' in changed:
        age = calculate_age(patient.birthday)
        if patient.age != age:
            patient.age = age
            changed.add('age')
    previous_version = patient.lock_version
    patient.lock_version += 1
    patient.update_by = actor
    patient.save(update_fields=sorted(changed | {'lock_version', 'update_by', 'date_updated'}))
    record_event(
        event_type=AuditEventType.PATIENT_UPDATED,
        actor=actor, company_id=company_id,
        resource_type=AuditResourceType.PATIENT, resource_id=patient.pk,
        metadata={
            'changed_fields': sorted(changed),
            'previous_lock_version': previous_version,
            'new_lock_version': patient.lock_version,
        },
    )
    return patient
