# Phase 9 request correlation model

`security_audit.middleware.RequestIdMiddleware` is first in Django's middleware
list. For every HTTP request it generates a UUIDv4, attaches the UUID to
`request.request_id`, binds it with API/legacy source in a request-local
`contextvars` context and returns it as `X-Request-ID`. Context tokens are reset
in `finally`, preventing leakage between requests/workers.

Client-supplied `X-Request-ID` is ignored. The reference Nginx proxy also clears
the header before forwarding, but Django remains authoritative even if another
proxy fails to do so. A future trusted upstream-ID design would need syntax and
length validation plus an explicit trusted-hop contract; it is not enabled.

Audit services consume the bound UUID without passing request objects into
domain services. Calls outside an HTTP context receive a fresh UUID and source
`SERVICE`. HTTP paths beginning `/api/` use source `API`; current Django routes
use `LEGACY`.

The identifier is random correlation data only. It contains no user, tenant,
patient, network, credential, path or clinical component. Tests prove distinct
server UUIDs, incoming-header rejection, response presence and equality between
successful clinical-access responses and their audit records.

The header is an operational correlation aid, not authentication,
authorization, idempotency or a trusted client assertion.
