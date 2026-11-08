"""Exercise the catalog exception on the isolated synthetic PostgreSQL DB."""
from datetime import UTC, datetime, timedelta
from importlib import import_module

import pytest
from django.db import IntegrityError, connection, transaction
from django.db.migrations.executor import MigrationExecutor

from security_audit.catalog import RateScope
from security_audit.models import RateLimitBucket


PREVIOUS = ('security_audit', '0002_patient_update_catalog')
CURRENT = ('security_audit', '0003_patient_search_scope')
pytestmark = pytest.mark.django_db(transaction=True)


def migrate(target):
    executor = MigrationExecutor(connection)
    executor.migrate([target])
    return executor.loader.project_state([target]).apps


def bucket_values(scope, index):
    start = datetime(2026, 11, 7, tzinfo=UTC)
    return dict(scope=scope, key_hash=f'{index:064x}', window_start=start,
                count=index + 1, expires_at=start + timedelta(seconds=60))


def test_forward_preserves_every_bucket_and_exact_constraint():
    old_scopes = import_module('security_audit.migrations.0002_patient_update_catalog').SCOPES
    old_apps = migrate(PREVIOUS)
    old_bucket = old_apps.get_model('security_audit', 'RateLimitBucket')
    try:
        for index, (scope, _) in enumerate(old_scopes):
            old_bucket.objects.create(**bucket_values(scope, index))
        before = list(old_bucket.objects.order_by('pk').values())
        apps = migrate(CURRENT)
        bucket = apps.get_model('security_audit', 'RateLimitBucket')
        assert list(bucket.objects.order_by('pk').values()) == before
        assert list(dict(bucket._meta.get_field('scope').choices)) == RateScope.values
        assert RateScope.values == [value for value, _ in old_scopes] + ['patient_search']
        for index, scope in enumerate(RateScope.values, 20):
            bucket.objects.create(**bucket_values(scope, index))
        with pytest.raises(IntegrityError), transaction.atomic():
            bucket.objects.create(**bucket_values('unknown_search_scope', 50))
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT pg_get_constraintdef(oid) FROM pg_constraint "
                "WHERE conrelid = %s::regclass AND conname = %s",
                [RateLimitBucket._meta.db_table, 'rate_scope_catalog'],
            )
            definition, = cursor.fetchone()
        import re
        assert re.findall(r"'([^']+)'", definition) == RateScope.values
        previous_field = old_bucket._meta.get_field('scope').deconstruct()
        current_field = bucket._meta.get_field('scope').deconstruct()
        assert previous_field[:3] == current_field[:3]
        assert {k: v for k, v in previous_field[3].items() if k != 'choices'} == {
            k: v for k, v in current_field[3].items() if k != 'choices'
        }
    finally:
        migrate(CURRENT)


def test_reverse_without_search_buckets_preserves_prior_bucket():
    assert not RateLimitBucket.objects.filter(scope='patient_search').exists()
    RateLimitBucket.objects.create(**bucket_values('PATIENT_CREATE', 80))
    before = list(RateLimitBucket.objects.values())
    try:
        apps = migrate(PREVIOUS)
        bucket = apps.get_model('security_audit', 'RateLimitBucket')
        assert list(bucket.objects.values()) == before
        assert 'patient_search' not in dict(bucket._meta.get_field('scope').choices)
    finally:
        migrate(CURRENT)
