from copy import deepcopy
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from django.conf import settings
from django.test import override_settings
from django.utils import timezone

from security_audit import rate_limits
from security_audit.catalog import AuditEventType, RateScope
from security_audit.models import AuditEvent, RateLimitBucket
from tests.api.helpers import assert_error, csrf_client, csrf_token, json_request


pytestmark = pytest.mark.django_db
BOUNDARY = datetime(2026, 8, 30, 12, 5, tzinfo=UTC)
POLICIES = {
    scope: {"limit": 1, "window_seconds": 300} for scope in RateScope.values
}
CASES = [
    pytest.param(10, 11, False, 289, id="A-same-window"),
    pytest.param(-0.1, 0.1, True, 300, id="B-boundary-200ms"),
    pytest.param(0, 299, False, 1, id="C-before-fixed-expiry"),
    pytest.param(0, 301, True, 299, id="D-after-fixed-expiry"),
    pytest.param(10, 309, True, 291, id="C-offset-not-a-rolling-window"),
]


@pytest.mark.parametrize("first_offset,second_offset,allowed,retry_after", CASES)
@override_settings(RATE_LIMIT_POLICIES=POLICIES)
def test_fixed_wall_clock_cases(
    rate_limit_clock, first_offset, second_offset, allowed, retry_after
):
    assert not RateLimitBucket.objects.exists()
    rate_limit_clock.return_value = BOUNDARY + timedelta(seconds=first_offset)
    first = rate_limits.consume_rate_limit(RateScope.AUTH_LOGIN, ["synthetic"])
    rate_limit_clock.return_value = BOUNDARY + timedelta(seconds=second_offset)
    second = rate_limits.consume_rate_limit(RateScope.AUTH_LOGIN, ["synthetic"])

    assert first.allowed
    assert second.allowed is allowed
    assert second.retry_after == retry_after
    assert 1 <= second.retry_after <= 300
    assert second.key_hash == first.key_hash
    buckets = list(RateLimitBucket.objects.order_by("window_start"))
    assert len(buckets) == (2 if allowed else 1)
    assert [bucket.count for bucket in buckets] == ([1, 1] if allowed else [2])
    for bucket in buckets:
        assert int(bucket.window_start.timestamp()) % 300 == 0
        assert bucket.expires_at - bucket.window_start == timedelta(seconds=300)
    assert rate_limit_clock.call_count == 2


@pytest.mark.parametrize("surface", ["legacy", "api"])
@pytest.mark.parametrize("first_offset,second_offset,allowed,retry_after", CASES)
@override_settings(RATE_LIMIT_POLICIES=POLICIES)
def test_login_fixed_window_http_contract(
    domain_data,
    rate_limit_clock,
    surface,
    first_offset,
    second_offset,
    allowed,
    retry_after,
):
    # Invalid synthetic credentials exercise throttling, never a real login.
    payload = {"username": domain_data["user_a"].username, "password": "wrong"}
    client = csrf_client()
    token = csrf_token(client)

    def post_login():
        if surface == "api":
            return json_request(client, "post", "/api/v1/auth/session/", payload, token)
        return client.post("/user/signin/", {**payload, "csrfmiddlewaretoken": token})

    assert not RateLimitBucket.objects.exists()
    rate_limit_clock.return_value = BOUNDARY + timedelta(seconds=first_offset)
    first = post_login()
    rate_limit_clock.return_value = BOUNDARY + timedelta(seconds=second_offset)
    second = post_login()

    under_limit_status = 403 if surface == "api" else 200
    assert first.status_code == under_limit_status
    assert second.status_code == (under_limit_status if allowed else 429)
    buckets = list(RateLimitBucket.objects.order_by("window_start"))
    assert len(buckets) == (2 if allowed else 1)
    assert len({bucket.key_hash for bucket in buckets}) == 1
    assert [bucket.count for bucket in buckets] == ([1, 1] if allowed else [2])
    if not allowed:
        assert int(second["Retry-After"]) == retry_after
        if surface == "api":
            assert_error(second, 429, "rate_limited")
        body = second.content.decode()
        private_values = (
            payload["username"], payload["password"], token, buckets[0].key_hash
        )
        for private_value in private_values:
            assert private_value not in body
    assert AuditEvent.objects.filter(
        event_type=AuditEventType.RATE_LIMIT_BLOCKED
    ).count() == (0 if allowed else 1)
    assert rate_limit_clock.call_count == 2


@pytest.mark.parametrize(
    "offset,expected", [(0, 300), (0.1, 300), (298.1, 2), (299.999, 1)]
)
@override_settings(RATE_LIMIT_POLICIES=POLICIES)
def test_retry_after_rounds_up_to_remaining_fixed_interval(
    rate_limit_clock, offset, expected
):
    rate_limit_clock.return_value = BOUNDARY + timedelta(seconds=offset)
    assert rate_limits.consume_rate_limit(RateScope.CAPTURE, ["synthetic"]).allowed
    denied = rate_limits.consume_rate_limit(RateScope.CAPTURE, ["synthetic"])
    assert not denied.allowed
    assert denied.retry_after == expected
    assert 1 <= denied.retry_after <= 300
    response = rate_limits.legacy_rate_limited_response(denied)
    assert response.status_code == 429
    assert int(response["Retry-After"]) == expected


def test_clock_patch_and_policy_key_overrides_restore_without_global_state(monkeypatch):
    original_clock = rate_limits.timezone
    original_now = timezone.now
    original_policies = deepcopy(settings.RATE_LIMIT_POLICIES)
    original_key = settings.RATE_LIMIT_HASH_KEY
    policies = deepcopy(POLICIES)
    clock = Mock(return_value=BOUNDARY)
    with monkeypatch.context() as isolated_patch:
        isolated_patch.setattr(rate_limits, "timezone", SimpleNamespace(now=clock))
        with override_settings(RATE_LIMIT_POLICIES=policies):
            first = rate_limits.consume_rate_limit(RateScope.AUTH_LOGIN, ["synthetic"])
            with override_settings(
                RATE_LIMIT_HASH_KEY="phase11a-synthetic-isolated-key-xxxxxxxx"
            ):
                changed_key = rate_limits.consume_rate_limit(
                    RateScope.AUTH_LOGIN, ["synthetic"]
                )
                assert changed_key.allowed
                assert changed_key.key_hash != first.key_hash
            denied = rate_limits.consume_rate_limit(RateScope.AUTH_LOGIN, ["synthetic"])
            assert not denied.allowed
            assert denied.key_hash == first.key_hash
            assert timezone.now is original_now
            assert policies == POLICIES
        assert settings.RATE_LIMIT_POLICIES == original_policies
        assert settings.RATE_LIMIT_HASH_KEY == original_key
    assert rate_limits.timezone is original_clock
    assert rate_limits.timezone.now is original_now
