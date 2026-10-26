"""Phase 13A: actual existing flows, not fictional legacy update parity."""
from datetime import date

import pytest

from patient.models import Patient, PatientExam, ExamSample
from patient.services import get_or_create_patient
from tests.api.helpers import csrf_client, csrf_token, json_request


pytestmark = [pytest.mark.django_db, pytest.mark.characterization]


def test_reuse_does_not_replace_demographics_or_related_records(domain_data):
    patient = domain_data['patient_a']
    before = Patient.objects.values().get(pk=patient.pk)
    exams = list(PatientExam.objects.values())
    samples = list(ExamSample.objects.values())
    reused = get_or_create_patient(
        actor=domain_data['user_a'], company_id=patient.company_id,
        identification=patient.identification, full_name='Ignored replacement',
        birthday=date(2000, 1, 1),
    )
    assert reused.pk == patient.pk
    assert Patient.objects.values().get(pk=patient.pk) == before
    assert list(PatientExam.objects.values()) == exams
    assert list(ExamSample.objects.values()) == samples


def test_service_identifier_lookup_is_exact_without_normalization(domain_data):
    patient = domain_data['patient_a']
    created = get_or_create_patient(
        actor=domain_data['user_a'], company_id=patient.company_id,
        identification=' ' + patient.identification, full_name='Synthetic exact key',
        birthday=date(2000, 1, 1),
    )
    assert created.pk != patient.pk
    assert created.identification == ' ' + patient.identification


def test_api_trims_text_then_reuses_and_preserves_representation(domain_data):
    client = csrf_client(domain_data['user_a'])
    patient = domain_data['patient_a']
    before = client.get(f'/api/v1/patients/{patient.pk}/').json()
    response = json_request(client, 'post', '/api/v1/patients/', {
        'identification': ' ' + patient.identification + ' ',
        'full_name': ' Ignored name ', 'birthday': '2001-01-01',
        'company_id': domain_data['company_b'].pk,
    }, csrf_token(client))
    assert response.status_code == 200
    assert response.json() == before
    assert set(before) == {
        'id', 'full_name', 'identification', 'birthday', 'age',
        'date_creation', 'date_updated', 'enabled',
    }
    listed = client.get('/api/v1/patients/').json()['results']
    assert listed == [before]
    assert client.get(f"/api/v1/patients/{domain_data['patient_b'].pk}/").status_code == 404


def test_same_identifier_in_other_company_is_not_reused(domain_data):
    foreign = domain_data['patient_b']
    patient = get_or_create_patient(
        actor=domain_data['user_a'], company_id=domain_data['company_a'].pk,
        identification=foreign.identification, full_name='Synthetic independent',
        birthday=date(2000, 1, 1),
    )
    assert patient.pk != foreign.pk
    assert patient.company_id == domain_data['company_a'].pk
