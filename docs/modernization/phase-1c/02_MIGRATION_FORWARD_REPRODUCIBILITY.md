# Phase 1C — Migration forward reproducibility

Date: 2026-08-29

## Probe

| Attribute | Result |
|---|---|
| Runtime | Python 3.11.16, Django 5.1.4, baseline lock |
| PostgreSQL | 17.5 on `localhost:5434` |
| Temporary database | `diagnosys_migration_probe_20260829t201058z` |
| Database state before migrate | Completely empty; 0 public tables |
| Settings | `exam_core.settings_migration_probe` |
| Guard | Database name must start with `diagnosys_migration_probe_` |
| Migrate command | `migrate --noinput` against the probe only |
| MIGRATE_EXIT_CODE | 0 |
| MIGRATIONS_APPLIED | 70 total nodes: 52 project + 18 Django built-ins |
| FAILED_MIGRATION | `NONE` |
| Probe cleanup | Synthetic transaction rolled back; database dropped and absence confirmed |

Every current migration executed successfully from an empty PostgreSQL database. This includes all nine untracked files. The resulting migration table contained 70 rows, and all nine untracked names were present as applied.

## Lost historical sources

PostgreSQL `diagnosysdb` contains two additional historical records whose sources remain unrecoverable:

- `patient.0016_alter_examsample_diagnostic_and_more`
- `patient.0017_patientexam_additional_procedures_and_more`

Neither name is a dependency in the current filesystem tree. The fresh migration proved that neither source is required to construct the current logical schema. No file was invented, reconstructed, generated, or faked.

## Forward decision

```text
CURRENT_MIGRATION_TREE_FORWARD_REPRODUCIBLE = YES
MIGRATION_HISTORY_STATUS = HISTORICALLY_INCOMPLETE_BUT_FORWARD_REPRODUCIBLE
MISSING_HISTORICAL_MIGRATIONS_BLOCK_PHASE_2 = NO
REBASELINE_REQUIRED = NO
REBASELINE_CANDIDATE_VALIDATED = NOT_REQUIRED
```

The existing database retains 72 migration records as historical evidence; a new database correctly reaches the current state with the 70 available nodes. This difference is migration history data, not a logical schema difference.

## Fresh-database validation

- `manage.py check`: PASS.
- `showmigrations`: 70 nodes, 0 pending.
- `makemigrations --check --dry-run`: PASS, no changes detected.
- Synthetic ORM insert/relationship/read smoke: PASS.
- Synthetic business rows remaining after rollback: 0.

The fallback rebaseline procedure was not triggered.
