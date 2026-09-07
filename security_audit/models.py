from django.db import models

from .catalog import (
    AuditEventType,
    AuditOutcome,
    AuditResourceType,
    AuditSource,
    RateScope,
)


class AuditMutationError(RuntimeError):
    """Raised when application code attempts to mutate audit evidence."""


class ImmutableAuditQuerySet(models.QuerySet):
    def update(self, **kwargs):
        raise AuditMutationError("Audit events are append-only.")

    def delete(self):
        raise AuditMutationError("Audit events are append-only.")

    def bulk_update(self, objs, fields, batch_size=None):
        raise AuditMutationError("Audit events are append-only.")


class AuditEvent(models.Model):
    occurred_at = models.DateTimeField(auto_now_add=True, db_index=True)
    event_type = models.CharField(max_length=64, choices=AuditEventType.choices)
    actor_user_id = models.BigIntegerField(null=True, blank=True)
    company_id = models.BigIntegerField(null=True, blank=True)
    resource_type = models.CharField(
        max_length=32, choices=AuditResourceType.choices
    )
    resource_id = models.CharField(max_length=64)
    outcome = models.CharField(max_length=16, choices=AuditOutcome.choices)
    request_id = models.UUIDField(db_index=True)
    source = models.CharField(max_length=16, choices=AuditSource.choices)
    metadata = models.JSONField(default=dict, blank=True)

    objects = ImmutableAuditQuerySet.as_manager()

    class Meta:
        ordering = ("occurred_at", "pk")
        constraints = [
            models.CheckConstraint(
                condition=models.Q(event_type__in=AuditEventType.values),
                name="audit_event_type_catalog",
            ),
            models.CheckConstraint(
                condition=models.Q(outcome__in=AuditOutcome.values),
                name="audit_outcome_catalog",
            ),
            models.CheckConstraint(
                condition=models.Q(resource_type__in=AuditResourceType.values),
                name="audit_resource_catalog",
            ),
            models.CheckConstraint(
                condition=models.Q(source__in=AuditSource.values),
                name="audit_source_catalog",
            ),
        ]

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise AuditMutationError("Audit events are append-only.")
        return super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise AuditMutationError("Audit events are append-only.")


class RateLimitBucket(models.Model):
    scope = models.CharField(max_length=64, choices=RateScope.choices)
    key_hash = models.CharField(max_length=64)
    window_start = models.DateTimeField()
    count = models.PositiveIntegerField(default=0)
    expires_at = models.DateTimeField(db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("scope", "key_hash", "window_start"),
                name="rate_bucket_scope_key_window_uniq",
            ),
            models.CheckConstraint(
                condition=models.Q(scope__in=RateScope.values),
                name="rate_scope_catalog",
            ),
            models.CheckConstraint(
                condition=models.Q(count__gte=1),
                name="rate_bucket_positive_count",
            ),
        ]
