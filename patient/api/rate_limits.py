"""Patient update policy over the existing durable, HMAC-keyed limiter."""
from security_audit.catalog import AuditEventType, AuditOutcome, AuditResourceType, RateScope
from security_audit.rate_limits import RateLimited, consume_rate_limit
from security_audit.services import record_event_best_effort


def enforce_patient_update_limit(request, *, authorized_patient):
    # The caller must resolve the tenant-scoped Patient first. Cross-tenant and
    # unknown IDs both return 404 before quota handling; neither reveals a tenant.
    scope = RateScope.PATIENT_UPDATE
    decision = consume_rate_limit(scope, [
        f'actor:{request.user.pk}', f'company:{authorized_patient.company_id}',
    ])
    if not decision.allowed:
        if decision.count == decision.limit + 1:
            record_event_best_effort(
                event_type=AuditEventType.RATE_LIMIT_BLOCKED, actor=request.user,
                company_id=authorized_patient.company_id,
                resource_type=AuditResourceType.RATE_LIMIT, resource_id=scope,
                outcome=AuditOutcome.RATE_LIMITED, metadata={'scope': scope},
            )
        raise RateLimited(wait=decision.retry_after)
