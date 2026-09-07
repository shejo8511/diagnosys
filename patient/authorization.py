"""Tenant-aware querysets for clinical resources."""

from django.db.models import F

from company.authorization import companies_manageable_by

from .models import ExamSample, Patient, PatientExam


def patients_accessible_by(actor):
    """Patients belonging to a company the actor may manage."""
    company_ids = companies_manageable_by(actor).values("pk")
    return Patient.objects.filter(company_id__in=company_ids)


def exams_accessible_by(actor):
    """Exams whose direct and patient ownership agree within the actor's scope."""
    company_ids = companies_manageable_by(actor).values("pk")
    return PatientExam.objects.filter(
        company_id__in=company_ids,
        patient__company_id=F("company_id"),
    )


def samples_accessible_by(actor):
    """Samples with a coherent exam/patient/type graph in the actor's scope."""
    company_ids = companies_manageable_by(actor).values("pk")
    return ExamSample.objects.filter(
        company_id__in=company_ids,
        patient__company_id=F("company_id"),
        patientexam__company_id=F("company_id"),
        patientexam__patient_id=F("patient_id"),
        patientexam__type_exam_id=F("type_exam_id"),
    )
