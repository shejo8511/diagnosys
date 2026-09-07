# Phase 1C — Schema equivalence

Date: 2026-08-29

## Compared databases

- Current: `diagnosysdb`, queried read-only.
- Fresh: `diagnosys_migration_probe_20260829t201058z`, built from the current migration tree.

Only catalogs/schema were compared. No clinical row values were selected. Database names, owners, object identifiers, migration-table data, and runtime sequence values were not treated as schema differences.

## Results

| Schema component | Current | Fresh | Logical differences |
|---|---:|---:|---:|
| Public tables | 19 | 19 | 0 |
| Visible columns | 153 | 153 | 0 |
| Primary/foreign/unique/check constraints | 76 | 76 | 0 |
| Indexes | 81 | 81 | 0 |
| Sequences | 18 | 18 | 0 |
| Sequence ownership mappings | 18 | 18 | 0 |

Column names, visible order, PostgreSQL/underlying data types, varchar lengths, numeric precision/scale, nullability, defaults, identity/generated attributes, and all requested constraint/index definitions match. The many-to-many tables are included in the identical 19-table set.

## Physical-only difference

The fresh database contains 11 PostgreSQL internal dropped-column slots produced by historical `RemoveField` operations; the current database contains 0, likely because its tables were recreated/restored at some point. These slots:

- are marked dropped in `pg_attribute`;
- are not visible columns;
- do not appear in Django models or logical schema dumps;
- do not change types, constraints, indexes, relationships, or ORM behavior.

Because the physical catalogs are not byte-for-byte identical while every externally observable schema property is identical:

```text
CURRENT_DB_SCHEMA = PASS
FRESH_DB_SCHEMA = PASS
TABLE_DIFFERENCES = 0
COLUMN_DIFFERENCES = 0_LOGICAL; 11_FRESH_INTERNAL_DROPPED_SLOTS
CONSTRAINT_DIFFERENCES = 0
INDEX_DIFFERENCES = 0
SCHEMA_EQUIVALENCE = FUNCTIONALLY_EQUIVALENT
```

## Model and ORM confirmation

`makemigrations --check --dry-run` reported no changes. A rolled-back transaction created and read a synthetic user, membership, country/province/city, company, patient, exam type, patient exam, and sample with the expected foreign-key relationships. No synthetic business row remained.
