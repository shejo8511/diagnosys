# Phase 11 checkpoint manifest

2026-09-05. This checkpoint is documentation, not a Git commit or deployment.
Historical Phase 11 initial attempt remains BLOCKED; Phase 11A repair PASS;
new resumed Gate 1 PASS (305 backend / 146 frontend, PostgreSQL 17.11).
`00_PRE_CHANGE_BASELINE.md` and all eight Phase 11A documents remain immutable.
New baseline: `00B_RESUMED_BASELINE_AFTER_11A.md`.

## Scoped changes

| CLASS | Files / disposition |
| --- | --- |
| PRODUCTION_CONFIGURATION | `.env.example`, `exam_core/settings_production.py`, new `exam_core/production_contract.py`: strict values, independent secrets, explicit trust, bounded body, production static/logging |
| DEPLOYMENT | New `deploy/gunicorn.conf.py`, `scripts/run_production.sh`; `exam_core/asgi.py` cold-start initialization order only |
| NGINX | `deploy/nginx/diagnosys.conf.template`, new `scripts/render_nginx.py`, `scripts/validate_proxy.py`; strict renderer, routing/cache/headers/body/privacy checks |
| TLS_RUNBOOK | 04_TLS_DOMAIN_RUNBOOK.md; no real certificate/key stored/generated |
| HSTS | 05_HSTS_DECISION.md; values unchanged, owner decision open |
| AUDIT_POLICY | 06_AUDIT_RETENTION_DECISION.md; no AuditEvent purge |
| CAPTURE_POLICY | 07_CAPTURE_REQUEST_SIZE_POLICY.md; synthetic measurements and shared bounded setting; no service redesign |
| SECRET_ROTATION | 08_SECRET_ROTATION_CHECKLIST.md; no external rotation |
| GIT_HISTORY | 09_GIT_HISTORY_PRECHECK.md; read-only metadata, no rewrite/staging/commit |
| SQLITE_RECONCILIATION | 10_SQLITE_LEGACY_DISPOSITION.md; archival delta unchanged, no SQLite write/removal |
| LOGGING | New `exam_core/safe_logging.py`; `diagnosys_api/exceptions.py` removes traceback logging; active browser logs sanitized in `user/templates/register.html`, `exam/templates/stream/streamExam.html`; 11 policy |
| BACKUP_RESTORE | 12_POSTGRESQL_BACKUP_RESTORE_RUNBOOK.md; real backup/restore not executed |
| CUTOVER | 13_PRODUCTION_CUTOVER_RUNBOOK.md; not executed |
| ROLLBACK | 14_PRODUCTION_ROLLBACK_RUNBOOK.md; not executed |
| SMOKE_TEST | New `scripts/production_smoke.py`; credential-free HTTPS GETs, explicit loopback-only fixture escape hatch; no real target called |
| PREPRODUCTION_GATE | `scripts/preproduction_gate.sh` V2 adds local proxy/smoke/shell syntax and protected audit/rate hashes; `scripts/security_gate.sh` isolates synthetic production flags |
| TEST | New deployment tests: `test_operational_settings.py`, `test_health.py`, `test_safe_logging.py`, `test_smoke_and_renderer.py`; existing proxy/settings assertions adapted to explicit reference contract, not removed |
| DOCS | New 00B and 01..17 in this folder; prior phase records preserved |
| MANUAL_ACTION | 15 checklist and 16 readiness matrix; actual production signoffs all pending |
| DO_NOT_VERSION | Runtime environments/secrets, keys/certificates, database dumps, SQLite, clinical media, node_modules, dist, coverage, temporary validation directories/logs |

New `exam_core/health.py` and two URL entries supply minimal public liveness and
private readiness. No clinical models/services/consumers, rate algorithm/tests,
migrations, requirements, frontend package/lock or React business files changed
relative to resumed Gate 1. Source inventory: 291 before, 303 after; 11 existing
source files changed and 12 added (env/docs counted separately).

## Local validation and reproducibility

Gate V2 requires the existing isolated PostgreSQL harness, Python/audit venvs,
Node 24.20.0/npm 11.19.0, Docker and the locally available official Nginx image
`nginx@sha256:dc5069ad14f19660b141b21236140b91656bf89bbc3e2417c70ae650cd66104c`
(observed 1.30.4). It never pulls an image, calls production or generates a
certificate. Image availability must be provisioned separately in another CI
environment. Container publishes only dynamically allocated loopback ports,
mounts built frontend and synthetic static read-only, and removes only its own
container/temp configuration. No real media/environment file is mounted.

Fresh local verification root: `/tmp/diagnosys-phase11-resume.jNOmYB`.
New Python venv installed Phase 5 lock successfully; `pip check` PASS and
pip-audit reported no known vulnerabilities. Fresh frontend copy `npm ci`
installed 234 packages with no vulnerabilities; typecheck/lint/build PASS and
146 tests PASS in 21 files. An initial `npm run test:run` invocation was invalid;
it was corrected to the actual `npm test` script and independently passed.
The optional fsevents install-script approval warning did not prevent tests or
build; no broad script approval was applied.

Build unchanged: 160 modules; JS 359.93 kB / 109.78 kB gzip,
CSS 11.18 kB / 2.77 kB gzip; same hashed asset filenames as Gate 1.
No dependency upgrade or lockfile rewrite. Temporary validation artifacts are
not versioned and may be removed separately by their owner.

