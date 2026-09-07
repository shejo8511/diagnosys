import hashlib
import hmac
import ipaddress
import math
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from django.conf import settings
from django.db import connection, transaction
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
from rest_framework.exceptions import Throttled

from .catalog import (
    AuditEventType,
    AuditOutcome,
    AuditResourceType,
    RateScope,
)
from .models import RateLimitBucket
from .services import actor_company_id, record_event_best_effort


class RateLimited(Throttled):
    default_detail = "Too many requests."
    default_code = "rate_limited"


@dataclass(frozen=True)
class RateLimitDecision:
    scope: str
    allowed: bool
    count: int
    limit: int
    retry_after: int
    key_hash: str


def _policy(scope):
    try:
        scope = RateScope(scope)
        configured = settings.RATE_LIMIT_POLICIES[scope.value]
        limit = int(configured["limit"])
        window_seconds = int(configured["window_seconds"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Invalid rate-limit policy configuration.") from exc
    if limit <= 0 or window_seconds <= 0:
        raise ValueError("Rate-limit policy values must be positive.")
    return scope, limit, window_seconds


def _key_hash(scope, identity_parts):
    key = str(settings.RATE_LIMIT_HASH_KEY).encode("utf-8")
    if len(key) < 32:
        raise ValueError("RATE_LIMIT_HASH_KEY must contain at least 32 bytes.")
    canonical = "\x1f".join(str(part) for part in identity_parts)
    payload = f"{scope.value}\x00{canonical}".encode("utf-8")
    return hmac.new(key, payload, hashlib.sha256).hexdigest()


def consume_rate_limit(scope, identity_parts, *, now=None):
    scope, limit, window_seconds = _policy(scope)
    now = now or timezone.now()
    epoch = int(now.timestamp())
    window_epoch = epoch - (epoch % window_seconds)
    window_start = datetime.fromtimestamp(window_epoch, tz=UTC)
    expires_at = window_start + timedelta(seconds=window_seconds)
    key_hash = _key_hash(scope, identity_parts)
    table = connection.ops.quote_name(RateLimitBucket._meta.db_table)
    sql = f"""
        INSERT INTO {table}
            (scope, key_hash, window_start, count, expires_at)
        VALUES (%s, %s, %s, 1, %s)
        ON CONFLICT (scope, key_hash, window_start)
        DO UPDATE SET
            count = {table}.count + 1,
            expires_at = EXCLUDED.expires_at
        RETURNING count
    """
    with transaction.atomic():
        with connection.cursor() as cursor:
            cursor.execute(
                sql,
                [scope.value, key_hash, window_start, expires_at],
            )
            count = cursor.fetchone()[0]
    retry_after = max(1, math.ceil((expires_at - now).total_seconds()))
    return RateLimitDecision(
        scope=scope.value,
        allowed=count <= limit,
        count=count,
        limit=limit,
        retry_after=retry_after,
        key_hash=key_hash,
    )


def _client_network(request):
    raw_value = request.META.get("REMOTE_ADDR", "unknown")
    if settings.TRUST_PROXY_HEADERS:
        raw_value = request.META.get("HTTP_X_FORWARDED_FOR", raw_value)
    try:
        return str(ipaddress.ip_address(str(raw_value).strip()))
    except ValueError:
        return "invalid-network"


def consume_request_limit(
    request, scope, *subject_parts, include_network=False
):
    actor = getattr(request, "user", None)
    actor_id = (
        actor.pk
        if actor is not None and getattr(actor, "is_authenticated", False)
        else "anonymous"
    )
    company_id = actor_company_id(actor) or "no-company"
    identity = [f"actor:{actor_id}", f"company:{company_id}"]
    identity.extend(subject_parts)
    if include_network:
        identity.append(f"network:{_client_network(request)}")
    decision = consume_rate_limit(scope, identity)
    if not decision.allowed and decision.count == decision.limit + 1:
        record_event_best_effort(
            event_type=AuditEventType.RATE_LIMIT_BLOCKED,
            actor=actor,
            resource_type=AuditResourceType.RATE_LIMIT,
            resource_id=decision.scope,
            outcome=AuditOutcome.RATE_LIMITED,
            metadata={"scope": decision.scope},
        )
    return decision


def enforce_api_rate_limit(
    request, scope, *subject_parts, include_network=False
):
    decision = consume_request_limit(
        request,
        scope,
        *subject_parts,
        include_network=include_network,
    )
    if not decision.allowed:
        raise RateLimited(wait=decision.retry_after)
    return decision


def legacy_rate_limited_response(decision, *, json=False):
    if json:
        response = JsonResponse(
            {"error": "Demasiadas solicitudes. Intente nuevamente más tarde."},
            status=429,
        )
    else:
        response = HttpResponse(
            "Demasiadas solicitudes. Intente nuevamente más tarde.",
            status=429,
            content_type="text/plain; charset=utf-8",
        )
    response["Retry-After"] = str(decision.retry_after)
    return response
