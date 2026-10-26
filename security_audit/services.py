from django.core.exceptions import ObjectDoesNotExist
from django.db import DatabaseError

from .catalog import (
    AUDIT_METADATA_ALLOWLIST,
    AuditEventType,
    AuditOutcome,
    AuditResourceType,
    AuditSource,
)
from .context import current_audit_source, current_request_id
from .models import AuditEvent


def actor_company_id(actor):
    if actor is None or not getattr(actor, "is_authenticated", False):
        return None
    try:
        return actor.Empresa.pk
    except (AttributeError, ObjectDoesNotExist):
        return None


def _validated_choice(value, choice_type, label):
    try:
        return choice_type(value)
    except ValueError as exc:
        raise ValueError(f"Unsupported audit {label}.") from exc


def _validated_metadata(event_type, metadata):
    values = dict(metadata or {})
    allowed = AUDIT_METADATA_ALLOWLIST.get(event_type, frozenset())
    if not set(values).issubset(allowed):
        raise ValueError("Audit metadata contains a non-allowlisted key.")
    if event_type == AuditEventType.PATIENT_UPDATED:
        fields = values.get("changed_fields")
        previous = values.get("previous_lock_version")
        current = values.get("new_lock_version")
        if (
            set(values) != allowed
            or not isinstance(fields, list)
            or not fields
            or any(not isinstance(name, str) for name in fields)
            or not set(fields).issubset({"identification", "full_name", "birthday", "age"})
            or fields != sorted(set(fields))
            or type(previous) is not int
            or type(current) is not int
            or previous < 0
            or current != previous + 1
        ):
            raise ValueError("Invalid Patient update audit metadata.")
        return values
    for value in values.values():
        if not isinstance(value, (str, int, bool, type(None))):
            raise ValueError("Audit metadata values must be scalar.")
    return values


def record_event(
    *,
    event_type,
    actor,
    resource_type,
    resource_id,
    outcome=AuditOutcome.SUCCESS,
    company_id=None,
    source=None,
    metadata=None,
):
    event_type = _validated_choice(event_type, AuditEventType, "event type")
    outcome = _validated_choice(outcome, AuditOutcome, "outcome")
    resource_type = _validated_choice(
        resource_type, AuditResourceType, "resource type"
    )
    source = _validated_choice(
        source or current_audit_source(), AuditSource, "source"
    )
    actor_id = (
        actor.pk
        if actor is not None and getattr(actor, "is_authenticated", False)
        else None
    )
    return AuditEvent.objects.create(
        event_type=event_type,
        actor_user_id=actor_id,
        company_id=company_id if company_id is not None else actor_company_id(actor),
        resource_type=resource_type,
        resource_id=str(resource_id),
        outcome=outcome,
        request_id=current_request_id(),
        source=source,
        metadata=_validated_metadata(event_type, metadata),
    )


def record_event_best_effort(**values):
    """Return False only for storage outages covered by an explicit policy."""
    try:
        record_event(**values)
    except DatabaseError:
        return False
    return True
