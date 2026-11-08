# Audit and privacy

patient.updated uses the existing append-only AuditEvent table, application
guards and PostgreSQL mutation-denial trigger. One new catalog migration extends
the event/rate constraints without changing historical migrations or triggers.

Successful real mutation stores actor/Company/Patient technical IDs, request ID,
timestamp, outcome and source. Metadata is exactly changed_fields (sorted unique
allowlisted names), previous_lock_version and new_lock_version. The metadata
validator rejects arbitrary values, invalid fields and non-unit transitions.

No identification/name/birthday values, before/after values, body, raw ETag,
cookie or CSRF token are recorded. No-op emits no patient.updated event.
Denied, stale and invalid clinical writes emit no new denied-write event:
existing write services have no such catalog/policy. Do not invent a second
framework or unbounded privacy-bearing denial log. Rate-limit blocks retain the
existing once-per-blocked-window best-effort event.

Patient mutation and mandatory success audit are transaction-bound/fail-closed.
A rate-limit storage outage fails closed; a blocked-bucket audit outage does
not permit the request.
