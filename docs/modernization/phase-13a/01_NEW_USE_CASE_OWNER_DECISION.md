# New owner-approved use case

The owner explicitly authorized Patient Update in the Phase 13A RESUME request.

LEGACY_PATIENT_UPDATE_ROUTE = ABSENT.
LEGACY_PATIENT_UPDATE_REGRESSION = NOT_APPLICABLE.

Phase 7 intentionally omitted arbitrary update: no supported update business
case existed then. That historical decision and its documents remain unchanged.
Phase 13A supersedes the gap prospectively with a new capability, not legacy
parity. No legacy route, form or template is invented or removed.

Approved mutable fields: identification, full_name, birthday. Company ownership
cannot change. No-op means 200, same ETag, no version increment and no update
event. A same-Company identification collision is a sanitized 409.
React Update remains out of scope until a separately approved Phase 13B.
