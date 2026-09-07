# Backend regression and data safety

Pre-change full suite: **279 PASS**. Four new authentication lifecycle tests
were added; backend application code is unchanged. Runtime: Python 3.13.15,
Django 5.2.17, PostgreSQL 17.11; original Python lock is unchanged.

## Final preproduction execution

Entry point: `scripts/preproduction_gate.sh` with the canonical Python and
Node 24.20.0 environments. This includes `scripts/security_gate.sh`, not an
alternate reduced check. Explicit synthetic test environment uses
`exam_core.settings_test`, localhost:5434, `test_diagnosys_phase2` and synthetic
keys/passwords, never runtime credentials.

| Check | Post-change result |
| --- | --- |
| Fresh isolated database migration / check | PASS; controlled temporary DB removed afterwards |
| Audit / rate-limit / deployment tests | 28 PASS in 26.12 s |
| Characterization | 52 PASS in 96.24 s |
| Strict security baseline with --runxfail | 88 PASS in 192.28 s; known failures 0 |
| Security hardening | 20 PASS in 8.75 s |
| Full backend regression | 283 PASS in 350.86 s (279 previous + 4 new); failures 0 |
| Security gate | PASS: DIAGNOSYS_SECURITY_GATE=PASS |
| Preproduction automated gate | PASS: PREPRODUCTION_AUTOMATED_GATE=PASS; exit 0 |
| Migration drift | No changes detected in both final-gate checks |
| pip check | PASS; no broken requirements |
| Final Python dependency audit | No known vulnerabilities; Critical 0, High 0 |

The focused new auth tests already passed 4/4 in 13.76 seconds. Coverage includes
CSRF, server session/key rotation, old-cookie invalidation, indistinguishable
credential failures and privacy-minimal correlated audit events. Existing suites
also verify anonymous/authenticated authorization, tenant boundaries, password
change safety, legacy CSRF logout, login 429/Retry-After and Channels Origin/
tenant protections. No existing tests were weakened or skipped.

## Expected deployment warnings

Only security.W005 and security.W021 remain: HSTS includeSubDomains/preload
require the explicit operational decisions inherited from Phase 9. The gate
accepts exactly those warnings and rejects unexpected ones.

After pytest tears down its temporary database, makemigrations --check --dry-run
warns that the nominal test database does not exist. It still reports no model
changes; the separate fresh-database migration/check succeeds. This warning is
not a runtime-database fallback and was also present at baseline.

The macOS hash tool also warned that the inherited C.UTF-8 locale was unavailable
and fell back to C. All nine protected migration checks passed. The independent
fingerprint comparisons explicitly used LC_ALL=C and matched baseline.

## Protected data

Read-only normalized pg_dump data and schema fingerprints match baseline.
SQLite hash, all 487 media-file aggregate hash, dependency locks, Phase 9 models
and its migration also match. All 205 baseline source files were compared:
only 17 approved frontend files changed; no baseline backend source changed.

Tests enforce PostgreSQL and refuse diagnosysdb/non-test names or a different
host/port. Their media/static roots are process-owned temporary directories.
Production database data/schema writes: 0. SQLite writes: 0. Real-media writes:
0. Model changes: 0. New migrations: 0. Existing protected migration hashes are
checked by the preproduction gate. Exact fingerprints are in the baseline and
checkpoint; no data dumps or clinical paths are saved as evidence.

The automated foundation is not deployment approval. External rotations,
history remediation, real TLS/domains/private backends and product/legal/HSTS
decisions remain release blockers. READY_FOR_PRODUCTION = NO.
