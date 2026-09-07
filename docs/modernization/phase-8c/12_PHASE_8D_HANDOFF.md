# Phase 8D handoff

## Candidate evaluation

| Candidate | API readiness | Risk / value / dependency | Decision |
| --- | --- | --- | --- |
| Patient Update API then UI | no approved service/contract | new clinical write semantics and lost-update policy unresolved | `NOT_READY` |
| Auth UI | session API exists | sensitive identity boundary; rate limiting/audit not complete | `NOT_NEXT` |
| Exam Create | start API exists | clinical write coupled to legacy Sample/capture/report continuation | `NOT_NEXT` |
| Clinical Media View | protected resource-ID API exists and is tenant-tested | read-only, high Exam Detail value; deserves isolated privacy/security UX | `READY_NEXT` |
| Reporting | generation/file APIs exist | write/resource audit, PDF and state ambiguity | `NOT_NEXT` |
| Capture | service/API exists | camera/base64/filesystem/Channels complexity | `NOT_READY` |

## Exactly one recommended next slice

`NEXT_RECOMMENDED_SLICE = CLINICAL_MEDIA_VIEW`

This is the safest Phase 8D candidate because it can remain read-only, uses an
existing tenant-scoped resource-ID endpoint, adds direct value to the migrated
Exam Detail and does not require CSRF/write retry/idempotency or legacy camera
JavaScript. The slice must independently review authorization/non-enumeration,
content type, loading/error behavior, image privacy, browser caching, CSP,
access auditing and the decision not to expose storage URLs. It must not grow
into Capture, Sample mutation, report viewing or bulk download.

Patient Update remains unsafe without an approved backend business contract;
Patient Create success provides no new evidence to change that. Auth UI,
Exam Create and Reporting are higher-risk writes. Capture remains explicitly
unsafe for the next slice.

## Remaining pre-production blockers

- immutable privacy-preserving Patient create/reuse audit events;
- durable rate limiting and reviewed concurrency/idempotency constraints;
- `/app/` production assets/fallback and same-origin TLS proxy deployment;
- final hosts/origins, CSP and HSTS topology;
- external secret/history rotation;
- approved Patient Update/lost-update contract;
- media-access audit and caching policy;
- legacy capture/report/WebSocket workflows and templates still required.

`SAFE_TO_COMPLETE_PATIENT_UPDATE_API = NO`

`SAFE_TO_MIGRATE_CLINICAL_MEDIA_UI = YES_AS_EXPLICIT_ISOLATED_SLICE`

`READY_FOR_PRODUCTION = NO`

`PHASE_8D_HANDOFF_STATUS = READY_FOR_EXPLICIT_AUTHORIZATION`
