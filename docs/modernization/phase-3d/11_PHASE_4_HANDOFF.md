# Phase 3D handoff to Phase 4

## Phase 3D conclusion

The production-settings overlay, error-output hardening, deployment checks,
dependency advisory inventory and reusable security gate are complete. The
phase passes its stabilization scope while explicitly withholding production
authorization.

## Phase 4 readiness

| Candidate activity | Readiness | Guardrail |
| --- | --- | --- |
| Consolidate repository layout and tracked artifacts | Yes | Preserve the dirty-worktree inventory, protected hashes and user-owned changes; no destructive cleanup. |
| Version the nine protected pending migration files | Yes | Verify all nine inventory hashes and migration graph before committing; do not regenerate them. |
| Clean/classify dependencies | Yes | Start with reachability and ownership; every removal/change must pass the security gate. |
| Evaluate Celery removal | Yes | Prove runtime/task usage first; evaluation does not authorize removal. |
| Begin framework/dependency upgrades | No | Resolve repository/dependency plan and use incremental, separately reviewed upgrade steps. |
| Remove SQLite | No | It remains a protected historical artifact until a separately approved archival/removal decision. |

## Production blockers carried forward

- 159 dependency advisories, including 5 critical and 61 high findings.
- External private-key rotation evidence is absent and required.
- Coordinated Git history scanning/cleanup and uncertain historical credential
  rotation are required.
- Real TLS/proxy topology, exact host/origin values and HSTS subdomain/preload
  decisions are not configured or approved.
- CSP enforcement requires inline-script migration and third-party CDN review.
- Internet-facing authentication/capture rate limiting and a structured,
  privacy-preserving audit trail remain planned controls.

## Required Phase 4 entry conditions

1. Re-capture worktree, database, SQLite and media baselines before mutation.
2. Keep `diagnosysdb`, real media and `db.sqlite3` read-only during tests.
3. Run all test work only against the fail-closed local PostgreSQL harness and
   temporary media.
4. Preserve `exam_core.settings_production`, the deployment warnings and
   `scripts/security_gate.sh` as release gates.
5. Do not combine repository cleanup, dependency removal and framework upgrades
   into one change set.

Phase 4 is not executed by this handoff.
