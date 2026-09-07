# Phase 6 handoff

## Readiness decision

`PHASE_5_STATUS = PASS`

The reproducible runtime boundary is now suitable for beginning Phase 6's
internal modularization work. This decision authorizes no Phase 6 change by
itself.

| Next-work boundary | Ready? | Reason |
| --- | --- | --- |
| modular-monolith foundation | YES | final platform, tests, security gate, data fingerprints, and exact lock pass |
| domain-boundary documentation | YES | existing behavior is characterized and must remain unchanged |
| incremental service extraction | YES, only within a separately approved Phase 6 plan | security/tenant invariants provide regression protection |
| API foundation / `/api/v1` | NO | explicitly deferred; DRF presence is not authorization to build an API |
| remove Channels | NO | reachable, required, and security-tested runtime |
| remove SQLite legacy artifact | NO | preserved read-only reconciliation evidence |
| Redis/Celery/task queue | NO | no demonstrated requirement and outside scope |
| production deployment | NO | external and operational blockers remain |

## Stable Phase 6 baseline

- CPython 3.13.15, Django 5.2.17 LTS, PostgreSQL 17.5.
- Channels 4.3.2 and Daphne 4.2.3 with the existing in-memory layer.
- xhtml2pdf 0.2.17, ReportLab 4.4.10, Pillow 12.3.0.
- 10 direct runtime dependencies; 57 exact lock entries.
- 52 characterization, 88 strict security-baseline, 13 security-hardening,
  and 153 full-suite tests.
- 78.39% coverage with no application coverage regression.
- zero known findings in the final live dependency audit.
- nine protected migrations and all real-data/media fingerprints unchanged.

## Constraints to carry forward

1. Preserve externally observable behavior and tenant authorization before
   moving logic across module boundaries.
2. Work in small extraction checkpoints with characterization, all security
   suites, the release gate, and PostgreSQL-only tests after each boundary.
3. Do not combine modularization with an API, frontend, queue, database,
   Channels, PDF-engine, media-storage, deployment, or migration redesign.
4. Do not edit or regenerate the nine protected migrations.
5. Keep `db.sqlite3` read-only and outside runtime configuration.
6. Preserve user/mixed-provenance work and continue checkpoint manifests; do
   not stage or commit automatically.
7. Re-run the dependency audit when the lock changes or before a release.

## Pre-production blockers still open

- rotate external private keys/secrets and coordinate revocation;
- clean secret-bearing Git history through a separately approved procedure;
- configure and verify the real TLS termination and trusted-proxy contract;
- approve exact production hosts and HTTPS CSRF origins;
- design and enforce a Content Security Policy;
- approve HSTS subdomain and preload posture;
- implement risk-appropriate rate limiting;
- implement an auditable clinical/security event trail.

Dependency security for the verified Phase 5 lock is resolved, but the above
items keep `READY_FOR_PRODUCTION = NO`.

## Next exact step

After explicit user authorization, begin:

**FASE 6 — MODULAR MONOLITH FOUNDATION + DOMAIN BOUNDARIES + SERVICE
EXTRACTION**

Do not begin API work and do not execute Phase 6 automatically.

`PHASE_6_HANDOFF_STATUS = READY_FOR_EXPLICIT_AUTHORIZATION`
