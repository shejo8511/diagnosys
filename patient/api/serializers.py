"""Explicit Patient API representations and creation input."""

from rest_framework import serializers

from patient.models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = (
            "id",
            "full_name",
            "identification",
            "birthday",
            "age",
            "date_creation",
            "date_updated",
            "enabled",
        )
        read_only_fields = fields


class PatientCreateSerializer(serializers.Serializer):
    identification = serializers.CharField(max_length=10)
    full_name = serializers.CharField(max_length=1000)
    birthday = serializers.DateField()
