# Phase 9 audit architecture

## Ownership and boundary

`security_audit` owns cross-cutting security evidence and operational rate-limit
state. It does not own users, companies, patients, exams, samples or reports and
does not move any domain model. Domain services emit controlled events at their
existing transaction boundaries; authorized delivery adapters emit successful
clinical-read events after authentication, tenant authorization and resource
validation.

No audit API, UI or Django admin registration exists in Phase 9. A future read
surface requires a separately reviewed privileged authorization and disclosure
design.

## Event schema

`AuditEvent` contains `id`, `occurred_at`, controlled `event_type`, nullable
technical `actor_user_id` and `company_id`, controlled `resource_type`, string
technical `resource_id`, controlled `outcome`, UUID `request_id`, controlled
`source` and JSON `metadata`.

The evidence deliberately uses plain technical identifiers rather than foreign
keys. Deletion of a business row therefore cannot cascade-delete its history.
The trade-off is that database referential integrity is intentionally not
claimed for historical actor/resource identifiers.

The controlled event catalog is:

- authentication success/failure/logout and password change;
- patient create/reuse and exam create/reuse;
- sample create/state change and capture create;
- report generate/view and clinical media view;
- rate-limit blocked.

Database check constraints also restrict event type, outcome, resource type and
source to their catalogs.

## Privacy model

Technical IDs and the server-generated request UUID are sufficient for
correlation. Events never automatically copy `request.POST`, serializer data,
model dictionaries, bodies or headers. Patient name/identification/birthday,
diagnostics, report or image contents, passwords, cookies, CSRF/session tokens,
filesystem paths, plaintext IP addresses and User-Agent are excluded.

Metadata is deny-by-default. The only Phase 9 allowlisted key is `scope` on the
minimal `RATE_LIMIT_BLOCKED` event; values must be scalar. Every other event has
an empty object. Tests submit synthetic sensitive sentinels and prove none are
serialized into evidence.

## Append-only mechanism

Application protection rejects model `save()` after insert, instance and
queryset delete, queryset update and bulk update. No mutation interface is
published. PostgreSQL adds a `BEFORE UPDATE OR DELETE` row trigger that raises
SQLSTATE `55000`; raw SQL mutation tests prove it is active.

The trigger does not prevent rollback of the transaction that inserted an
event. `TRUNCATE` remains a privileged operational capability for test database
lifecycle or a future explicitly authorized retention procedure.

`APPEND_ONLY` is not mathematical immutability against a PostgreSQL superuser,
table owner able to disable triggers, physical backup operator or history
administrator. Database roles, backups and operational access still require
external least-privilege controls.

## Transaction and failure semantics

Mandatory business-write evidence is inserted inside the service's
`transaction.atomic` boundary. An audit storage failure rolls back the database
mutation; capture/report services additionally compensate the newly written or
replaced file. Successful protected clinical reads are fail-closed at their
delivery adapter. Authentication failure/logout and the bounded blocked-rate
signal are explicitly best-effort because their primary security action must
still complete during an audit outage.

The complete classification and rationale are in
`02_AUDIT_FAILURE_POLICY.md`.

## Retention

`RETENTION_POLICY = REQUIRES_PRODUCT/LEGAL_DECISION`.

Phase 9 introduces no automatic AuditEvent purge. Legal/product owners must
define jurisdiction, purpose, access, retention duration, legal hold, export
and authorized destruction before any deletion procedure is designed.
Operational `RateLimitBucket` records are not audit evidence and have a
separate bounded cleanup command.
