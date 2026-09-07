from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier

import pytest
from django.core.management import call_command
from django.db import close_old_connections
from django.test import override_settings
from django.utils import timezone

from security_audit.catalog import (
    AuditEventType, AuditOutcome, AuditResourceType, RateScope
)
from security_audit.models import AuditEvent, RateLimitBucket
from security_audit.rate_limits import consume_rate_limit
from security_audit.services import record_event


def _policies(limit=2, window_seconds=60):
    return {
        scope: {"limit": limit, "window_seconds": window_seconds}
        for scope in RateScope.values
    }


@pytest.mark.django_db
@override_settings(RATE_LIMIT_POLICIES=_policies())
def test_fixed_window_limit_retry_and_scope_identity_isolation():
    now = datetime(2026, 8, 30, 12, 0, 1, tzinfo=UTC)
    first = consume_rate_limit(RateScope.AUTH_LOGIN, ["identity-a"], now=now)
    second = consume_rate_limit(RateScope.AUTH_LOGIN, ["identity-a"], now=now)
    denied = consume_rate_limit(RateScope.AUTH_LOGIN, ["identity-a"], now=now)
    other_identity = consume_rate_limit(
        RateScope.AUTH_LOGIN, ["identity-b"], now=now
    )
    other_scope = consume_rate_limit(
        RateScope.PASSWORD_CHANGE, ["identity-a"], now=now
    )

    assert first.allowed and second.allowed
    assert denied.allowed is False
    assert denied.count == 3
    assert denied.retry_after == 59
    assert other_identity.allowed and other_scope.allowed


@pytest.mark.django_db
@override_settings(RATE_LIMIT_POLICIES=_policies(limit=1))
def test_limit_resets_in_a_new_window():
    start = datetime(2026, 8, 30, 12, 0, 1, tzinfo=UTC)
    assert consume_rate_limit(RateScope.CAPTURE, ["actor"], now=start).allowed
    assert not consume_rate_limit(RateScope.CAPTURE, ["actor"], now=start).allowed
    assert consume_rate_limit(
        RateScope.CAPTURE, ["actor"], now=start + timedelta(seconds=60)
    ).allowed
    assert RateLimitBucket.objects.count() == 2


@pytest.mark.django_db
@override_settings(RATE_LIMIT_POLICIES=_policies())
def test_rate_bucket_stores_only_keyed_digest():
    raw_values = [
        "patient@example.invalid", "198.51.100.17", "P9PATIENT",
        "synthetic-password", "synthetic-session-token", "synthetic-csrf-token",
    ]
    decision = consume_rate_limit(RateScope.AUTH_LOGIN, raw_values)
    bucket = RateLimitBucket.objects.get()
    stored = str(RateLimitBucket.objects.values().get())

    assert bucket.key_hash == decision.key_hash
    assert len(bucket.key_hash) == 64
    for raw_value in raw_values:
        assert raw_value not in stored


@pytest.mark.django_db(transaction=True)
@override_settings(RATE_LIMIT_POLICIES=_policies(limit=20))
def test_atomic_upsert_is_safe_across_concurrent_database_connections():
    now = datetime(2026, 8, 30, 12, 0, 10, tzinfo=UTC)

    def increment(unused_index):
        close_old_connections()
        try:
            return consume_rate_limit(
                RateScope.REPORT_GENERATION, ["concurrent-actor"], now=now
            ).count
        finally:
            close_old_connections()

    with ThreadPoolExecutor(max_workers=8) as executor:
        counts = list(executor.map(increment, range(8)))

    assert sorted(counts) == list(range(1, 9))
    assert RateLimitBucket.objects.get().count == 8


@pytest.mark.django_db(transaction=True)
@override_settings(RATE_LIMIT_POLICIES=_policies(limit=1, window_seconds=300))
def test_simultaneous_attempts_share_one_allowed_slot():
    now = datetime(2026, 8, 30, 12, 0, 10, tzinfo=UTC)
    ready = Barrier(8, timeout=10)

    def attempt(unused_index):
        close_old_connections()
        try:
            ready.wait()
            return consume_rate_limit(
                RateScope.AUTH_LOGIN, ["concurrent-actor"], now=now
            )
        finally:
            close_old_connections()

    with ThreadPoolExecutor(max_workers=8) as executor:
        decisions = list(executor.map(attempt, range(8)))

    assert sum(decision.allowed for decision in decisions) == 1
    assert sorted(decision.count for decision in decisions) == list(range(1, 9))
    assert {decision.retry_after for decision in decisions} == {290}
    assert RateLimitBucket.objects.get().count == 8


@pytest.mark.django_db
def test_cleanup_command_removes_only_expired_buckets(capsys):
    event = record_event(
        event_type=AuditEventType.AUTH_LOGIN_FAILURE,
        actor=None,
        resource_type=AuditResourceType.USER,
        resource_id="credential",
        outcome=AuditOutcome.FAILURE,
    )
    audit_before = AuditEvent.objects.values().get(pk=event.pk)
    now = timezone.now()
    expired = RateLimitBucket.objects.create(
        scope=RateScope.AUTH_LOGIN,
        key_hash="a" * 64,
        window_start=now - timedelta(minutes=10),
        count=1,
        expires_at=now - timedelta(minutes=9),
    )
    active = RateLimitBucket.objects.create(
        scope=RateScope.AUTH_LOGIN,
        key_hash="b" * 64,
        window_start=now,
        count=1,
        expires_at=now + timedelta(minutes=1),
    )

    call_command("cleanup_rate_limits", "--dry-run", "--grace-minutes=0")
    assert "Expired rate-limit buckets: 1" in capsys.readouterr().out
    call_command("cleanup_rate_limits", "--grace-minutes=0", "--batch-size=1")

    assert not RateLimitBucket.objects.filter(pk=expired.pk).exists()
    assert RateLimitBucket.objects.filter(pk=active.pk).exists()
    assert AuditEvent.objects.values().get(pk=event.pk) == audit_before
