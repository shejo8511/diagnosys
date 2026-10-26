from datetime import date

import pytest
from django.core.exceptions import ValidationError

from patient.concurrency import InvalidPatientRevision, patient_etag, require_patient_revision
from patient.models import Patient
from patient.services import update_patient
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.models import AuditEvent
from security_audit.services import record_event


pytestmark = pytest.mark.django_db


@pytest.mark.parametrize('values', [
    {'age': 12}, [], {'full_name': ''}, {'birthday': None},
    {'birthday': '2025-02-29'}, {'identification': 'x' * 11},
])
def test_domain_service_validates_independently_of_http(domain_data, values):
    patient = domain_data['patient_a']
    before = Patient.objects.values().get(pk=patient.pk)
    with pytest.raises(ValidationError):
        update_patient(actor=domain_data['user_a'], patient_id=patient.pk,
                       expected_etag=patient_etag(patient), values=values)
    assert Patient.objects.values().get(pk=patient.pk) == before
    assert not AuditEvent.objects.exists()


def test_service_reauthorizes_foreign_and_disabled_patient(domain_data):
    for patient in (domain_data['patient_b'], domain_data['patient_a']):
        if patient == domain_data['patient_a']:
            Patient.objects.filter(pk=patient.pk).update(enabled=False)
        with pytest.raises(Patient.DoesNotExist):
            update_patient(actor=domain_data['user_a'], patient_id=patient.pk,
                           expected_etag=patient_etag(patient), values={})


def test_birthday_change_in_same_age_year_updates_only_changed_field_names(domain_data):
    patient = domain_data['patient_a']
    from patient.services import calculate_age
    patient.age = calculate_age(date(1990, 1, 2))
    patient.save(update_fields=['age'])
    updated = update_patient(actor=domain_data['user_a'], patient_id=patient.pk,
                             expected_etag=patient_etag(patient), values={'birthday': date(1990, 1, 2)})
    assert updated.lock_version == 1
    assert AuditEvent.objects.get(event_type='patient.updated').metadata['changed_fields'] == ['birthday']


@pytest.mark.parametrize('token', [123, 'x' * 101])
def test_revision_parser_rejects_non_string_and_oversized_tokens(domain_data, token):
    with pytest.raises(InvalidPatientRevision):
        require_patient_revision(domain_data['patient_a'], token)


@pytest.mark.parametrize('metadata', [
    {}, {'changed_fields': ['full_name']},
    {'changed_fields': ['Synthetic private value'], 'previous_lock_version': 0, 'new_lock_version': 1},
    {'changed_fields': ['full_name'], 'previous_lock_version': True, 'new_lock_version': 2},
    {'changed_fields': ['full_name'], 'previous_lock_version': 1, 'new_lock_version': 1},
    {'changed_fields': [], 'previous_lock_version': 0, 'new_lock_version': 1},
    {'changed_fields': [None], 'previous_lock_version': 0, 'new_lock_version': 1},
])
def test_update_audit_metadata_accepts_only_field_names_and_exact_revision_transition(domain_data, metadata):
    with pytest.raises(ValueError):
        record_event(event_type=AuditEventType.PATIENT_UPDATED, actor=domain_data['user_a'],
                     resource_type=AuditResourceType.PATIENT, resource_id=domain_data['patient_a'].pk,
                     metadata=metadata)
    assert not AuditEvent.objects.exists()
