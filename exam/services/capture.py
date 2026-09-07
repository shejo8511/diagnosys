"""Authorized image-capture application service."""

import base64
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

from PIL import Image
from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import transaction

from exam.selectors import get_exam_for_actor, samples_for_exam
from exam.services.exams import local_exam_date
from exam.services.samples import create_exam_sample
from security_audit.catalog import AuditEventType, AuditResourceType
from security_audit.services import record_event


@dataclass(frozen=True)
class CaptureResult:
    sample: object
    image_path: Path


@transaction.atomic
def capture_exam_sample(
    *, actor, exam_id, identification, type_exam_name, encoded_image
):
    """Authorize before decoding, persist the JPEG, then create its sample row."""
    exam = get_exam_for_actor(actor, exam_id)
    if (
        identification != exam.patient.identification
        or type_exam_name != exam.type_exam.name
    ):
        raise PermissionDenied("Capture identifiers do not match the exam.")

    unused_format, image_data = encoded_image.split(";base64,")
    image = Image.open(BytesIO(base64.b64decode(image_data)))
    image.load()
    if image.mode == "RGBA":
        image = image.convert("RGB")

    capture_number = samples_for_exam(actor, exam).count() + 1
    today = local_exam_date()
    folder_name = (
        f"{exam.pk}_{identification}_{type_exam_name}_{today}"
    )
    folder = Path(settings.MEDIA_EXAM_USUARIOS_ROOT, actor.username, folder_name)
    folder.mkdir(parents=True, exist_ok=True)
    base_url = (
        f"{settings.MEDIA_EXAMS_USUARIOS_URL.rstrip('/')}/"
        f"{actor.username}/{folder_name}"
    )
    filename = (
        f"{capture_number}_{exam.pk}_{identification}_{type_exam_name}_{today}.jpg"
    )
    image_path = folder / filename
    existed_before = image_path.exists()

    try:
        image.save(image_path, format="JPEG")
        sample = create_exam_sample(
            actor=actor,
            exam_id=exam.pk,
            name=filename,
            url_folder_sample=base_url,
            sample_url=f"{base_url}/{filename}",
            save_date=today,
            expected_patient_id=exam.patient_id,
            expected_type_exam_id=exam.type_exam_id,
            expected_company_id=exam.company_id,
        )
        record_event(
            event_type=AuditEventType.CAPTURE_CREATED,
            actor=actor,
            company_id=exam.company_id,
            resource_type=AuditResourceType.SAMPLE,
            resource_id=sample.pk,
        )
    except Exception:
        if not existed_before and image_path.exists():
            image_path.unlink()
        raise
    finally:
        image.close()

    return CaptureResult(sample=sample, image_path=image_path)
