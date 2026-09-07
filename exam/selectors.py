"""Authorized read operations for exam, sample, capture, and reporting flows."""

from patient.authorization import exams_accessible_by, samples_accessible_by

from .models import TypeExam


def enabled_exam_types():
    return TypeExam.objects.filter(enabled=True).order_by("-name")


def get_exam_type(type_exam_id):
    return TypeExam.objects.get(pk=type_exam_id)


def exams_for_actor(actor):
    return exams_accessible_by(actor).select_related(
        "company", "patient", "type_exam"
    )


def enabled_exams_for_actor(actor):
    return exams_for_actor(actor).filter(enabled=True).order_by("-date_exam")


def get_exam_for_actor(actor, exam_id):
    return exams_for_actor(actor).get(pk=exam_id)


def samples_for_exam(actor, exam):
    return samples_accessible_by(actor).select_related(
        "patient", "patientexam", "company", "type_exam"
    ).filter(patientexam=exam)
