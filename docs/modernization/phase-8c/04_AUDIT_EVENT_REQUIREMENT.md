# Phase 8C Patient Create audit-event requirement

Phase 3D explicitly requires audit events for Patient create/update/delete
decisions. Phase 7 also marks `POST /api/v1/patients/` as a future-audit write.
The current service stores `create_by` on new rows, but mutable model fields and
timestamps are not an immutable, centralized audit trail.

An eventual after-commit event should distinguish at least:

- `PATIENT_CREATED` for HTTP 201;
- `PATIENT_REUSED` (or an outcome on the same event type) for HTTP 200;
- relevant denied/conflict outcomes without clinical payloads.

It may contain event version, UTC timestamp, correlation ID, pseudonymous
actor/tenant/target identifiers, source component and outcome/reason. It must
not contain Patient name, identification, birthday, request/response bodies,
session/CSRF values, diagnostic data, media, filesystem paths, or secrets.

The audit platform needs append-only storage, retention/privacy policy,
least-privilege access, sink-failure semantics and redaction/tenant tests. None
is implemented opportunistically in this frontend slice.

`EVENT_REQUIRED = YES`

`IMPLEMENTED = NO`

`PRE_PRODUCTION_BLOCKER = YES`

`PATIENT_CREATE_AUDIT_EVENT_REQUIRED = YES`
