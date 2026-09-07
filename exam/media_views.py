"""Authenticated, resource-scoped delivery for files below MEDIA_ROOT."""

from pathlib import Path

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.views.decorators.http import require_safe

from company.authorization import companies_manageable_by
from exam.models import TypeExam
from patient.authorization import exams_accessible_by, samples_accessible_by


def _stored_name_candidates(path):
    media_path = f"{settings.MEDIA_URL.rstrip('/')}/{path}"
    return {path, f"/{path}", media_path}


def _actor_can_read_media(actor, path):
    candidates = _stored_name_candidates(path)
    if samples_accessible_by(actor).filter(sample_url__in=candidates).exists():
        return True
    if exams_accessible_by(actor).filter(exam_url__in=candidates).exists():
        return True
    if companies_manageable_by(actor).filter(logo__in=candidates).exists():
        return True

    # Exam-type artwork is a shared catalog resource rather than tenant data.
    return TypeExam.objects.filter(
        enabled=True,
        type_exam_url__in=candidates,
    ).exists()


@login_required
@require_safe
def protected_media(request, path):
    """Serve only media referenced by a resource visible to the current actor."""
    media_root = Path(settings.MEDIA_ROOT).resolve()
    requested_file = (media_root / path).resolve()
    if requested_file == media_root or not requested_file.is_relative_to(media_root):
        raise Http404

    normalized_path = requested_file.relative_to(media_root).as_posix()
    if not _actor_can_read_media(request.user, normalized_path):
        raise Http404
    if not requested_file.is_file():
        raise Http404

    return FileResponse(requested_file.open("rb"))
