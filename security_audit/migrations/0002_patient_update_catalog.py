"""Extend the frozen catalogs; retain append-only triggers and old events."""
from django.db import migrations, models


EVENTS = [
    ('AUTH_LOGIN_SUCCESS', 'Auth Login Success'),
    ('AUTH_LOGIN_FAILURE', 'Auth Login Failure'),
    ('AUTH_LOGOUT', 'Auth Logout'), ('PASSWORD_CHANGED', 'Password Changed'),
    ('PATIENT_CREATED', 'Patient Created'), ('PATIENT_REUSED', 'Patient Reused'),
    ('patient.updated', 'Patient Updated'),
    ('EXAM_CREATED', 'Exam Created'), ('EXAM_REUSED', 'Exam Reused'),
    ('SAMPLE_CREATED', 'Sample Created'), ('SAMPLE_STATE_CHANGED', 'Sample State Changed'),
    ('CAPTURE_CREATED', 'Capture Created'), ('REPORT_GENERATED', 'Report Generated'),
    ('CLINICAL_MEDIA_VIEWED', 'Clinical Media Viewed'), ('REPORT_VIEWED', 'Report Viewed'),
    ('RATE_LIMIT_BLOCKED', 'Rate Limit Blocked'),
]
SCOPES = [
    ('AUTH_LOGIN', 'Auth Login'), ('PASSWORD_CHANGE', 'Password Change'),
    ('PATIENT_CREATE', 'Patient Create'), ('patient_update', 'Patient Update'),
    ('EXAM_CREATE', 'Exam Create'), ('CAPTURE', 'Capture'),
    ('REPORT_GENERATION', 'Report Generation'),
]


class Migration(migrations.Migration):
    dependencies = [('security_audit', '0001_initial')]

    operations = [
        migrations.RemoveConstraint(model_name='auditevent', name='audit_event_type_catalog'),
        migrations.RemoveConstraint(model_name='ratelimitbucket', name='rate_scope_catalog'),
        migrations.AlterField(
            model_name='auditevent', name='event_type',
            field=models.CharField(choices=EVENTS, max_length=64),
        ),
        migrations.AlterField(
            model_name='ratelimitbucket', name='scope',
            field=models.CharField(choices=SCOPES, max_length=64),
        ),
        migrations.AddConstraint(
            model_name='auditevent',
            constraint=models.CheckConstraint(
                condition=models.Q(event_type__in=[value for value, label in EVENTS]),
                name='audit_event_type_catalog',
            ),
        ),
        migrations.AddConstraint(
            model_name='ratelimitbucket',
            constraint=models.CheckConstraint(
                condition=models.Q(scope__in=[value for value, label in SCOPES]),
                name='rate_scope_catalog',
            ),
        ),
    ]
