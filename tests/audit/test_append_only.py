from uuid import uuid4

import pytest
from django.db import DatabaseError, connection, transaction

from security_audit.catalog import (
    AuditEventType,
    AuditResourceType,
)
from security_audit.models import AuditEvent, AuditMutationError
from security_audit.services import record_event


pytestmark = pytest.mark.django_db


def _event(actor):
    return record_event(
        event_type=AuditEventType.PATIENT_CREATED,
        actor=actor,
        resource_type=AuditResourceType.PATIENT,
        resource_id=987654,
    )


def test_audit_event_has_technical_minimal_fields(domain_data):
    event = _event(domain_data["user_a"])

    assert event.occurred_at is not None
    assert event.actor_user_id == domain_data["user_a"].pk
    assert event.company_id == domain_data["company_a"].pk
    assert event.resource_id == "987654"
    assert event.metadata == {}
    assert event.request_id != uuid4()


def test_application_level_update_and_delete_are_rejected(domain_data):
    event = _event(domain_data["user_a"])

    event.outcome = "FAILURE"
    with pytest.raises(AuditMutationError):
        event.save()
    with pytest.raises(AuditMutationError):
        event.delete()
    with pytest.raises(AuditMutationError):
        AuditEvent.objects.filter(pk=event.pk).update(outcome="FAILURE")
    with pytest.raises(AuditMutationError):
        AuditEvent.objects.filter(pk=event.pk).delete()


@pytest.mark.parametrize("statement", ["UPDATE", "DELETE"])
def test_postgresql_trigger_rejects_raw_update_and_delete(domain_data, statement):
    event = _event(domain_data["user_a"])
    if statement == "UPDATE":
        sql = "UPDATE security_audit_auditevent SET outcome = %s WHERE id = %s"
        values = ["FAILURE", event.pk]
    else:
        sql = "DELETE FROM security_audit_auditevent WHERE id = %s"
        values = [event.pk]

    with pytest.raises(DatabaseError), transaction.atomic():
        with connection.cursor() as cursor:
            cursor.execute(sql, values)

    assert AuditEvent.objects.filter(pk=event.pk).exists()


def test_arbitrary_metadata_is_rejected(domain_data):
    with pytest.raises(ValueError, match="non-allowlisted"):
        record_event(
            event_type=AuditEventType.PATIENT_CREATED,
            actor=domain_data["user_a"],
            resource_type=AuditResourceType.PATIENT,
            resource_id=domain_data["patient_a"].pk,
            metadata={"patient_name": "Phase9 Synthetic Patient"},
        )
