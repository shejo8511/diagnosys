"""Existing GET behavior captured before the separate POST search adapter."""
from datetime import UTC, datetime

import pytest

from patient.models import Patient
from tests.api.helpers import assert_error


pytestmark = pytest.mark.django_db


@pytest.mark.parametrize('term,found', [
    ('p2pat0001', True), ('tIeNt AlPhA', True), ('P2PAT', True),
    (' Synthetic Patient Alpha ', False), ('1990-01-01', False), ('%', False),
])
def test_legacy_search_is_literal_icontains_name_or_identification(domain_data, client, term, found):
    client.force_login(domain_data['user_a'])
    response = client.get('/api/v1/patients/', {'search': term})
    assert response.status_code == 200
    assert response.json()['count'] == int(found)
    assert {row['id'] for row in response.json()['results']} == (
        {domain_data['patient_a'].pk} if found else set()
    )


@pytest.mark.parametrize('ordering', ['full_name', '-full_name', 'date_updated', '-date_updated'])
def test_legacy_order_allowlist_and_stable_pk_tiebreak(domain_data, client, ordering):
    own = domain_data['patient_a']
    added = Patient.objects.create(company=own.company, full_name=own.full_name,
                                   identification='P13CSAME')
    Patient.objects.filter(pk__in=[own.pk, added.pk]).update(date_updated=datetime(2026, 1, 1, tzinfo=UTC))
    client.force_login(domain_data['user_a'])
    response = client.get('/api/v1/patients/', {'ordering': ordering})
    assert [row['id'] for row in response.json()['results']] == [own.pk, added.pk]
    if ordering == '-date_updated':
        assert client.get('/api/v1/patients/').json() == response.json()


def test_legacy_pagination_errors_and_constant_query_count(domain_data, client, django_assert_num_queries):
    client.force_login(domain_data['user_a'])
    with django_assert_num_queries(4):
        response = client.get('/api/v1/patients/')
    assert set(response.json()) == {'count', 'next', 'previous', 'results'}
    for i in range(22):
        Patient.objects.create(company=domain_data['company_a'], identification=f'C{i:04}', full_name=f'Synthetic {i}')
    with django_assert_num_queries(4):
        response = client.get('/api/v1/patients/')
    assert len(response.json()['results']) == 20 and response.json()['next'] is not None
    assert client.get('/api/v1/patients/', {'page': 2}).json()['previous'] is not None
    assert_error(client.get('/api/v1/patients/', {'ordering': 'company'}), 400, 'validation_error')
    assert_error(client.get('/api/v1/patients/', {'page': 0}), 404, 'not_found')


def test_staff_does_not_expand_current_owner_scope(domain_data, client):
    user = domain_data['user_a']
    user.is_staff = True
    user.save(update_fields=['is_staff'])
    client.force_login(user)
    response = client.get('/api/v1/patients/', {'search': 'Synthetic'})
    assert response.json()['count'] == 1
    assert response.json()['results'][0]['id'] == domain_data['patient_a'].pk
