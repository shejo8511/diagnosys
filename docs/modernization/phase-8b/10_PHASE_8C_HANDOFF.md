# Phase 8C handoff

## Candidate evaluation

| Candidate | API readiness | Risk/dependency | Decision |
| --- | --- | --- | --- |
| Patient Create | existing approved service/API and CSRF foundation | focused clinical write; no legacy JS dependency | `READY_NEXT` |
| Patient Update API then UI | approved contract/service absent | backend contract and write risk unresolved | `NOT_READY` |
| Auth UI | session API exists | sensitive stable boundary; rate/audit work remains | `NOT_NEXT` |
| Exam Create | start API exists | opens Sample/capture/report workflow coupling | `NOT_NEXT` |
| Clinical Media View | protected endpoint exists | clinical image security/UX deserves isolated slice | `NOT_NEXT` |
| Capture | backend service exists | camera/base64/filesystem/Channels risk | `NOT_READY` |
| Reporting | backend service exists | PDF/media/write/audit risk | `NOT_READY` |

## Exactly one recommended next slice

`NEXT_RECOMMENDED_SLICE = PATIENT_CREATE`

Patient Create is the best Phase 8C candidate because Phase 8 already found
its service/API safe to migrate, the React Session/CSRF/Query foundation is now
stable across two read-only browsers, and it offers useful incremental value
without inheriting legacy capture or report JavaScript. It must remain a
separate authorized slice with field-contract review, validation/error UX,
tenant tests, CSRF tests, duplicate-submission handling, audit/rate-limit
assessment, and explicit cache invalidation. This document does not execute it.

## Constraints and production blockers

- `/app/` static delivery/fallback and same-origin proxy are designed, not deployed;
- TLS proxy, final hosts/origins, CSP, and HSTS topology remain operational work;
- external secret/history rotation remains open;
- durable rate limiting and auditable write/media events remain open;
- Patient Update lacks an approved contract/service;
- clinical media, capture, reporting, and WebSocket UI remain legacy;
- no Django template is safe to remove yet.

`READY_FOR_PRODUCTION = NO`

`PHASE_8C_HANDOFF_STATUS = READY_FOR_EXPLICIT_AUTHORIZATION`
