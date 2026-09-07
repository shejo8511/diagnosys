# ADR-003 — Database

## STATUS

Proposed; blocked on authoritative-source determination.

## CONTEXT

The worktree configures PostgreSQL but local PostgreSQL is unavailable. A modified tracked SQLite contains data and lags nine migrations behind current code. Paths/media also diverge.

## PROBLEM

Select a production database and preserve all IDs, auth hashes, clinical data, relations and references.

## ALTERNATIVES

1. Keep SQLite in production.
2. PostgreSQL supported major.
3. Another relational DB.
4. Multiple databases/per-tenant databases.

## DECISION

Use **PostgreSQL**, latest minor of a supported major chosen at implementation. Reconcile source of truth before import; SQLite remains only a protected source/snapshot if authoritative.

## RATIONALE

PostgreSQL supports growth, concurrency, constraints, indexing, backup/PITR and Django officially. SQLite is valuable for recovery but not appropriate for the expected multi-user growth and current file/data migration.

## CONSEQUENCES

- Requires managed operations/backups and a tested driver.
- Migration uses rehearsed export/import, not blind `migrate` against production.
- Do not pin both psycopg2 variants; prefer one supported driver strategy.

## RISKS

Wrong source, schema drift, truncation, sequence collision, timezone/encoding changes, unresolved media.

## MIGRATION_IMPACT

VERY_HIGH. Requires restore-tested backup, row/FK/hash/file checks and controlled cutover/rollback.
