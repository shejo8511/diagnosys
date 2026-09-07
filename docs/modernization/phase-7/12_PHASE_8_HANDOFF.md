# Phase 8 handoff

## Readiness decision

`PHASE_7_STATUS = PASS`

| Next-work boundary | Ready? | Reason |
| --- | --- | --- |
| same-origin frontend foundation | YES | auth bootstrap/session, current context and core clinical workflows have stable v1 adapters |
| React + TypeScript + Vite tooling | YES, only within explicit Phase 8 authorization | can begin alongside the working templates through an incremental strangler boundary |
| Patient update UI | PARTIAL | no existing Patient-update business service was invented; keep unavailable until separately specified |
| remove Django templates/forms | NO | current frontend remains the production behavior and regression baseline |
| remove Channels/Daphne | NO | capture transport remains functional and security-tested |
| mobile token authentication | NO | OAuth2/OIDC evaluation is documented, not implemented |
| CORS/separate-origin deployment | NO | current origin contract is same-origin |
| production deployment | NO | external/operational blockers remain |

## Stable Phase 8 baseline

- Python 3.13.15, Django 5.2.17, DRF 3.18.0, PostgreSQL 17.5.
- `/api/v1/`, URL versioning, SessionAuthentication, CSRF and authenticated
  domain defaults.
- JSON-only API rendering/parsing; no production browsable API.
- 18 method/path operations: 9 reads, 6 writes and 3 domain actions.
- 52 characterization, 88 security, 13 hardening, 14 architecture, 19
  service, 46 API and 232 full-suite tests.
- 82.70% total and 95.58% API-module coverage.
- zero Critical/High advisories, model/schema changes or new dependencies.
- all data/media/migration fingerprints unchanged.

## Constraints to carry forward

1. keep `/api/v1` contracts and standard error representation stable;
2. reuse Phase 6 services/selectors; never move writes into React or API
   serializers;
3. keep first-party frontend same-origin with Session + CSRF;
4. migrate page/feature slices incrementally while templates remain working;
5. do not expose storage paths, secrets or client-selected tenant ownership;
6. do not implement Patient edit/delete until a real service contract exists;
7. do not remove Channels, templates, forms or SQLite reconciliation evidence;
8. keep PostgreSQL-only synthetic tests and the security gate mandatory;
9. no automatic repository-wide staging or commit.

## Production work still open

- rotate external private keys/secrets and clean secret-bearing Git history;
- configure TLS termination/trusted proxy and exact hosts/HTTPS origins;
- define CSP and HSTS subdomain/preload posture;
- implement durable, deployment-aware rate limiting for login/password,
  capture, report generation and future external endpoints (no fake in-memory
  claim and no Redis introduced by Phase 7);
- implement an auditable clinical/security event trail for every write/action
  and protected clinical-media access identified in the endpoint catalog.

## Next exact phase

After explicit user authorization:

**FASE 8 — FRONTEND FOUNDATION + REACT + TYPESCRIPT + VITE + INCREMENTAL
STRANGLER MIGRATION**

Start with build/runtime integration, same-origin CSRF/session handling and one
low-risk read-only slice. Do not replace the complete template frontend in one
step.

`PHASE_8_HANDOFF_STATUS = READY_FOR_EXPLICIT_AUTHORIZATION`
