"""Owner-approved Phase 13A PATCH contract, security and privacy boundaries."""
from datetime import date
import json
from pathlib import Path
from unittest.mock import patch

import pytest
from django.conf import settings
from django.db import OperationalError

from patient.models import Patient, PatientExam, ExamSample
from patient.services import calculate_age
from security_audit.models import AuditEvent, RateLimitBucket
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


@pytest.fixture
def update_context(domain_data):
    client = csrf_client(domain_data['user_a'])
    token = csrf_token(client)
    patient = domain_data['patient_a']
    url = f'/api/v1/patients/{patient.pk}/'
    etag = client.get(url)['ETag']
    return client, token, patient, url, etag


def send(context, payload, *, etag=None, **headers):
    client, token, patient, url, current = context
    return json_request(client, 'patch', url, payload, token,
                        HTTP_IF_MATCH=current if etag is None else etag, **headers)


def snapshot(patient):
    return Patient.objects.values().get(pk=patient.pk)


def test_owner_update_is_atomic_private_and_returns_new_etag(update_context):
    client, token, patient, url, old_etag = update_context
    before = snapshot(patient)
    exams, samples = list(PatientExam.objects.values()), list(ExamSample.objects.values())
    result = send(update_context, {
        'identification': ' P13EDIT01 ', 'full_name': ' Synthetic revised name ',
        'birthday': '2000-03-04',
    }, HTTP_X_REQUEST_ID='00000000-0000-0000-0000-000000000000')
    assert result.status_code == 200
    patient.refresh_from_db()
    assert patient.identification == 'P13EDIT01'
    assert patient.full_name == 'Synthetic revised name'
    assert patient.age == calculate_age(date(2000, 3, 4))
    assert patient.lock_version == 1
    assert patient.company_id == before['company_id']
    assert patient.date_creation == before['date_creation']
    assert patient.date_updated >= before['date_updated']
    assert result['ETag'] != old_etag
    assert result['ETag'] == client.get(url)['ETag']
    assert not result['ETag'].startswith('W/')
    assert set(result.json()) == {
        'id', 'identification', 'full_name', 'birthday', 'age',
        'date_creation', 'date_updated', 'enabled',
    }
    assert list(PatientExam.objects.values()) == exams
    assert list(ExamSample.objects.values()) == samples
    event = AuditEvent.objects.get(event_type='patient.updated')
    assert event.actor_user_id == patient.update_by_id
    assert event.company_id == patient.company_id
    assert event.resource_id == str(patient.pk)
    assert str(event.request_id) == result['X-Request-ID']
    assert result['X-Request-ID'] != '00000000-0000-0000-0000-000000000000'
    assert event.outcome == 'SUCCESS' and event.source == 'API'
    assert event.metadata == {
        'changed_fields': ['age', 'birthday', 'full_name', 'identification'],
        'previous_lock_version': 0, 'new_lock_version': 1,
    }
    encoded = json.dumps(list(AuditEvent.objects.values()), default=str)
    for value in (patient.identification, patient.full_name, '2000-03-04', token, old_etag, result['ETag']):
        assert value not in encoded


@pytest.mark.parametrize('payload', [{}, {'full_name': ' Synthetic Patient Alpha '}, {'birthday': '1990-01-01'}])
def test_noop_preserves_every_patient_byte_and_emits_no_update(update_context, payload):
    patient = update_context[2]
    before = snapshot(patient)
    result = send(update_context, payload)
    assert result.status_code == 200
    assert result['ETag'] == update_context[4]
    assert snapshot(patient) == before
    assert not AuditEvent.objects.filter(event_type='patient.updated').exists()


@pytest.mark.parametrize('field', [
    'company', 'company_id', 'tenant', 'user', 'age', 'lock_version', 'revision',
    'id', 'pk', 'create_by', 'update_by', 'date_creation', 'date_updated', 'enabled',
    'patientexam', 'exam_id', 'sample_id', 'capture', 'report', 'ownership', 'unknown',
])
def test_forbidden_and_unknown_fields_are_rejected_without_mutation(update_context, field):
    before = snapshot(update_context[2])
    result = send(update_context, {field: 1, 'full_name': 'Must not persist'})
    assert_error(result, 400, 'validation_error')
    assert field in result.json()['error']['details']
    assert snapshot(update_context[2]) == before
    assert not AuditEvent.objects.filter(event_type='patient.updated').exists()


@pytest.mark.parametrize('payload', [
    {'birthday': 'not-a-date'}, {'birthday': '2025-02-29'}, {'birthday': None},
    {'birthday': ''}, {'full_name': ''}, {'identification': ' '},
    {'identification': 'X' * 11}, {'full_name': 'X' * 1001}, [],
])
def test_invalid_payload_preserves_patient_and_media(update_context, payload):
    before = snapshot(update_context[2])
    media = sorted(str(p) for p in Path(settings.MEDIA_ROOT).rglob('*'))
    result = send(update_context, payload)
    assert result.status_code == 400
    assert snapshot(update_context[2]) == before
    assert sorted(str(p) for p in Path(settings.MEDIA_ROOT).rglob('*')) == media
    assert not AuditEvent.objects.filter(event_type='patient.updated').exists()


