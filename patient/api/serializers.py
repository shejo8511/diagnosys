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


class PatientSearchSerializer(serializers.Serializer):
    query = serializers.CharField(min_length=2, max_length=128, trim_whitespace=True)
    ordering = serializers.ChoiceField(
        choices=('full_name', '-full_name', 'date_updated', '-date_updated'),
        default='-date_updated',
        error_messages={'invalid_choice': 'Unsupported ordering value.'},
    )
    page = serializers.IntegerField(min_value=1, default=1)

    def to_internal_value(self, data):
        if not isinstance(data, dict):
            raise serializers.ValidationError({'request': ['Expected a JSON object.']})
        if set(data) - set(self.fields):
            # Field names themselves may contain sensitive input. Never reflect them.
            raise serializers.ValidationError({'request': ['Unsupported request fields.']})
        if 'query' in data and not isinstance(data['query'], str):
            raise serializers.ValidationError({'query': ['Expected a search string.']})
        if 'page' in data and type(data['page']) is not int:
            raise serializers.ValidationError({'page': ['Expected a positive integer.']})
        if 'ordering' in data and not isinstance(data['ordering'], str):
            raise serializers.ValidationError({'ordering': ['Unsupported ordering value.']})
        return super().to_internal_value(data)
