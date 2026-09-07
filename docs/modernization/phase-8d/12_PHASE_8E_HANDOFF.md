# Phase 8E handoff

## Candidate evaluation

| Candidate | API readiness | Risk / dependency | Decision |
| --- | --- | --- | --- |
| Patient Update API then UI | no approved update service/contract | clinical write, lost-update/concurrency and audit unresolved | `NOT_READY` |
| Auth UI | session API exists | identity audit/rate limiting and production controls unresolved | `NOT_NEXT` |
| Exam Create | start API exists | write hands into legacy capture/report state; idempotency/audit open | `NOT_NEXT` |
| Reporting | authorized PDF resource exists; Blob pattern now proven | generation remains a write; PDF cache/CSP/audit UX needs its own review | `READY_AS_READ_ONLY_DELIVERY_SLICE` |
| Capture | service/API exists | camera/base64/filesystem/Channels and write risk remain high | `NOT_READY` |

## Exactly one recommended next slice

`NEXT_RECOMMENDED_STEP = REPORTING`

Scope it strictly as `REPORTING_READ_ONLY / REPORT_DELIVERY`: detect an
already-existing authorized report, fetch it on explicit demand through
`GET /api/v1/exams/{exam_id}/report/file/`, validate `application/pdf`, apply
an endpoint-specific cache/filename/privacy review, and clean up any Blob URL.
Do not call report generation, mutate report state, add a download shortcut,
or remove the legacy reporting workflow.

This is now the highest-readiness candidate because the tenant-scoped resource
endpoint exists and Phase 8D proves the central binary/error/lifecycle pattern.
It still requires an isolated security review of PDF embedding/delivery,
non-enumeration, CSP (`object-src`/`frame-src` versus a safer chosen renderer),
cache headers, accessibility and future access auditing. If that review finds
the existing-report availability contract insufficient, stop and choose
`API_COMPLETION` rather than expanding into generation mutations.

## Readiness and blockers

- frontend foundation, Patient Browser/Create, Exam Browser and Clinical Media
  View: PASS;
- full Patient Update: NO, contract absent;
- Auth UI: NO, sensitive controls incomplete;
- Exam Create: NO, clinical write continuation unresolved;
- full Reporting generation UI: NO; read-only delivery only is ready to assess;
- Capture: NO;
- template removal, Channels removal and SQLite deletion: NO.

Pre-production blockers remain the immutable clinical-read/write audit
platform, rate-limiting decisions, production `/app/` same-origin TLS/static
deployment, final hosts/origins/CSP/HSTS topology, external secret/history
rotation, Patient Update contract and legacy workflow parity.

`READY_FOR_PRODUCTION = NO`

`PHASE_8E_HANDOFF_STATUS = READY_FOR_EXPLICIT_AUTHORIZATION`
