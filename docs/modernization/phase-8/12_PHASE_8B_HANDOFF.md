# Phase 8B handoff

## Readiness

| Candidate | Ready? | Evidence / constraint |
| --- | --- | --- |
| Auth UI | NO for next slice | API exists, but legacy login is stable and auth/rate-limit/audit work is higher risk |
| Patient create | YES for a later explicit slice | POST service and CSRF foundation exist; it is a clinical write needing focused UX/audit validation |
| Patient update API then UI | NO | no approved business contract or service; must not be invented |
| Exam list/detail | YES and recommended next | read-only v1 list/detail are tenant-scoped, security-tested and avoid legacy capture/report JS |
| Capture | NO | image, filesystem and Channels workflow is high risk |

## Exactly one recommended next slice

`NEXT_RECOMMENDED_SLICE = EXAM_LIST_DETAIL`

This is the safest incremental value because the two read contracts already
exist, authorization/non-enumeration tests are mature, no mutation/CSRF/audit
event is introduced, and the slice can stop before samples actions, capture,
report generation, protected media, and WebSockets. Patient create has user
value but is a clinical write; auth UI changes a sensitive stable boundary;
Patient update still has a genuine API gap.

Do not execute that slice without explicit Phase 8B authorization.

## Constraints carried forward

1. Keep React under an explicit prefix and Django templates operational.
2. Keep native centralized fetch, Session + CSRF, same-origin proxy, and v1
   error shapes.
3. Keep server selectors as tenant authority; frontend filtering is never
   access control.
4. Do not add Patient update, capture, reporting, WebSocket or auth mutation
   merely while building Exam read pages.
5. Retain strict typecheck, lint, 31+ frontend tests, 232+ backend tests,
   security gate, npm audit and data/media hashes.
6. Do not version `node_modules`, `dist`, coverage, Vite caches or secrets.

## Production blockers retained

- production `/app/` static/fallback and same-origin reverse-proxy design is
  documented but not deployed;
- TLS proxy, exact hosts/origins, CSP, and accepted HSTS subdomain/preload
  posture remain operational work;
- external secrets/history rotation remains open;
- durable rate limiting and auditable write/clinical-media events remain open;
- Patient update remains without an approved contract.

`READY_FOR_PRODUCTION = NO`

`PHASE_8B_HANDOFF_STATUS = READY_FOR_EXPLICIT_AUTHORIZATION`
