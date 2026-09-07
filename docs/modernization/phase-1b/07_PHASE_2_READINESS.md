# Phase 1B — Phase 2 readiness

Date: 2026-08-29

## Status

`PHASE_1B_STATUS = BLOCKED`

The backup and runtime gates pass, but Phase 2 must not begin because the exact source of two applied migrations is unrecoverable and the SQLite reconciliation includes unresolved owner decisions/media recovery.

Git was revalidated on branch `main` at `c45f19188b3b990dd2fb39a9387204199d6cf261`. Comparison with the Phase 1 baseline found no new functional-code change attributable to Phase 1B; only the authorized baseline settings, ignore entry, lock, environment, and Phase 1B documentation were added. No reset, clean, restore, checkout, stash, add, commit, rebase, or merge was performed.

## Remaining blockers

1. `MIGRATION_SOURCE_NOT_RECOVERABLE`: obtain the exact historical patient migration sources from an external verified repository/deployment artifact, or approve a separately designed migration-history resolution. Do not invent files or use `makemigrations` as replacement.
2. Decide the disposition of the one anonymized legacy account and the 26 unselected/no-diagnostic samples; also resolve the missing media references and approve a one-time preservation mapping for the 31 selected/diagnostic samples classified as must-migrate.
3. With external-infrastructure authorization, rotate the database and Django signing literals exposed in diagnostic output, move them to an approved secret source, validate consumers, and revoke the old values. Do not perform this through characterization tests.

The 10 unreferenced countries are classified reference data to recreate through an approved seed procedure; they must not be copied blindly.

## Future Phase 2 test environment design

No test database or tests were created in Phase 1B. When the blockers are closed, Phase 2 must create:

- a separate PostgreSQL database such as `diagnosys_test`, never `diagnosysdb`;
- a dedicated least-privilege test role and test-only secret values;
- settings that fail closed if the database name equals `diagnosysdb` or a production host is supplied;
- schema creation from the resolved, versioned migration history;
- synthetic fixtures only, with no dump/copy/subset of clinical data;
- a temporary per-run media root outside the operational `media/` tree;
- teardown that removes only the uniquely named test database/media directory.

## Readiness decisions

| Decision | Status |
|---|---|
| Start characterization tests | NO |
| Start security baseline tests | NO |
| Upgrade Django | NO |
| Migrate SQLite delta | NO |
| Remove SQLite | NO |
| Remove Celery scaffold | NO |
| Evaluate Celery removal after characterization | YES |

## First exact Phase 2 work after unblock

Create the isolated PostgreSQL test-settings harness and `diagnosys_test` lifecycle guard using only synthetic data, then add the first characterization tests for clean Django/WSGI/ASGI startup and current authentication/access-control behavior. Do not begin this work until the three blockers above have an approved resolution.
