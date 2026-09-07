# Phase 1C — Legacy delta freeze

Date: 2026-08-29

## Database policy

```text
POSTGRESQL = CURRENT_AUTHORITATIVE_RUNTIME_DATASET
SQLITE = READ_ONLY_LEGACY_RECONCILIATION_ARTIFACT
SQLITE_RUNTIME = FORBIDDEN
DUAL_DATABASE = FORBIDDEN
```

PostgreSQL remains the only runtime database. The original `db.sqlite3`, its encrypted backup, and the media backup remain preserved. Phase 1C did not read SQLite as runtime, migrate any legacy row, change the SQLite file, or delete any source artifact.

## Frozen delta decisions

| Legacy delta | Count | Frozen status | Phase 1C action |
|---|---:|---|---|
| Selected/diagnostic samples | 31 | `PRESERVE_FOR_FUTURE_MIGRATION` | Preserve; do not migrate or delete |
| Ambiguous samples | 26 | `PRESERVE_QUARANTINED_PENDING_RECONCILIATION` | Preserve in quarantine; do not infer deletion |
| Referenced legacy user | 1 | `PRESERVE_PENDING_USER_MAPPING` | Preserve until an owner mapping is approved |
| Reference countries | 10 | `RECREATE_AS_REFERENCE_DATA_IF_REQUIRED` | Recreate later through an approved reference-data procedure |

These decisions are a freeze policy, not a data migration plan. The SQLite-only delta cannot be deleted and must remain available for later one-time reconciliation.

## Phase 2 effect

`LEGACY_DELTA_BLOCKS_PHASE_2 = NO`

Phase 2 will use an empty PostgreSQL test database, synthetic records, and temporary media. It will not use or copy the legacy delta. Deferring legacy reconciliation therefore does not block characterization or security-baseline tests.

```text
NO_DATA_LOSS = YES
LEGACY_DELETE_PERFORMED = NO
SQLITE_TO_POSTGRESQL_MIGRATION_PERFORMED = NO
```
