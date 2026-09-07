# Phase 9 handoff

## Decision

`PHASE_9_STATUS = PASS`

`CODE_SECURITY_FOUNDATION = PASS`

`READY_FOR_PRODUCTION = NO`

The automated security foundation is complete: request correlation, mandatory
privacy-minimal audit evidence, durable cross-worker rate limiting, explicit
write-safety gates, same-origin Nginx topology, strict React CSP, production
configuration validation and reproducible preproduction checks all pass.
Production remains blocked only by the explicitly external/operational actions
listed in the gate results and security contract.

## Frontend continuation

`SAFE_TO_RESUME_FRONTEND_MIGRATION = YES`

`NEXT_RECOMMENDED_STEP = AUTH_UI`

Auth UI is the only next candidate whose current backend mutation already has
SessionAuthentication/CSRF characterization, centralized login limiting,
success/failure/logout audit semantics, canonical 429 handling and no pending
clinical idempotency contract. Its migration must keep same-origin session/CSRF,
must not introduce token/JWT storage, must handle `rate_limited` and
`Retry-After`, and must preserve the legacy UI until characterization and
rollback evidence pass.

| Candidate | Safe now | Gate |
| --- | --- | --- |
| Auth UI | **YES** | migrate presentation only; preserve backend auth/security contracts |
| Exam Create | **NO** | add uniqueness/concurrency and approved idempotency/replay design |
| Report Generation | **NO** | generation serialization/version + idempotent replay |
| Capture | **NO** | unique reservation, cross-worker file/concurrency and replay safety |
| Patient Update | **NO** | ETag/version `If-Match` lost-update protection |
| Django template removal | **NO** | legacy workflows remain required |
| Channels removal | **NO** | WebSocket UI/workflow remains required |
| SQLite removal | **NO** | legacy delta/freeze policy remains unresolved; do not write it |

Phase 10 must not weaken React CSP, proxy Origin behavior, tenant checks, CSRF,
request IDs, audit placement, rate-limit policy or the existing 279/90 gates.
It must not combine Auth UI migration with production secret/history operations
or any clinical mutation slice.

## Parallel operational track

Before any production release, owners must complete external key/credential
rotation and revocation, coordinated Git-history remediation, real TLS/domain
and private-backend deployment, capture body-size policy, audit retention/legal
decision and the explicit HSTS subdomain/preload decision. These are not reasons
to falsify the completed automated foundation, but they remain hard release
blockers.
