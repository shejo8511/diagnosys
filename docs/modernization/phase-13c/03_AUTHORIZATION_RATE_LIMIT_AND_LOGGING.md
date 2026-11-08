# Phase 13C — authorization, rate limits and logging

Search uses `patients_for_actor`. Ordinary users and staff retain the existing
Company-owner scope; staff status alone grants no broader visibility. Superusers
retain the existing platform-wide read contract. Counts use that same authorized
queryset. No new authorization model or client-controlled tenant is introduced.

The existing durable limiter applies patient_search at 30 requests/60 seconds.
It uses the existing HMAC over scope plus authenticated actor and server-derived
Company identity. A superuser with no attached Company retains the existing
no-company marker; the client cannot select or forge it. Actor/Company/scope
buckets are independent. Authenticated invalid attempts consume quota; session
and CSRF checks run before the handler. Storage failure fails closed.

Neither raw/normalized query nor a query hash, Patient identifier/name or request
body enters the limiter key or bucket state. The first rejected attempt retains
the existing RATE_LIMIT_BLOCKED event with scope-only metadata and Retry-After.
There is no per-search success event or result-ID audit log.

Production SafeJsonFormatter emits only its existing allowlisted event, level,
time, request_id and safe status. It does not format request messages, bodies,
query strings or tracebacks. Targeted tests cover safe failure logs, audit values
and keys. API errors are displayed through fixed UI messages, never raw backend
messages/details.

The existing GET search privacy limitation remains a separate deprecation
question. This change does not claim that all historical clients stopped using it.
