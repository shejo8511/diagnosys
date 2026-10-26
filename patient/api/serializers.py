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


class PatientUpdateSerializer(PatientCreateSerializer):
    """Same transport normalization as create; unknown fields fail closed."""

    def to_internal_value(self, data):
        if isinstance(data, dict):
            forbidden = set(data) - set(self.fields)
            if forbidden:
                raise serializers.ValidationError({
                    name: ['This field is read-only or unsupported.']
                    for name in sorted(forbidden)
                })
        return super().to_internal_value(data)
