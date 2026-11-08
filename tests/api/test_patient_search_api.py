import json
import logging
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest
from django.db import connection, OperationalError
from django.test.utils import CaptureQueriesContext

from exam_core.safe_logging import SafeJsonFormatter
from patient.models import Patient
from security_audit.models import AuditEvent, RateLimitBucket
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db
URL = '/api/v1/patients/search/'


@pytest.fixture
def search_client(domain_data):
    client = csrf_client(domain_data['user_a'])
    return client, csrf_token(client)


def post(search_client, payload):
    client, token = search_client
    return json_request(client, 'post', URL, payload, token)


def test_search_uses_body_only_scoped_representation_and_no_store(search_client, domain_data):
    before = AuditEvent.objects.count()
    response = post(search_client, {'query': '  tIeNt AlPhA  '})
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {'count', 'page', 'page_size', 'total_pages', 'results'}
    assert (body['count'], body['page'], body['page_size'], body['total_pages']) == (1, 1, 20, 1)
    assert [r['id'] for r in body['results']] == [domain_data['patient_a'].pk]
    assert 'company' not in body['results'][0]
    assert response['Cache-Control'] == 'private, no-store'
    assert response['Pragma'] == 'no-cache'
    assert 'Cookie' in response['Vary'].split(', ')
    assert AuditEvent.objects.count() == before
    bucket = RateLimitBucket.objects.get(scope='patient_search')
    assert bucket.count == 1 and len(bucket.key_hash) == 64


@pytest.mark.parametrize('query', ['', ' ', 'a', ' a ', 'x' * 129, 123, None, [], {}])
def test_invalid_query_is_rejected_without_echo(search_client, query):
    response = post(search_client, {'query': query})
    assert_error(response, 400, 'validation_error')
    assert response['Cache-Control'] == 'private, no-store'
    if isinstance(query, str) and len(query) > 10:
        assert query not in response.content.decode()


@pytest.mark.parametrize('query', ['ab', 'x' * 128])
def test_query_length_boundaries_accepted(search_client, query):
    response = post(search_client, {'query': query})
    assert response.status_code == 200
    assert response.json()['count'] == 0
    assert response.json()['total_pages'] == 1


@pytest.mark.parametrize('field', ['company', 'Company', 'company_id', 'tenant', 'actor', 'user', 'page_size', 'enabled', 'unknown'])
def test_unknown_or_server_owned_fields_rejected(search_client, field):
    assert_error(post(search_client, {'query': 'Synthetic', field: 1}), 400, 'validation_error')


def test_unknown_field_names_are_not_reflected(search_client):
    term = 'Synthetic private key sentinel'
    response = post(search_client, {'query': 'Synthetic', term: 1})
    assert_error(response, 400, 'validation_error')
    assert term not in response.content.decode()


@pytest.mark.parametrize('page', [0, -1, True, 1.5, '1', 'invalid', None, 999999999999999999])
def test_invalid_page_uses_safe_400(search_client, page):
    assert_error(post(search_client, {'query': 'Synthetic', 'page': page}), 400, 'validation_error')


@pytest.mark.parametrize('ordering', ['full_name', '-full_name', 'date_updated', '-date_updated'])
def test_existing_ordering_and_search_semantics_reused(search_client, ordering):
    response = post(search_client, {'query': 'P2PAT', 'ordering': ordering})
    legacy = search_client[0].get('/api/v1/patients/', {'search': 'P2PAT', 'ordering': ordering})
    assert response.status_code == 200
    assert response.json()['results'] == legacy.json()['results']


@pytest.mark.parametrize('ordering', ['company', 'identification', 'private sentinel', '', None, []])
def test_invalid_ordering_is_not_echoed(search_client, ordering):
    response = post(search_client, {'query': 'Synthetic', 'ordering': ordering})
    assert_error(response, 400, 'validation_error')
    assert 'private sentinel' not in response.content.decode()


