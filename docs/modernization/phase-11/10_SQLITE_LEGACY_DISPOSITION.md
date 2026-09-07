# SQLite legacy disposition

Role remains READ_ONLY_ARCHIVAL_RECONCILIATION_SOURCE. No SQLite connection,
write, migration, vacuum, rename or deletion was performed in this phase.
File hash remains the baseline SHA-256; it is not a production database.
READ_ONLY here is the enforced usage/disposition in this work, not a claim of
an OS immutable flag: observed file mode remains 0644 (owner-writable). No
permission change was made under the instruction not to alter the archive.
The archival owner must arrange approved restricted/encrypted archival custody;
the file must not be shipped as part of the production application artifact.

| Frozen delta from Phase 1B | Current classification | Resolution required |
| --- | --- | --- |
| 31 selected samples with diagnostic | STILL_PENDING; REQUIRES_MEDIA_RECONCILIATION | Preserve for future approved mapping/migration; none of 57 historical sample media references resolved in the frozen comparison |
| 26 unselected/no-diagnostic samples | STILL_PENDING; REQUIRES_BUSINESS_DECISION | Quarantined logically; owner must decide retention, retakes/discards and missing media; no deletion authority |
| 1 legacy user | STILL_PENDING; REQUIRES_BUSINESS_DECISION | Legacy company exists with different PostgreSQL owner; approve identity/ownership mapping, not ID-only matching |
| 10 unreferenced countries | STILL_PENDING; REQUIRES_BUSINESS_DECISION | Reference-data recreation if approved; no automatic copying or clinical-row migration |

No new evidence resolves these groups, so none is labeled RESOLVED or
SAFE_TO_MIGRATE. Source: `phase-1b/01_DATA_RECONCILIATION.md`; it identifies
preservation duties without authorizing an immediate migration.

RUNTIME_SQLITE_REFERENCES=0 and TEST_SQLITE_REFERENCES=0 mean active database
use/configuration, not a lexical ban. PostgreSQL is the only runtime/test
backend. Two intentional negative guards mention the SQLite backend string
to ensure rejection (`test_startup.py`, `test_module_boundaries.py`); deleting
those tests to manufacture a zero text-match count would reduce protection.
Historical documentation and ignored archival filename references also remain.

SAFE_TO_REMOVE_SQLITE=NO. Owner: Product/data steward + DBA. Required evidence:
signed group disposition, recovered media or approved missing-media handling,
approved one-time mapping/migration, isolated validation, retention/archive
decision and explicit later removal authorization. Do not include the archive
in deployed runtime roots or public static assets.