@pytest.mark.parametrize('etag', ['', '*', 'W/"patient-1-v0"', 'garbage', '"patient-1-v0", "patient-2-v0"', '"patient-1-v01"'])
def test_malformed_precondition_is_structured_400(update_context, etag):
    before = snapshot(update_context[2])
    result = send(update_context, {'full_name': 'Must not persist'}, etag=etag)
    assert_error(result, 400, 'validation_error')
    assert 'If-Match' in result.json()['error']['details']
    assert snapshot(update_context[2]) == before


def test_missing_precondition_and_stale_revision(update_context):
    client, token, patient, url, old = update_context
    before = snapshot(patient)
    missing = json_request(client, 'patch', url, {'full_name': 'Missing'}, token)
    assert_error(missing, 428, 'precondition_required')
    assert snapshot(patient) == before
    first = send(update_context, {'full_name': 'Accepted mutation'})
    assert first.status_code == 200
    after = snapshot(patient)
    stale = send(update_context, {'full_name': 'Lost update'})
    assert_error(stale, 412, 'precondition_failed')
    assert snapshot(patient) == after
    assert AuditEvent.objects.filter(event_type='patient.updated').count() == 1


def test_other_patient_valid_etag_is_not_a_valid_precondition(update_context):
    result = send(update_context, {}, etag='"patient-999999999-v0"')
    assert_error(result, 412, 'precondition_failed')


@pytest.mark.parametrize('staff', [False, True])
def test_cross_tenant_and_nonexistent_are_indistinguishable(domain_data, staff):
    actor = domain_data['user_a']
    actor.is_staff = staff
    actor.save(update_fields=['is_staff'])
    client = csrf_client(actor)
    token = csrf_token(client)
    foreign = domain_data['patient_b']
    before = snapshot(foreign)
    results = [json_request(client, 'patch', f'/api/v1/patients/{pk}/',
                           {'full_name': 'Denied'}, token, HTTP_IF_MATCH='malformed')
               for pk in (foreign.pk, 999999999)]
    for result in results:
        assert_error(result, 404, 'not_found')
    assert results[0].json() == results[1].json()
    assert snapshot(foreign) == before
    assert not AuditEvent.objects.exists()


def test_anonymous_and_csrf_denied_then_csrf_success(domain_data):
    patient = domain_data['patient_a']
    url = f'/api/v1/patients/{patient.pk}/'
    before = snapshot(patient)
    anonymous = json_request(csrf_client(), 'patch', url, {})
    assert_error(anonymous, 403, 'authentication_required')
    client = csrf_client(domain_data['user_a'])
    tag = client.get(url)['ETag']
    denied = json_request(client, 'patch', url, {'full_name': 'Changed'}, HTTP_IF_MATCH=tag)
    assert_error(denied, 403, 'permission_denied')
    assert snapshot(patient) == before
    allowed = json_request(client, 'patch', url, {'full_name': 'Changed'}, csrf_token(client), HTTP_IF_MATCH=tag)
    assert allowed.status_code == 200


def test_superuser_platform_scope_and_effective_company_rate_key(domain_data, django_user_model):
    admin = django_user_model.objects.create_superuser('phase13_admin', password='Synthetic-only-13A!')
    client = csrf_client(admin)
    token = csrf_token(client)
    for patient in (domain_data['patient_a'], domain_data['patient_b']):
        url = f'/api/v1/patients/{patient.pk}/'
        tag = client.get(url)['ETag']
        assert json_request(client, 'patch', url, {'full_name': 'Platform update'}, token, HTTP_IF_MATCH=tag).status_code == 200
    assert RateLimitBucket.objects.filter(scope='patient_update').count() == 2


def test_same_company_conflict_is_409_without_details(update_context, domain_data):
    patient = update_context[2]
    other = Patient.objects.create(company=patient.company, identification='P13TAKEN', full_name='Synthetic conflict')
    before = snapshot(patient)
    result = send(update_context, {'identification': ' P13TAKEN '})
    assert_error(result, 409, 'patient_identification_conflict')
    assert result.json()['error']['details'] == {}
    assert other.full_name not in result.content.decode()
    assert snapshot(patient) == before
    assert not AuditEvent.objects.filter(event_type='patient.updated').exists()


def test_cross_company_identifier_match_allowed_and_age_only_rederived_on_birthday_change(update_context, domain_data):
    patient = update_context[2]
    before_age = patient.age
    result = send(update_context, {'identification': domain_data['patient_b'].identification})
    assert result.status_code == 200
    patient.refresh_from_db()
    assert patient.age == before_age
    assert patient.company_id == domain_data['company_a'].pk


def test_mandatory_audit_failure_rolls_back_patient(update_context):
    before = snapshot(update_context[2])
    with patch('patient.services.record_event', side_effect=OperationalError('Synthetic audit outage')):
        result = send(update_context, {'full_name': 'Rollback required'})
    assert_error(result, 500, 'server_error')
    assert snapshot(update_context[2]) == before


def test_put_remains_unsupported(update_context):
    client, token, patient, url, tag = update_context
    result = json_request(client, 'put', url, {}, token, HTTP_IF_MATCH=tag)
    assert_error(result, 405, 'method_not_allowed')
