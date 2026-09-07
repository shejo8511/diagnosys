from uuid import uuid4

from .catalog import AuditSource
from .context import bind_request_context, reset_request_context


class RequestIdMiddleware:
    """Generate the only canonical request ID and ignore client-supplied IDs."""

    response_header = "X-Request-ID"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request_id = uuid4()
        source = (
            AuditSource.API
            if request.path.startswith("/api/")
            else AuditSource.LEGACY
        )
        request.request_id = request_id
        tokens = bind_request_context(request_id, source)
        try:
            response = self.get_response(request)
            response[self.response_header] = str(request_id)
            return response
        finally:
            reset_request_context(tokens)
