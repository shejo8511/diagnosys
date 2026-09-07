"""Intentional clinical API representations and action inputs."""

from django.urls import reverse
from rest_framework import serializers

from exam.models import TypeExam
from patient.models import ExamSample, Patient, PatientExam


class PatientSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ("id", "full_name", "identification", "birthday", "age")
        read_only_fields = fields


class TypeExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypeExam
        fields = ("id", "name", "description")
        read_only_fields = fields


class ExamSampleSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ExamSample
        fields = (
            "id",
            "name",
            "save_date",
            "select",
            "diagnostic",
            "date_creation",
            "date_updated",
            "enabled",
            "image_url",
        )
        read_only_fields = fields

    def get_image_url(self, sample):
        request = self.context.get("request")
        path = reverse(
            "api-v1:exam:sample-image",
            kwargs={"exam_id": sample.patientexam_id, "sample_id": sample.pk},
        )
        return request.build_absolute_uri(path) if request else path


class ExamSummarySerializer(serializers.ModelSerializer):
    patient = PatientSummarySerializer(read_only=True)
    type_exam = TypeExamSerializer(read_only=True)

    class Meta:
        model = PatientExam
        fields = (
            "id",
            "patient",
            "type_exam",
            "date_exam",
            "date_creation",
            "date_updated",
            "enabled",
        )
        read_only_fields = fields


class ExamDetailSerializer(ExamSummarySerializer):
    samples = serializers.SerializerMethodField()
    report_url = serializers.SerializerMethodField()

    class Meta(ExamSummarySerializer.Meta):
        fields = ExamSummarySerializer.Meta.fields + (
            "diagnostic_general",
            "exam_reason",
            "results",
            "additional_procedures",
            "samples",
            "report_url",
        )

    def get_samples(self, exam):
        samples = self.context.get("samples", ())
        return ExamSampleSerializer(
            samples, many=True, context=self.context
        ).data

    def get_report_url(self, exam):
        if not exam.exam_url:
            return None
        request = self.context.get("request")
        path = reverse("api-v1:exam:report-file", kwargs={"exam_id": exam.pk})
        return request.build_absolute_uri(path) if request else path


class StartExamSerializer(serializers.Serializer):
    identification = serializers.CharField(max_length=10)
    full_name = serializers.CharField(max_length=1000)
    birthday = serializers.DateField()
    type_exam_id = serializers.IntegerField(min_value=1)


class ReportStateSerializer(serializers.Serializer):
    selected_sample_ids = serializers.ListField(
        child=serializers.IntegerField(min_value=1), allow_empty=True
    )
    sample_diagnostics = serializers.DictField(
        child=serializers.CharField(max_length=1000, allow_blank=True),
        required=False,
        default=dict,
    )
    diagnostic_general = serializers.CharField(max_length=2500, allow_blank=True)
    exam_reason = serializers.CharField(
        max_length=2500, allow_blank=True, allow_null=True, required=False
    )
    results = serializers.CharField(
        max_length=2500, allow_blank=True, allow_null=True, required=False
    )
    additional_procedures = serializers.CharField(
        max_length=2500, allow_blank=True, allow_null=True, required=False
    )

    def validate_selected_sample_ids(self, values):
        if len(values) != len(set(values)):
            raise serializers.ValidationError("Sample identifiers must be unique.")
        return values


class CaptureSerializer(serializers.Serializer):
    image = serializers.CharField(trim_whitespace=False)

    def validate_image(self, value):
        if ";base64," not in value or not value.startswith("data:image/"):
            raise serializers.ValidationError("A base64 image data URL is required.")
        return value


class ReportResultSerializer(serializers.Serializer):
    exam_id = serializers.IntegerField(read_only=True)
    filename = serializers.CharField(read_only=True)
    report_url = serializers.CharField(read_only=True)
