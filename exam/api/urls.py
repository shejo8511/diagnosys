from django.urls import path

from .views import (
    CaptureView,
    ExamDetailView,
    ExamListView,
    GenerateReportView,
    ReportFileView,
    ReportStateView,
    SampleImageView,
    StartExamView,
)


urlpatterns = [
    path("exams/", ExamListView.as_view(), name="list"),
    path("exams/start/", StartExamView.as_view(), name="start"),
    path("exams/<int:exam_id>/", ExamDetailView.as_view(), name="detail"),
    path(
        "exams/<int:exam_id>/report-state/",
        ReportStateView.as_view(),
        name="report-state",
    ),
    path(
        "exams/<int:exam_id>/capture/",
        CaptureView.as_view(),
        name="capture",
    ),
    path(
        "exams/<int:exam_id>/report/",
        GenerateReportView.as_view(),
        name="generate-report",
    ),
    path(
        "exams/<int:exam_id>/report/file/",
        ReportFileView.as_view(),
        name="report-file",
    ),
    path(
        "exams/<int:exam_id>/samples/<int:sample_id>/image/",
        SampleImageView.as_view(),
        name="sample-image",
    ),
]
