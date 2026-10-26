# Phase 13B handoff

Current checkpoint: BLOCKED_FOR_USER_ACTION. Live dependency audits reject the
unchanged baseline (Python: 57 unapproved advisories; npm: 3 High). This is not a
validated staged candidate. Dependency remediation requires separate owner
authorization; no exception expansion or automatic lock changes are allowed.

Do not start React Patient Update until the Phase 13A candidate is reviewed and
its commit explicitly approved. No commit/push is performed by Phase 13A.

Future UI requirements: retain the detail GET ETag; send exactly one If-Match
with PATCH; handle 412 as stale data requiring an explicit refresh/review;
never retry a mutation automatically. Display field errors and sanitized 409;
respect Retry-After for 429. Company, age and revisions remain read-only.

No-op returns 200 with the same ETag and no update event. Existing detail JSON
is unchanged. Do not expose version internals as editable inputs.
This handoff is not production approval: Twisted and TLS blockers remain.
