"""Resolve authorized exam artifacts without demographic or date-based lookup.

Callers must authorize the server-owned exam/sample graph before calling here.
Stored references are exact locations, never hints for filesystem discovery.
"""

from dataclasses import dataclass
import mimetypes
from pathlib import Path

from django.conf import settings


class ArtifactReferenceError(ValueError):
    """An artifact reference is missing, invalid or outside approved storage."""


@dataclass(frozen=True)
class ReportSample:
    name: str
    diagnostic: str
    resource_path: Path


def _roots():
    configured = Path(settings.MEDIA_ROOT)
    if not configured.is_absolute() or configured.is_symlink():
        raise ArtifactReferenceError("Invalid artifact storage configuration.")
    root = configured.resolve(strict=True)
    protected = (Path(settings.BASE_DIR).resolve(),
                 Path(__file__).resolve().parents[2], Path.home().resolve())
    if not root.is_dir() or any(p == root or p.is_relative_to(root) for p in protected):
        raise ArtifactReferenceError("Invalid artifact storage configuration.")
    configured_exams = Path(settings.MEDIA_EXAM_USUARIOS_ROOT)
    exams = configured_exams.resolve(strict=False)
    if (not configured_exams.is_absolute() or configured_exams.is_symlink()
            or exams == root or not exams.is_relative_to(root)):
        raise ArtifactReferenceError("Invalid artifact storage configuration.")
    return root, exams


def _reference_path(reference):
    """Accept stored media names/URLs, never remote URLs or arbitrary local paths."""
    raw = str(reference or "")
    if (not raw or raw.startswith("//") or any(c in raw for c in ("\\", "\x00", ":", "%", "?", "#"))
            or any(part in (".", "..") for part in raw.split("/"))):
        raise ArtifactReferenceError("Invalid artifact reference.")
    name = raw.lstrip("/")
    prefix = settings.MEDIA_URL.strip("/") + "/"
    if name.startswith(prefix):
        name = name[len(prefix):]
    root, exams = _roots()
    unresolved = root / name
    if any(part.is_symlink() for part in (unresolved, *unresolved.parents) if part != root and part.is_relative_to(root)):
        raise ArtifactReferenceError("Linked artifact references are not permitted.")
    candidate = unresolved.resolve(strict=False)
    if candidate == exams or not candidate.is_relative_to(exams):
        raise ArtifactReferenceError("Artifact reference is outside approved storage.")
    return candidate


def _report_reference(exam):
    path = _reference_path(exam.exam_url)
    if path.suffix.lower() != ".pdf":
        raise ArtifactReferenceError("Invalid report reference.")
    return path


def resolve_exam_artifact_namespace(exam):
    """Preserve an existing report namespace; otherwise use immutable IDs."""
    if exam.exam_url:
        return _report_reference(exam).parent
    root, exams = _roots()
    if not exam.pk or not exam.company_id:
        raise ArtifactReferenceError("An artifact requires a persisted exam.")
    candidate = exams / f"company-{int(exam.company_id)}" / f"exam-{int(exam.pk)}"
    return _reference_path(candidate.relative_to(root).as_posix())


def media_reference(path, *, include_media_prefix=False):
    root, unused_exams = _roots()
    relative = path.relative_to(root).as_posix()
    if _reference_path(relative) != path:
        raise ArtifactReferenceError("Invalid artifact reference.")
    prefix = settings.MEDIA_URL.rstrip("/") if include_media_prefix else ""
    return f"{prefix}/{relative}"


def resolve_report_output_path(exam):
    if exam.exam_url:
        return _report_reference(exam)
    path = resolve_exam_artifact_namespace(exam) / "report.pdf"
    return _reference_path(media_reference(path))


def resolve_capture_output_path(exam, capture_number):
    path = resolve_exam_artifact_namespace(exam) / f"sample-{int(capture_number)}.jpg"
    return _reference_path(media_reference(path))


def resolve_sample_resource_path(exam, sample):
    if (sample.patientexam_id != exam.pk or sample.company_id != exam.company_id
            or sample.patient_id != exam.patient_id or sample.type_exam_id != exam.type_exam_id):
        raise ArtifactReferenceError("Invalid sample graph.")
    reference = str(sample.sample_url or "")
    if not reference:
        name = str(sample.name or "")
        if not name or "/" in name or "\\" in name or not sample.url_folder_sample:
            raise ArtifactReferenceError("Missing sample reference.")
        reference = f"{sample.url_folder_sample.rstrip('/')}/{name}"
    path = _reference_path(reference)
    media_type, unused_encoding = mimetypes.guess_type(path.name)
    if not media_type or not media_type.startswith("image/") or not path.is_file():
        raise ArtifactReferenceError("Sample resource is unavailable.")
    return path
