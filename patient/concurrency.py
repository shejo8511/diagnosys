"""PII-free revision tokens and HTTP-independent precondition failures."""
import re


class MissingPatientRevision(Exception):
    pass


class InvalidPatientRevision(Exception):
    pass


class StalePatientRevision(Exception):
    pass


class PatientIdentificationConflict(Exception):
    pass


def patient_etag(patient):
    return f'"patient-{patient.pk}-v{patient.lock_version}"'


def require_patient_revision(patient, expected_etag):
    if expected_etag is None:
        raise MissingPatientRevision
    if not isinstance(expected_etag, str) or len(expected_etag) > 100:
        raise InvalidPatientRevision
    token = expected_etag.strip(' \t')
    if not re.fullmatch(r'"patient-[1-9][0-9]*-v(?:0|[1-9][0-9]*)"', token):
        raise InvalidPatientRevision
    if token != patient_etag(patient):
        raise StalePatientRevision
