from django.db import migrations, models


AUDIT_TRIGGER_SQL = """
CREATE OR REPLACE FUNCTION security_audit_reject_event_mutation()
RETURNS trigger AS $$
BEGIN
    RAISE EXCEPTION 'Audit events are append-only.' USING ERRCODE = '55000';
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER security_audit_event_append_only
BEFORE UPDATE OR DELETE ON security_audit_auditevent
FOR EACH ROW EXECUTE FUNCTION security_audit_reject_event_mutation();
"""

AUDIT_TRIGGER_REVERSE_SQL = """
DROP TRIGGER IF EXISTS security_audit_event_append_only
ON security_audit_auditevent;
DROP FUNCTION IF EXISTS security_audit_reject_event_mutation();
"""


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="AuditEvent",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("occurred_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                (
                    "event_type",
                    models.CharField(
                        choices=[
                            ("AUTH_LOGIN_SUCCESS", "Auth Login Success"),
                            ("AUTH_LOGIN_FAILURE", "Auth Login Failure"),
                            ("AUTH_LOGOUT", "Auth Logout"),
                            ("PASSWORD_CHANGED", "Password Changed"),
                            ("PATIENT_CREATED", "Patient Created"),
                            ("PATIENT_REUSED", "Patient Reused"),
                            ("EXAM_CREATED", "Exam Created"),
                            ("EXAM_REUSED", "Exam Reused"),
                            ("SAMPLE_CREATED", "Sample Created"),
                            ("SAMPLE_STATE_CHANGED", "Sample State Changed"),
                            ("CAPTURE_CREATED", "Capture Created"),
                            ("REPORT_GENERATED", "Report Generated"),
                            ("CLINICAL_MEDIA_VIEWED", "Clinical Media Viewed"),
                            ("REPORT_VIEWED", "Report Viewed"),
                            ("RATE_LIMIT_BLOCKED", "Rate Limit Blocked"),
                        ],
                        max_length=64,
                    ),
                ),
                ("actor_user_id", models.BigIntegerField(blank=True, null=True)),
                ("company_id", models.BigIntegerField(blank=True, null=True)),
                (
                    "resource_type",
                    models.CharField(
                        choices=[
                            ("USER", "User"),
                            ("PATIENT", "Patient"),
                            ("EXAM", "Exam"),
                            ("SAMPLE", "Sample"),
                            ("REPORT", "Report"),
                            ("RATE_LIMIT", "Rate Limit"),
                        ],
                        max_length=32,
                    ),
                ),
                ("resource_id", models.CharField(max_length=64)),
                (
                    "outcome",
                    models.CharField(
                        choices=[
                            ("SUCCESS", "Success"),
                            ("FAILURE", "Failure"),
                            ("DENIED", "Denied"),
                            ("RATE_LIMITED", "Rate Limited"),
                        ],
                        max_length=16,
                    ),
                ),
                ("request_id", models.UUIDField(db_index=True)),
                (
                    "source",
                    models.CharField(
                        choices=[
                            ("API", "Api"),
                            ("LEGACY", "Legacy"),
                            ("SERVICE", "Service"),
                        ],
                        max_length=16,
                    ),
                ),
                ("metadata", models.JSONField(blank=True, default=dict)),
            ],
            options={"ordering": ("occurred_at", "pk")},
        ),
        migrations.CreateModel(
            name="RateLimitBucket",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "scope",
                    models.CharField(
                        choices=[
                            ("AUTH_LOGIN", "Auth Login"),
                            ("PASSWORD_CHANGE", "Password Change"),
                            ("PATIENT_CREATE", "Patient Create"),
                            ("EXAM_CREATE", "Exam Create"),
                            ("CAPTURE", "Capture"),
                            ("REPORT_GENERATION", "Report Generation"),
                        ],
                        max_length=64,
                    ),
                ),
                ("key_hash", models.CharField(max_length=64)),
                ("window_start", models.DateTimeField()),
                ("count", models.PositiveIntegerField(default=0)),
                ("expires_at", models.DateTimeField(db_index=True)),
            ],
        ),
        migrations.AddConstraint(
            model_name="auditevent",
            constraint=models.CheckConstraint(
                condition=models.Q(
                    event_type__in=(
                        "AUTH_LOGIN_SUCCESS",
                        "AUTH_LOGIN_FAILURE",
                        "AUTH_LOGOUT",
                        "PASSWORD_CHANGED",
                        "PATIENT_CREATED",
                        "PATIENT_REUSED",
                        "EXAM_CREATED",
                        "EXAM_REUSED",
                        "SAMPLE_CREATED",
                        "SAMPLE_STATE_CHANGED",
                        "CAPTURE_CREATED",
                        "REPORT_GENERATED",
                        "CLINICAL_MEDIA_VIEWED",
                        "REPORT_VIEWED",
                        "RATE_LIMIT_BLOCKED",
                    )
                ),
                name="audit_event_type_catalog",
            ),
        ),
        migrations.AddConstraint(
            model_name="auditevent",
            constraint=models.CheckConstraint(
                condition=models.Q(
                    outcome__in=("SUCCESS", "FAILURE", "DENIED", "RATE_LIMITED")
                ),
                name="audit_outcome_catalog",
            ),
        ),
        migrations.AddConstraint(
            model_name="auditevent",
            constraint=models.CheckConstraint(
                condition=models.Q(
                    resource_type__in=(
                        "USER",
                        "PATIENT",
                        "EXAM",
                        "SAMPLE",
                        "REPORT",
                        "RATE_LIMIT",
                    )
                ),
                name="audit_resource_catalog",
            ),
        ),
        migrations.AddConstraint(
            model_name="auditevent",
            constraint=models.CheckConstraint(
                condition=models.Q(source__in=("API", "LEGACY", "SERVICE")),
                name="audit_source_catalog",
            ),
        ),
        migrations.AddConstraint(
            model_name="ratelimitbucket",
            constraint=models.UniqueConstraint(
                fields=("scope", "key_hash", "window_start"),
                name="rate_bucket_scope_key_window_uniq",
            ),
        ),
        migrations.AddConstraint(
            model_name="ratelimitbucket",
            constraint=models.CheckConstraint(
                condition=models.Q(
                    scope__in=(
                        "AUTH_LOGIN",
                        "PASSWORD_CHANGE",
                        "PATIENT_CREATE",
                        "EXAM_CREATE",
                        "CAPTURE",
                        "REPORT_GENERATION",
                    )
                ),
                name="rate_scope_catalog",
            ),
        ),
        migrations.AddConstraint(
            model_name="ratelimitbucket",
            constraint=models.CheckConstraint(
                condition=models.Q(count__gte=1),
                name="rate_bucket_positive_count",
            ),
        ),
        migrations.RunSQL(
            sql=AUDIT_TRIGGER_SQL,
            reverse_sql=AUDIT_TRIGGER_REVERSE_SQL,
        ),
    ]
