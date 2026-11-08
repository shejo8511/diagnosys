"""Patient-specific status codes use the shared sanitized error envelope."""
from rest_framework.exceptions import APIException


class PreconditionRequired(APIException):
    status_code = 428
    default_code = 'precondition_required'
    default_detail = 'An If-Match precondition is required.'


class PreconditionFailed(APIException):
    status_code = 412
    default_code = 'precondition_failed'
    default_detail = 'The Patient revision has changed.'


class IdentificationConflict(APIException):
    status_code = 409
    default_code = 'patient_identification_conflict'
    default_detail = 'The identification conflicts with current state.'
