"""Authorized reads for patient demographics and patient-facing lists."""

from django.db.models import Q

from .authorization import exams_accessible_by, patients_accessible_by


def patients_for_actor(actor):
    """Return enabled patients in the actor's authorized tenant scope."""
    return patients_accessible_by(actor).select_related("company").filter(
        enabled=True
    )


def get_patient_for_actor(actor, patient_id):
    """Return one enabled tenant-visible patient or raise DoesNotExist."""
    return patients_for_actor(actor).get(pk=patient_id)


def find_patient_by_identification(actor, identification):
    """Return the first tenant-visible patient with the supplied identifier."""
    return patients_accessible_by(actor).select_related("company").filter(
        identification=identification
    ).first()


def patient_exams_for_actor(actor, search_term=None):
    """Return tenant-scoped exam rows for the current patient listing."""
    queryset = exams_accessible_by(actor).select_related(
        "patient", "company", "type_exam"
    )
    if search_term:
        return queryset.filter(
            Q(patient__identification__icontains=search_term)
            | Q(patient__full_name__icontains=search_term)
        ).order_by("-date_exam")
    return queryset.order_by("-date_creation")
