# Phase 8E report-access audit requirement

Viewing a clinical report is a sensitive read event. The future audit platform
must emit a privacy-minimal `CLINICAL_REPORT_ACCESSED` event for every attempted
report-file access, including successful and denied outcomes.

Recommended metadata is limited to actor technical ID, Exam/report technical
ID, timestamp, result and request correlation ID. It must not contain Patient
names or identification, report filenames, filesystem paths, PDF bytes,
clinical text, query-string PII, credentials or session material. The event
must be produced server-side at the authorization boundary so direct API use is
covered as well as React use.

Phase 8E does not invent a one-off log entry or partial audit table. The event
needs the cross-cutting retention, access control, integrity, failure policy
and correlation design of the preproduction audit foundation. Until that
platform is implemented and tested, report-access traceability remains a
production blocker.

`EVENT_REQUIRED = YES`

`EVENT_IMPLEMENTED = NO`

`PRE_PRODUCTION_BLOCKER = YES`
