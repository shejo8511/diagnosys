from contextvars import ContextVar
from uuid import UUID, uuid4

from .catalog import AuditSource


_request_id = ContextVar("diagnosys_request_id", default=None)
_request_source = ContextVar("diagnosys_request_source", default=None)


def bind_request_context(request_id, source):
    return _request_id.set(UUID(str(request_id))), _request_source.set(source)


def reset_request_context(tokens):
    request_id_token, source_token = tokens
    _request_source.reset(source_token)
    _request_id.reset(request_id_token)


def current_request_id():
    return _request_id.get() or uuid4()


def current_audit_source():
    return _request_source.get() or AuditSource.SERVICE
