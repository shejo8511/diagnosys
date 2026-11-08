"""Real overlapping transactions, not a sequential stale-write simulation."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest
from django.db import connection, connections

from patient import services
from patient.models import Patient
from security_audit.models import AuditEvent
from tests.api.helpers import csrf_client, csrf_token, json_request


pytestmark = [pytest.mark.django_db(transaction=True), pytest.mark.postgresql]


def synchronized_company_lock(monkeypatch):
    original = services.lock_patient_company
    barrier = Barrier(2, timeout=15)

    def lock(**values):
        barrier.wait()
        return original(**values)

    monkeypatch.setattr(services, 'lock_patient_company', lock)


def run_independently(operation):
    try:
        with connection.cursor() as cursor:
            cursor.execute('SELECT pg_backend_pid()')
            pid = cursor.fetchone()[0]
        return pid, operation()
    finally:
        connections.close_all()


def concurrent_results(*operations):
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(run_independently, operation) for operation in operations]
        results = [future.result(timeout=30) for future in futures]
    assert len({pid for pid, result in results}) == 2
    return [result for pid, result in results]


@pytest.mark.parametrize('iteration', range(3))
def test_two_concurrent_patches_one_success_one_412(domain_data, monkeypatch, iteration):
    patient = domain_data['patient_a']
    url = f'/api/v1/patients/{patient.pk}/'
    clients = [csrf_client(domain_data['user_a']) for _ in range(2)]
    tokens = [csrf_token(client) for client in clients]
    etag = clients[0].get(url)['ETag']
    synchronized_company_lock(monkeypatch)

    def operation(index):
        def invoke():
            return json_request(clients[index], 'patch', url, {
                'full_name': f'Synthetic winner {index}', 'birthday': '2000-01-01',
            }, tokens[index], HTTP_IF_MATCH=etag)
        return invoke

    results = concurrent_results(operation(0), operation(1))
    assert sorted(result.status_code for result in results) == [200, 412]
    winner = next(result for result in results if result.status_code == 200)
    patient.refresh_from_db()
    assert patient.full_name == winner.json()['full_name']
    assert patient.lock_version == 1
    assert AuditEvent.objects.filter(event_type='patient.updated').count() == 1


@pytest.mark.parametrize('iteration', range(3))
def test_create_and_update_share_identification_serialization(domain_data, monkeypatch, iteration):
    actor, company, patient = (domain_data[key] for key in ('user_a', 'company_a', 'patient_a'))
    client = csrf_client(actor)
    token = csrf_token(client)
    url = f'/api/v1/patients/{patient.pk}/'
    etag = client.get(url)['ETag']
    synchronized_company_lock(monkeypatch)

    def create():
        return services.get_or_create_patient(
            actor=actor, company_id=company.pk, identification='P13RACE01',
            full_name='Synthetic concurrent creation', birthday='2000-01-01',
        ).pk

    def update():
        return json_request(client, 'patch', url, {'identification': 'P13RACE01'}, token, HTTP_IF_MATCH=etag)

    created_id, response = concurrent_results(create, update)
    assert Patient.objects.filter(company=company, identification='P13RACE01').count() == 1
    patient.refresh_from_db()
    if response.status_code == 200:
        assert created_id == patient.pk
        assert patient.lock_version == 1
        assert AuditEvent.objects.filter(event_type='PATIENT_REUSED').count() == 1
    else:
        assert response.status_code == 409
        assert response.json()['error']['code'] == 'patient_identification_conflict'
        assert created_id != patient.pk
        assert patient.lock_version == 0
        assert not AuditEvent.objects.filter(event_type='patient.updated').exists()


def test_concurrent_get_or_create_preserves_reuse(domain_data, monkeypatch):
    synchronized_company_lock(monkeypatch)

    def create():
        return services.get_or_create_patient(
            actor=domain_data['user_a'], company_id=domain_data['company_a'].pk,
            identification='P13CREATE', full_name='Synthetic concurrent create', birthday='2000-01-01',
        ).pk

    results = concurrent_results(create, create)
    assert results[0] == results[1]
    assert AuditEvent.objects.filter(event_type='PATIENT_CREATED').count() == 1
    assert AuditEvent.objects.filter(event_type='PATIENT_REUSED').count() == 1