Targeted iteration corrected three test-harness assumptions: inherited DEBUG
must be explicitly false in synthetic production fixtures; query counting needs
the test DB fixture; collectstatic intentionally excludes `.DS_Store` while
preserving all deployable root assets. The independent ASGI cold-start test
identified and fixed real initialization order, without changing WS behavior.

Local Nginx gate PASS: seven actual SPA refresh paths, MIME/cache/CSP/HSTS
headers, canonical redirect, API/legacy/static, 101 upgrade/header forwarding,
body at/above bound, media/readiness denial, actual log allowlist/correlation.
REAL_TLS_CERTIFICATE_CHAIN=MANUAL_ACTION_REQUIRED: transport adaptation is HTTP,
not proof of certificate correctness or real authenticated production WS.

## Final automated regression

`PHASE_11_STATUS=PASS`, with manual production actions still pending.
Final `scripts/preproduction_gate.sh` completed with exit 0. This is a fresh
post-change run, not reuse of the resumed baseline or Phase 11A result.

| Validation | Final evidence |
| --- | --- |
| Fresh isolated PostgreSQL migrate/check | PASS, including security_audit.0001_initial; owned temporary database removed |
| Initial combined audit/rate/deployment block | 131 PASS, 361.86 s |
| System checks | PASS |
| Migration drift | No changes detected, before/after regression |
| Production deploy check | Only intentional W005/W021 |
| Legacy characterization | 52 PASS, 137.11 s |
| Strict security baseline (`--runxfail`) | 88 PASS, 108.50 s; known failures 0 |
| Security hardening | 20 PASS, 9.12 s |
| Complete final backend suite | 388 PASS, 334.96 s (baseline 305; +83 tests) |
| Security gate | DIAGNOSYS_SECURITY_GATE=PASS |
| pip check / pip-audit | PASS / no known vulnerabilities; Critical 0, High 0 |
| Frontend typecheck / lint | PASS / PASS |
| Frontend tests | 146 PASS, 21 files, 19.38 s |
| Frontend production build | PASS, same /app/ asset filenames and sizes |
| npm audit | 0 vulnerabilities; Critical 0, High 0 |
| Shell and smoke syntax/config | PASS |
| Local Nginx / smoke | PASS; routing, body, headers, version suppression, privacy and 101 upgrade; NO real TLS certificate |
| Protected migrations | Original 9/9 hashes PASS; Phase 9 audit migration unchanged |
| New Phase 11 migrations | 0 |
| Preproduction V2 | PREPRODUCTION_AUTOMATED_GATE=PASS; MANUAL_PRODUCTION_ACTIONS=PENDING |

The cold-start split and additional smoke transport test were finalized after
the initial focused block was collected; both are included in the final 388-test
suite. The final 304-file source/env fingerprint snapshot matches the code
validated by that complete suite and final proxy run. No source edit followed.

The post-pytest drift command reports that its disposable test database has
already been removed, then `No changes detected`; this previously documented
warning is not a real-database fallback. Fresh migration/check was independently
executed successfully at gate entry. No schema changes were generated.

## Final preservation and data safety

All 17 protected snapshots match: historical Phase 11 failed report, eight
Phase 11A documents, five rate-test files, limiter, audit model and audit
migration. Requirements and both frontend manifests/locks remain unchanged.
Observed server/client PostgreSQL remains 17.11. No runtime platform upgrade.

| Artifact | Final matching SHA-256 |
| --- | --- |
| PostgreSQL normalized data | de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544 |
| PostgreSQL normalized schema | d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e |
| SQLite | e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d |
| Real media aggregate, 487 files | aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3 |
| Canonical requirements | 7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3 |
| Phase 5 lock | 894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29 |
| Frontend package | 57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733 |
| Frontend lock | 8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e |

Real PostgreSQL verification used read-only dump streams, never persisted or
displayed; only randomized restrict/unrestrict lines were excluded before
hashing. No clinical image was inspected. DIAGNOSYSDB_DATA_WRITES=0;
DIAGNOSYSDB_SCHEMA_WRITES=0; SQLITE_WRITES=0; REAL_MEDIA_WRITES=0.
SQLite's existing 0644 mode was preserved: read-only is its usage/disposition,
not an asserted filesystem immutability flag.

## Release boundary

Existing dirty worktree is preserved; no Git staging/commit/cleanup. Global
`git diff --check` reports pre-existing template whitespace outside these scoped
edits; it was not “fixed” by reformatting user-owned work. Release owner must
review the accumulated diff before creating a checkpoint.

Final worktree: 113 porcelain entries (54 modified, 19 deleted, 40 untracked),
staged paths 0; no versioned dist/node_modules/coverage paths. Required 17
Phase 11 operational documents plus the new resumed baseline are present.

CODE_CONFIGURATION_READY=YES. AUTOMATED_VALIDATION=PASS.
MANUAL_EXTERNAL_ACTIONS_COMPLETE=NO. READY_FOR_PRODUCTION=NO.
Next recommendation: PRODUCTION_MANUAL_ACTIONS, not executed. Clinical mutation
concurrency, WebSocket UI migration, template/Channels removal and SQLite
removal remain separate bounded decisions; no automatic next phase.