def test_pagination_is_fixed_and_queries_do_not_grow_per_result(search_client, domain_data):
    with CaptureQueriesContext(connection) as first:
        one = post(search_client, {'query': 'Synthetic'})
    assert one.json()['count'] == 1
    for index in range(22):
        Patient.objects.create(company=domain_data['company_a'],
                               identification=f'C13{index:04}', full_name=f'Synthetic {index}')
    with CaptureQueriesContext(connection) as many:
        response = post(search_client, {'query': 'Synthetic'})
    assert len(first) == len(many)
    assert response.json()['count'] == 23
    assert len(response.json()['results']) == 20
    second = post(search_client, {'query': 'Synthetic', 'page': 2})
    assert len(second.json()['results']) == 3 and second.json()['total_pages'] == 2
    assert set(second.json()).isdisjoint({'query', 'next', 'previous', 'normalized_query'})
    assert_error(json_request(search_client[0], 'post', URL+'?page_size=100',
                              {'query': 'Synthetic'}, search_client[1]), 400, 'validation_error')


def test_authentication_csrf_staff_and_superuser_match_existing_scope(domain_data, django_user_model):
    assert_error(json_request(csrf_client(), 'post', URL, {'query': 'Synthetic'}), 403, 'authentication_required')
    client = csrf_client(domain_data['user_a'])
    assert_error(json_request(client, 'post', URL, {'query': 'Synthetic'}), 403, 'permission_denied')
    assert not RateLimitBucket.objects.filter(scope='patient_search').exists()
    user = domain_data['user_a']; user.is_staff = True; user.save(update_fields=['is_staff'])
    token = csrf_token(client)
    response = json_request(client, 'post', URL, {'query': 'Synthetic'}, token)
    assert response.json()['count'] == 1
    assert domain_data['patient_b'].pk not in [r['id'] for r in response.json()['results']]
    admin = django_user_model.objects.create_superuser(username='search_superuser', password='Synthetic-only-test-pass!')
    admin_client = csrf_client(admin)
    result = json_request(admin_client, 'post', URL, {'query': 'Synthetic'}, csrf_token(admin_client))
    assert {r['id'] for r in result.json()['results']} == {domain_data['patient_a'].pk, domain_data['patient_b'].pk}


def test_search_quota_and_safe_logging_do_not_retain_term(search_client, caplog, monkeypatch):
    monkeypatch.setattr('security_audit.rate_limits.timezone', SimpleNamespace(
        now=lambda: datetime(2026, 11, 7, 12, 0, 10, tzinfo=UTC),
    ))
    term = 'Synthetic confidential search sentinel'
    with caplog.at_level(logging.WARNING):
        for _ in range(30):
            assert post(search_client, {'query': term}).status_code == 200
        response = post(search_client, {'query': term})
    assert_error(response, 429, 'rate_limited')
    assert 1 <= int(response['Retry-After']) <= 60
    assert term not in caplog.text
    formatter = SafeJsonFormatter()
    assert term not in ''.join(formatter.format(record) for record in caplog.records)
    assert term not in json.dumps(list(AuditEvent.objects.values('metadata', 'resource_id')))
    assert len(AuditEvent.objects.filter(event_type='RATE_LIMIT_BLOCKED')) == 1


def test_storage_failure_is_safe(search_client, monkeypatch, caplog):
    def unavailable(*args, **kwargs):
        raise OperationalError('Synthetic private failure detail')
    monkeypatch.setattr('security_audit.rate_limits.consume_rate_limit', unavailable)
    with caplog.at_level(logging.ERROR):
        response = post(search_client, {'query': 'Synthetic private query'})
    assert_error(response, 500, 'server_error')
    assert 'private' not in response.content.decode() + caplog.text


@pytest.mark.parametrize('body', [[], None, {}, {'query': True}])
def test_malformed_body_uses_current_error_envelope(search_client, body):
    assert_error(post(search_client, body), 400, 'validation_error')
