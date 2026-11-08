# Phase 13B — Form and validation model

State is explicit: accepted base Patient/ETag, editable draft, derived dirty
fields, presentation errors, server field errors, general error, conflict state
and mutation pending state. A ref also prevents immediate double submission.
There is no optimistic cache write and mutation retry is explicitly false.

Only identification, full name and birthday are rendered as editable inputs.
The shared PatientFields preserves Create's labels, IDs, error associations and
native controls. Shared presentation helpers retain Create's existing future
birthday rule; Update does not apply it because the approved PATCH contract
does not contain that restriction. This does not modify backend validation.

Identification/name are trimmed for submission with the existing length limits
10/1000. PATCH includes only changed mutable fields. Legacy null birthdays can
remain unchanged and omitted; clearing a changed required birthday is invalid.
The adapter applies the three-field allowlist at runtime, not only in types.
Server-owned tenant/user/version/age/status/timestamps never enter the body.

Save is disabled when unchanged, invalid, pending or awaiting reconciliation.
Fields are locked during pending/conflict states to preserve the comparison
snapshot. Client validation focuses the first invalid field. Structured 400
field errors associate with inputs; a 409 produces a non-enumerating local
identification message. General errors do not echo technical server messages.
404 removes the form. 429 explains a validated Retry-After without auto-retry.
428, ambiguous transport/server results and invalid success metadata require
an explicit fresh comparison before another Save.
