"""Add only the Patient search quota; preserve existing bucket data.

Reversal requires that no bucket uses patient_search. Removing active search
buckets is a separate operational decision, never an automatic data migration.
"""
from django.db import migrations, models


SCOPES = [
    ('AUTH_LOGIN', 'Auth Login'),
    ('PASSWORD_CHANGE', 'Password Change'),
    ('PATIENT_CREATE', 'Patient Create'),
    ('patient_update', 'Patient Update'),
    ('EXAM_CREATE', 'Exam Create'),
    ('CAPTURE', 'Capture'),
    ('REPORT_GENERATION', 'Report Generation'),
    ('patient_search', 'Patient Search'),
]


class Migration(migrations.Migration):
    dependencies = [('security_audit', '0002_patient_update_catalog')]

    operations = [
        migrations.RemoveConstraint(
            model_name='ratelimitbucket', name='rate_scope_catalog',
        ),
        migrations.AlterField(
            model_name='ratelimitbucket', name='scope',
            field=models.CharField(choices=SCOPES, max_length=64),
        ),
        migrations.AddConstraint(
            model_name='ratelimitbucket',
            constraint=models.CheckConstraint(
                condition=models.Q(scope__in=[value for value, label in SCOPES]),
                name='rate_scope_catalog',
            ),
        ),
    ]
