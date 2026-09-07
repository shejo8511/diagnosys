# Phase 1B — Data reconciliation

Date: 2026-08-29
Mode: read-only comparison
Runtime authority: PostgreSQL `diagnosysdb` on `localhost:5434`
SQLite role: `LEGACY_RECONCILIATION_SOURCE` only

## Decision

`POSTGRESQL_AND_SQLITE_REQUIRE_USER_DECISION`

PostgreSQL remains the only runtime database. SQLite contains a delta that must not be discarded, but the complete delta cannot yet be migrated automatically because one account and 26 samples require an owner decision. No row was copied, changed, or deleted during this analysis.

The comparison used identifiers only to find candidate differences. Classification also used foreign-key relationships, parent existence, timestamps, active state, semantic field comparisons, selection/diagnostic state, and local media resolution. Raw clinical and identity values were processed only in memory and are not reproduced here.

## Exclusive user

| Attribute | Result |
|---|---|
| EXCLUSIVE_ROW_COUNT | 1 |
| TABLE | Django user table |
| RECORD | `ANONYMIZED_RECORD_001` |
| REFERENCED_BY_OTHER_RECORDS | Yes; owns one company in SQLite |
| PARENT_EXISTS_IN_POSTGRESQL | The corresponding company exists, but has a different owner |
| CREATION_DATE_RANGE | 2024-03-02 only |
| MODIFICATION_DATE_RANGE | Not represented by a comparable source field |
| ACTIVE_OR_INACTIVE | Active; not staff; not superuser |
| ORPHAN_OR_REFERENCED | Referenced |
| MEDIA_REFERENCE_EXISTS | Not applicable |
| POSSIBLE_REASON | Historical company-owner account or account replacement; no semantic username/email match exists in PostgreSQL |
| CLASSIFICATION | `F. REQUIRES_USER_DECISION` |

The owner must decide whether this legacy account and ownership relation must be preserved, mapped to the PostgreSQL owner, or retired. IDs alone do not justify any of those outcomes.

## Exclusive countries

| Attribute | Result |
|---|---|
| EXCLUSIVE_ROW_COUNT | 10 |
| TABLE | Country reference table |
| REFERENCED_BY_OTHER_RECORDS | No; 0 province, city, or company references |
| PARENT_EXISTS_IN_POSTGRESQL | Not applicable |
| CREATION_DATE_RANGE | 2023-12-29 only |
| MODIFICATION_DATE_RANGE | 2023-12-29 only |
| ACTIVE_OR_INACTIVE | 10 active; 0 inactive |
| ORPHAN_OR_REFERENCED | Unreferenced reference rows |
| MEDIA_REFERENCE_EXISTS | Not applicable |
| POSSIBLE_REASON | Legacy seed/reference catalog that was not recreated in PostgreSQL |
| CLASSIFICATION | `D. SEED_OR_REFERENCE_DATA_TO_RECREATE` |

No semantic country-name match was found in PostgreSQL. These rows should be recreated only through an approved reference-data procedure, not copied blindly as runtime records.

## Exclusive samples

| Attribute | Result |
|---|---|
| EXCLUSIVE_ROW_COUNT | 57 |
| TABLE | Exam sample table |
| REFERENCED_BY_OTHER_RECORDS | All 57 belong to 7 parent exams |
| PARENT_EXISTS_IN_POSTGRESQL | Yes for every parent exam, patient, company, and exam type |
| CREATION_DATE_RANGE | 2023-10-28 through 2024-01-03, depending on source timestamp |
| MODIFICATION_DATE_RANGE | 2023-10-28 through 2024-01-03 |
| ACTIVE_OR_INACTIVE | 57 active; 0 inactive |
| ORPHAN_OR_REFERENCED | Referenced; none are parent-orphans |
| MEDIA_REFERENCE_EXISTS | 0 of 57 source references resolve to a current local media file |
| POSSIBLE_REASON | Historical captures, selected diagnostic samples, retakes, or discarded captures from an earlier workflow |

Relationship and semantic comparison found no PostgreSQL replacement with the same parent plus sample name or sample path. Four of the seven parent exams have other samples in PostgreSQL; three have none.

The sample delta is split as follows:

- 31 selected samples with a non-empty diagnostic: `A. DATA_MUST_BE_MIGRATED_TO_POSTGRESQL`. Preservation is required, but migration is blocked until the unresolved media references and an approved one-time migration mapping are handled.
- 26 unselected samples without a diagnostic: `F. REQUIRES_USER_DECISION`. They may be discarded captures or retakes, but the data does not prove legitimate deletion.

## Required decisions before any data movement

1. Decide the disposition and ownership mapping for `ANONYMIZED_RECORD_001`.
2. Decide whether the 26 unselected/no-diagnostic samples must be retained.
3. Determine the media recovery or explicit missing-media policy for the 31 must-preserve samples.
4. Approve a reference-data recreation procedure for the 10 countries.

`SQLITE_CAN_BE_REMOVED_NOW = NO`
