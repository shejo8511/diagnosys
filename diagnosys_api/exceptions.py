"""Stable, sanitized DRF error representation for API v1."""

import logging

from django.core.exceptions import PermissionDenied as DjangoPermissionDenied
from django.http import Http404
from rest_framework import status
from rest_framework.exceptions import (
    APIException,
    AuthenticationFailed,
    MethodNotAllowed,
    NotAuthenticated,
    NotFound,
    ParseError,
    PermissionDenied,
    UnsupportedMediaType,
    ValidationError,
)
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


logger = logging.getLogger(__name__)


class Conflict(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "The requested operation conflicts with current state."
    default_code = "conflict"


class InvalidState(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "The resource is not in a valid state for this operation."
    default_code = "invalid_state"


def _classification(exc):
    if isinstance(exc, ValidationError | ParseError | UnsupportedMediaType):
        return "validation_error", "Invalid request.", True
    if isinstance(exc, NotAuthenticated | AuthenticationFailed):
        return "authentication_required", "Authentication required.", False
    if isinstance(exc, PermissionDenied | DjangoPermissionDenied):
        return "permission_denied", "Permission denied.", False
    if isinstance(exc, NotFound | Http404):
        return "not_found", "Resource not found.", False
    if isinstance(exc, Conflict):
        return "conflict", "The operation conflicts with current state.", False
    if isinstance(exc, InvalidState):
        return "invalid_state", "The resource is not in a valid state.", False
    if isinstance(exc, MethodNotAllowed):
        return "method_not_allowed", "Method not allowed.", False
    if isinstance(exc, APIException):
        return exc.get_codes(), "Request could not be completed.", False
    return "server_error", "An internal error occurred.", False


def api_exception_handler(exc, context):
    response = drf_exception_handler(exc, context)
    code, message, expose_details = _classification(exc)

    if response is None:
        logger.error("Unhandled API exception")
        return Response(
            {"error": {"code": code, "message": message, "details": {}}},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    details = response.data if expose_details else {}
    response.data = {
        "error": {"code": code, "message": message, "details": details}
    }
    return response
