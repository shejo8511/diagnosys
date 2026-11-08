from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('patient', '0021_patientexam_additional_procedures_and_more')]

    operations = [
        migrations.AddField(
            model_name='patient', name='lock_version',
            field=models.PositiveBigIntegerField(default=0, editable=False),
        ),
    ]
