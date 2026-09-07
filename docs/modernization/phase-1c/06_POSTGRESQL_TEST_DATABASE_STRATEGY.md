# Phase 1C — PostgreSQL test database strategy

Date: 2026-08-29

## Proven capability

`POSTGRESQL_TEST_DB_CAN_BE_CREATED = YES`

The current migration tree created a completely empty PostgreSQL 17.5 database from zero, produced the current logical schema, accepted the fundamental ORM relationship graph, and reported no pending model changes. The same mechanism can create `diagnosys_test` in Phase 2.

No characterization test or persistent test database was created in Phase 1C.

## Required Phase 2 design

1. Use PostgreSQL only; never SQLite.
2. Create a dedicated database named `diagnosys_test` or a uniquely suffixed equivalent.
3. Use a dedicated least-privilege test role and synthetic test-only secrets.
4. Add a fail-closed guard that refuses `diagnosysdb`, non-test database names, or non-local/approved test hosts.
5. Build schema only through the current, versioned migration tree.
6. Use synthetic fixtures only; never restore, subset, or query clinical data for tests.
7. Assign a unique temporary media root per run and remove only that exact directory during teardown.
8. Drop only the uniquely named test database created by the test run.
9. Keep PostgreSQL and media lifecycle evidence in test logs without secret or clinical values.

## Security prerequisite inside Phase 2

The local PostgreSQL host currently does not enforce supplied passwords. Security-baseline tests must characterize this fact and a separately authorized infrastructure change should move local TCP authentication to an approved password method before password-rejection assertions can be meaningful.

## Safety decisions

```text
TEST_DATABASE = POSTGRESQL
TEST_MEDIA = TEMPORARY_DIRECTORY
TEST_RECORDS = SYNTHETIC_ONLY
PRODUCTION_DATA_ALLOWED = NO
SQLITE_ALLOWED = NO
REAL_MEDIA_ALLOWED = NO
SAFE_TO_CREATE_SYNTHETIC_TEST_DATA = YES
```
