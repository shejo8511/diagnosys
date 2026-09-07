"""Exam, sample, capture, reporting and clinical-media API adapters."""

import binascii
import mimetypes
from pathlib import Path

from PIL import UnidentifiedImageError
from django.conf import settings
from django.http import FileResponse, Http404
from django.urls import reverse
from django.db.models import Q
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from diagnosys_api.exceptions import InvalidState
from diagnosys_api.pagination import BoundedPageNumberPagination
from exam.selectors import (
    enabled_exams_for_actor,
    get_exam_for_actor,
    samples_for_exam,
)
from exam.services.capture import capture_exam_sample
from exam.services.exams import start_exam_session
from exam.services.reports import ReportGenerationError, generate_exam_report
from exam.services.samples import update_exam_report_state
from patient.models import ExamSample, PatientExam
from security_audit.catalog import (
    AuditEventType,
    AuditResourceType,
    RateScope,
)
from security_audit.rate_limits import enforce_api_rate_limit
from security_audit.services import record_event

from .serializers import (
    CaptureSerializer,
    ExamDetailSerializer,
    ExamSampleSerializer,
    ExamSummarySerializer,
    ReportResultSerializer,
    ReportStateSerializer,
    StartExamSerializer,
)


EXAM_ORDERING = {
    "date_exam": "date_exam",
    "-date_exam": "-date_exam",
    "date_updated": "date_updated",
    "-date_updated": "-date_updated",
}


def _exam_or_404(actor, exam_id):
    try:
        return get_exam_for_actor(actor, exam_id)
    except PatientExam.DoesNotExist:
        raise Http404 from None


def _exam_context(request, exam):
    return {
        "request": request,
        "samples": samples_for_exam(request.user, exam).order_by("pk"),
    }


def _resource_path(stored_name):
    raw_name = str(stored_name or "")
    media_prefix = settings.MEDIA_URL.strip("/") + "/"
    normalized = raw_name.lstrip("/")
    if normalized.startswith(media_prefix):
        normalized = normalized[len(media_prefix):]
    media_root = Path(settings.MEDIA_ROOT).resolve()
    candidate = (media_root / normalized).resolve()
    if candidate == media_root or not candidate.is_relative_to(media_root):
        raise Http404
    if not candidate.is_file():
        raise Http404
    return candidate


class ExamListView(APIView):
    pagination_class = BoundedPageNumberPagination

    def get(self, request):
        queryset = enabled_exams_for_actor(request.user)
        search = request.query_params.get("search")
        if search:
            queryset = queryset.filter(
                Q(patient__identification__icontains=search)
                | Q(patient__full_name__icontains=search)
            )
        ordering_input = request.query_params.get("ordering", "-date_exam")
        try:
            ordering = EXAM_ORDERING[ordering_input]
        except KeyError:
            raise ValidationError({"ordering": ["Unsupported ordering value."]}) from None
        queryset = queryset.order_by(ordering, "pk")
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request, view=self)
        data = ExamSummarySerializer(page, many=True).data
        return paginator.get_paginated_response(data)


class StartExamView(APIView):
    def post(self, request):
        enforce_api_rate_limit(request, RateScope.EXAM_CREATE)
        serializer = StartExamSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = start_exam_session(actor=request.user, **serializer.validated_data)
        context = _exam_context(request, session.exam)
        return Response(ExamDetailSerializer(session.exam, context=context).data)


class ExamDetailView(APIView):
    def get(self, request, exam_id):
        exam = _exam_or_404(request.user, exam_id)
        return Response(
            ExamDetailSerializer(exam, context=_exam_context(request, exam)).data
        )


class ReportStateView(APIView):
    def post(self, request, exam_id):
        serializer = ReportStateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            exam = update_exam_report_state(
                actor=request.user,
                exam_id=exam_id,
                **serializer.validated_data,
            )
        except (PatientExam.DoesNotExist, ExamSample.DoesNotExist):
            raise Http404 from None
        return Response(
            ExamDetailSerializer(exam, context=_exam_context(request, exam)).data
        )


class CaptureView(APIView):
    def post(self, request, exam_id):
        enforce_api_rate_limit(request, RateScope.CAPTURE, f"exam:{exam_id}")
        serializer = CaptureSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        exam = _exam_or_404(request.user, exam_id)
        try:
            result = capture_exam_sample(
                actor=request.user,
                exam_id=exam.pk,
                identification=exam.patient.identification,
                type_exam_name=exam.type_exam.name,
                encoded_image=serializer.validated_data["image"],
            )
        except (ValueError, binascii.Error, UnidentifiedImageError, OSError):
            raise ValidationError({"image": ["Invalid image payload."]}) from None
        return Response(
            ExamSampleSerializer(result.sample, context={"request": request}).data,
            status=201,
        )


class GenerateReportView(APIView):
    def post(self, request, exam_id):
        enforce_api_rate_limit(
            request, RateScope.REPORT_GENERATION, f"exam:{exam_id}"
        )
        _exam_or_404(request.user, exam_id)
        try:
            report = generate_exam_report(
                actor=request.user,
                username=request.user.username,
                exam_id=exam_id,
            )
        except (PatientExam.DoesNotExist, ReportGenerationError):
            raise InvalidState from None
        report_url = reverse("api-v1:exam:report-file", kwargs={"exam_id": exam_id})
        payload = {
            "exam_id": report.exam.pk,
            "filename": report.filename,
            "report_url": request.build_absolute_uri(report_url),
        }
        return Response(ReportResultSerializer(payload).data)


class ReportFileView(APIView):
    def get(self, request, exam_id):
        exam = _exam_or_404(request.user, exam_id)
        path = _resource_path(exam.exam_url)
        record_event(
            event_type=AuditEventType.REPORT_VIEWED,
            actor=request.user,
            company_id=exam.company_id,
            resource_type=AuditResourceType.REPORT,
            resource_id=exam.pk,
        )
        response = FileResponse(
            path.open("rb"),
            content_type="application/pdf",
            as_attachment=False,
            filename="clinical-report.pdf",
        )
        response["Cache-Control"] = "private, no-store"
        response["Pragma"] = "no-cache"
        return response


class SampleImageView(APIView):
    def get(self, request, exam_id, sample_id):
        exam = _exam_or_404(request.user, exam_id)
        try:
            sample = samples_for_exam(request.user, exam).get(pk=sample_id)
        except ExamSample.DoesNotExist:
            raise Http404 from None
        path = _resource_path(sample.sample_url)
        record_event(
            event_type=AuditEventType.CLINICAL_MEDIA_VIEWED,
            actor=request.user,
            company_id=exam.company_id,
            resource_type=AuditResourceType.SAMPLE,
            resource_id=sample.pk,
        )
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        response = FileResponse(
            path.open("rb"),
            content_type=content_type,
            as_attachment=False,
            filename="sample-image.jpg",
        )
        response["Cache-Control"] = "private, no-store"
        response["Pragma"] = "no-cache"
        return response
