from types import SimpleNamespace
import hashlib
import hmac

import pytest
from django.conf import settings
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory, force_authenticate
from rest_framework.views import APIView

from security_audit.catalog import RateScope
from security_audit.models import AuditEvent, RateLimitBucket
from security_audit.rate_limits import consume_request_limit, enforce_api_rate_limit


pytestmark = pytest.mark.django_db


class SyntheticSearchQuotaView(APIView):
    def post(self, request):
        enforce_api_rate_limit(request, RateScope.PATIENT_SEARCH)
        return Response({'accepted': True})


def test_search_quota_30_then_429_without_query_retention(domain_data, rate_limit_clock):
    assert settings.RATE_LIMIT_POLICIES['patient_search'] == {'limit': 30, 'window_seconds': 60}
    actor = domain_data['user_a']
    factory = APIRequestFactory()
    view = SyntheticSearchQuotaView.as_view()
    for attempt in range(31):
        request = factory.post('/api/v1/patients/search/', {
            'query': '  Synthetic confidential lookup  ',
        }, format='json')
        force_authenticate(request, user=actor)
        response = view(request)
        assert response.status_code == (200 if attempt < 30 else 429)
    assert response['Retry-After'] == '50'
    bucket = RateLimitBucket.objects.get(scope='patient_search')
    canonical = f'actor:{actor.pk}\x1fcompany:{domain_data["company_a"].pk}'
    expected = hmac.new(settings.RATE_LIMIT_HASH_KEY.encode(),
                        ('patient_search\x00' + canonical).encode(), hashlib.sha256).hexdigest()
    assert bucket.key_hash == expected
    assert bucket.count == 31
    assert set(bucket.__dict__) == {'_state', 'id', 'scope', 'key_hash', 'window_start', 'count', 'expires_at'}
    events = list(AuditEvent.objects.values('event_type', 'metadata', 'resource_id'))
    assert events == [{'event_type': 'RATE_LIMIT_BLOCKED',
                       'metadata': {'scope': 'patient_search'}, 'resource_id': 'patient_search'}]
    assert 'confidential' not in repr(bucket.__dict__) + repr(events)


def test_actor_company_and_scope_buckets_are_independent(domain_data, rate_limit_clock):
    def request(actor_id, company):
        return SimpleNamespace(user=SimpleNamespace(pk=actor_id, is_authenticated=True, Empresa=company))

    first = request(domain_data['user_a'].pk, domain_data['company_a'])
    actor = request(domain_data['user_b'].pk, domain_data['company_a'])
    company = request(domain_data['user_a'].pk, domain_data['company_b'])
    decisions = [consume_request_limit(r, RateScope.PATIENT_SEARCH) for r in (first, actor, company)]
    decisions.append(consume_request_limit(first, RateScope.PATIENT_CREATE))
    assert all(d.allowed and d.count == 1 for d in decisions)
    assert len({d.key_hash for d in decisions}) == 4
    assert RateLimitBucket.objects.count() == 4
