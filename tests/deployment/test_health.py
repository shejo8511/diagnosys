from uuid import UUID

from django.db import DatabaseError
import pytest


@pytest.mark.django_db
def test_public_liveness_does_not_query_database(client, django_assert_num_queries):
    with django_assert_num_queries(0):
        response = client.get('/health/live/')
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}
    assert 'no-store' in response['Cache-Control']
    assert str(UUID(response['X-Request-ID'])) == response['X-Request-ID']


@pytest.mark.django_db
def test_private_readiness_runs_only_select_one(client, django_assert_num_queries):
    with django_assert_num_queries(1):
        response = client.get('/health/ready/', REMOTE_ADDR='127.0.0.1')
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}
    assert 'no-store' in response['Cache-Control']


@pytest.mark.parametrize('remote', ['192.0.2.20', '', 'invalid'])
def test_readiness_rejects_public_or_forged_client(client, remote):
    response = client.get('/health/ready/', REMOTE_ADDR=remote,
                          HTTP_X_FORWARDED_FOR='127.0.0.1')
    assert response.status_code == 404
    assert response.json() == {'status': 'unavailable'}


def test_readiness_database_failure_has_no_diagnostics(client, monkeypatch):
    def fail():
        raise DatabaseError('synthetic-password hostname /private/clinical')
    monkeypatch.setattr('exam_core.health.connection.cursor', fail)
    response = client.get('/health/ready/', REMOTE_ADDR='::1')
    assert response.status_code == 503
    assert response.json() == {'status': 'unavailable'}
    assert 'no-store' in response['Cache-Control']


@pytest.mark.parametrize('endpoint', ['live', 'ready'])
def test_health_only_allows_safe_methods(client, endpoint):
    assert client.post(f'/health/{endpoint}/').status_code == 405


def test_liveness_head_is_bodyless(client):
    assert client.head('/health/live/').content == b''
