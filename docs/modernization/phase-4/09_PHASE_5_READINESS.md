# Phase 4 handoff to Phase 5

## Readiness decision

`SAFE_TO_BEGIN_FRAMEWORK_UPGRADE = YES`

This authorizes planning and executing a separately baselined Phase 5; it does
not authorize a framework or package upgrade inside Phase 4.

| Entry condition | Evidence |
| --- | --- |
| Clean requirements reproducible | 10 runtime direct dependencies, 3 test tools, exact 61-package lock, fresh install PASS |
| Tests and security gate green | 152 complete tests; 51/88/13 component suites; gate PASS |
| Celery decided | dead scaffold removed; no replacement |
| Channels/Daphne decided | intentionally retained; WebSocket regression PASS |
| PostgreSQL driver unambiguous | only psycopg2-binary 2.9.10 in clean environment |
| Migration files protected | 9/9 hashes match and apply from empty PostgreSQL |
| Runtime dependency completeness | Django/WSGI/ASGI/PDF/PostgreSQL startup and full suite PASS |
| Remaining advisories mapped | 5 critical and 53 high findings mapped by advisory to Phase 5, PDF or Channels work |
| Checkpoint preparation | explicit provenance and allowlist manifests; no staging/commit |

## Phase 5 guardrails

1. Capture a new database/media/worktree baseline before any version change.
2. Upgrade incrementally; do not combine Python, Django, Channels and PDF stack
   leaps without intermediate gates.
3. Preserve PostgreSQL-only settings and the nine migration files.
4. Run clean-environment install, fresh PostgreSQL migration, characterization,
   security, PDF, WebSocket, coverage and the release gate at each step.
5. Resolve Django/SQL parsing advisories in the framework track; coordinate
   crypto transitives; isolate PDF and Channels compatibility work when their
   major-version fixes require it.
6. Keep SQLite and clinical media protected and read-only.

## Production blockers carried forward

- External private-key and uncertain historical credential rotation evidence.
- Coordinated Git secret-history cleanup across remotes/clones/artifacts.
- Remaining dependency advisories: 5 critical, 53 high, 68 medium, 8 low and 1
  unrated in the complete clean test environment.
- Real TLS/proxy contract, exact production hosts/origins and HSTS
  subdomain/preload decision.
- CSP inline-script migration/CDN review, rate limiting and audit-trail work.

The next exact phase is `FASE 5 — PYTHON + DJANGO + RUNTIME DEPENDENCY
UPGRADE`. It is not executed by this handoff.
