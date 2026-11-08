from datetime import UTC, datetime
import hashlib
import hmac

import pytest
from django.conf import settings
from django.db import OperationalError

from patient.models import Patient
from security_audit.catalog import RateScope
from security_audit.models import AuditEvent, RateLimitBucket
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db


def test_update_policy_shared_across_patients_no_pii_in_key(domain_data, rate_limit_clock):
    client = csrf_client(domain_data['user_a'])
    token = csrf_token(client)
    patient = domain_data['patient_a']
    other = Patient.objects.create(company=patient.company, identification='P13LIMIT', full_name='Synthetic quota')
    assert settings.RATE_LIMIT_POLICIES['patient_update'] == {'limit': 20, 'window_seconds': 300}
    urls = [f'/api/v1/patients/{item.pk}/' for item in (patient, other)]
    tags = [client.get(url)['ETag'] for url in urls]
    for attempt in range(20):
        index = attempt % 2
        response = json_request(client, 'patch', urls[index], {}, token, HTTP_IF_MATCH=tags[index])
        assert response.status_code == 200
    for _ in range(2):
        response = json_request(client, 'patch', urls[0], {}, token, HTTP_IF_MATCH=tags[0])
        assert_error(response, 429, 'rate_limited')
        assert response['Retry-After'] == '290'
    assert AuditEvent.objects.filter(event_type='RATE_LIMIT_BLOCKED').count() == 1
    bucket = RateLimitBucket.objects.get(scope=RateScope.PATIENT_UPDATE)
    canonical = f'actor:{domain_data["user_a"].pk}\x1fcompany:{patient.company_id}'
    expected = hmac.new(settings.RATE_LIMIT_HASH_KEY.encode(), ('patient_update\x00' + canonical).encode(), hashlib.sha256).hexdigest()
    assert bucket.key_hash == expected
    assert bucket.count == 22
    assert not AuditEvent.objects.filter(event_type='patient.updated').exists()
    rate_limit_clock.return_value = datetime(2026, 8, 30, 12, 5, 0, tzinfo=UTC)
    assert json_request(client, 'patch', urls[0], {}, token, HTTP_IF_MATCH=tags[0]).status_code == 200


def test_invalid_and_stale_attempts_consume_quota_but_cross_tenant_does_not(domain_data):
    client = csrf_client(domain_data['user_a'])
    token = csrf_token(client)
    own_url = f'/api/v1/patients/{domain_data["patient_a"].pk}/'
    assert json_request(client, 'patch', own_url, {'unknown': 1}, token).status_code == 400
    assert json_request(client, 'patch', own_url, {}, token, HTTP_IF_MATCH='"patient-999999-v0"').status_code == 412
    for pk in (domain_data['patient_b'].pk, 999999):
        assert json_request(client, 'patch', f'/api/v1/patients/{pk}/', {}, token).status_code == 404
    assert RateLimitBucket.objects.get(scope='patient_update').count == 2


def test_limiter_storage_failure_fails_closed(domain_data, monkeypatch):
    client = csrf_client(domain_data['user_a'])
    token = csrf_token(client)
    patient = domain_data['patient_a']
    url = f'/api/v1/patients/{patient.pk}/'
    tag = client.get(url)['ETag']
    before = Patient.objects.values().get(pk=patient.pk)

    def unavailable(*args, **kwargs):
        raise OperationalError('Synthetic limiter outage')

    monkeypatch.setattr('patient.api.rate_limits.consume_rate_limit', unavailable)
    result = json_request(client, 'patch', url, {'full_name': 'Denied'}, token, HTTP_IF_MATCH=tag)
    assert_error(result, 500, 'server_error')
    assert Patient.objects.values().get(pk=patient.pk) == before
