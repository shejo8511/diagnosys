"""Cheap liveness plus loopback-only, non-diagnostic database readiness."""

import ipaddress
import logging

from django.db import DatabaseError, InterfaceError, connection
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe


logger = logging.getLogger(__name__)


@never_cache
@require_safe
def live(request):
    return JsonResponse({"status": "ok"})


@never_cache
@require_safe
def ready(request):
    try:
        local = ipaddress.ip_address(request.META.get("REMOTE_ADDR", "")).is_loopback
    except ValueError:
        local = False
    if not local:
        return JsonResponse({"status": "unavailable"}, status=404)
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            available = cursor.fetchone() == (1,)
    except (DatabaseError, InterfaceError):
        available = False
    if not available:
        logger.error("Readiness unavailable")
    return JsonResponse({"status": "ok" if available else "unavailable"}, status=200 if available else 503)
