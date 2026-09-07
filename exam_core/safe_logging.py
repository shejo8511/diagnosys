"""Allowlisted production logging: never format messages, args or tracebacks."""

from datetime import UTC, datetime
import json
import logging
from uuid import UUID


class SafeJsonFormatter(logging.Formatter):
    def format(self, record):
        request = getattr(record, "request", None)
        request_id = getattr(request, "request_id", None)
        if request_id is None:
            from security_audit.context import current_request_id
            request_id = current_request_id()
        try:
            request_id = str(UUID(str(request_id)))
        except (ValueError, TypeError, AttributeError):
            request_id = None
        event = "application_event"
        if record.name.startswith("django.request"):
            event = "http_response"
        elif record.name.startswith("django.security"):
            event = "request_rejected"
        elif record.name == "diagnosys_api.exceptions":
            event = "api_error"
        elif record.name == "exam_core.health":
            event = "readiness_unavailable"
        payload = {
            "time": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "level": {10: "DEBUG", 20: "INFO", 30: "WARNING", 40: "ERROR", 50: "CRITICAL"}.get(record.levelno, "OTHER"),
            "event": event,
            "request_id": request_id,
        }
        status = getattr(record, "status_code", None)
        if type(status) is int and 100 <= status <= 599:
            payload["status"] = status
        return json.dumps(payload, separators=(",", ":"))


def production_logging_config():
    named = {
        name: {"handlers": ["safe_console"], "level": "INFO", "propagate": False}
        for name in ("django", "diagnosys_api", "exam_core", "gunicorn", "daphne")
    }
    return {
        "version": 1,
        "disable_existing_loggers": True,
        "formatters": {"safe": {"()": "exam_core.safe_logging.SafeJsonFormatter"}},
        "handlers": {
            "safe_console": {
                "class": "logging.StreamHandler", "formatter": "safe",
                "stream": "ext://sys.stdout",
            }
        },
        "root": {"handlers": ["safe_console"], "level": "INFO"},
        "loggers": named,
    }
