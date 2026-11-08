from django.db import models


class AuditEventType(models.TextChoices):
    AUTH_LOGIN_SUCCESS = "AUTH_LOGIN_SUCCESS"
    AUTH_LOGIN_FAILURE = "AUTH_LOGIN_FAILURE"
    AUTH_LOGOUT = "AUTH_LOGOUT"
    PASSWORD_CHANGED = "PASSWORD_CHANGED"
    PATIENT_CREATED = "PATIENT_CREATED"
    PATIENT_REUSED = "PATIENT_REUSED"
    PATIENT_UPDATED = "patient.updated", "Patient Updated"
    EXAM_CREATED = "EXAM_CREATED"
    EXAM_REUSED = "EXAM_REUSED"
    SAMPLE_CREATED = "SAMPLE_CREATED"
    SAMPLE_STATE_CHANGED = "SAMPLE_STATE_CHANGED"
    CAPTURE_CREATED = "CAPTURE_CREATED"
    REPORT_GENERATED = "REPORT_GENERATED"
    CLINICAL_MEDIA_VIEWED = "CLINICAL_MEDIA_VIEWED"
    REPORT_VIEWED = "REPORT_VIEWED"
    RATE_LIMIT_BLOCKED = "RATE_LIMIT_BLOCKED"


class AuditOutcome(models.TextChoices):
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    DENIED = "DENIED"
    RATE_LIMITED = "RATE_LIMITED"


class AuditSource(models.TextChoices):
    API = "API"
    LEGACY = "LEGACY"
    SERVICE = "SERVICE"


class AuditResourceType(models.TextChoices):
    USER = "USER"
    PATIENT = "PATIENT"
    EXAM = "EXAM"
    SAMPLE = "SAMPLE"
    REPORT = "REPORT"
    RATE_LIMIT = "RATE_LIMIT"


class RateScope(models.TextChoices):
    AUTH_LOGIN = "AUTH_LOGIN"
    PASSWORD_CHANGE = "PASSWORD_CHANGE"
    PATIENT_CREATE = "PATIENT_CREATE"
    PATIENT_UPDATE = "patient_update", "Patient Update"
    EXAM_CREATE = "EXAM_CREATE"
    CAPTURE = "CAPTURE"
    REPORT_GENERATION = "REPORT_GENERATION"
    PATIENT_SEARCH = "patient_search", "Patient Search"


AUDIT_METADATA_ALLOWLIST = {
    AuditEventType.RATE_LIMIT_BLOCKED: frozenset({"scope"}),
    AuditEventType.PATIENT_UPDATED: frozenset({
        "changed_fields", "previous_lock_version", "new_lock_version",
    }),
}
