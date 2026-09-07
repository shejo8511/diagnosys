# Phase 1B — Backup and restore validation

Date: 2026-08-29
FileVault: enabled
Encrypted backup root: `/Users/shejo8511/DiagnoSys-Backups/20260829T143215-0500`
Directory permissions: `0700`
Artifact permissions: `0600`

## Artifact inventory

Eight files were created outside the repository. Sensitive values and media paths are not reproduced here; the per-file media manifest exists only inside the encrypted backup.

| Artifact | Validation | SHA-256 |
|---|---|---|
| PostgreSQL custom dump | `pg_restore --list` and full restore test passed | `46617a0b491efb7a887e9743c669b57dff0150a448bd706e2ce094517124e561` |
| Git bundle | Bundle verification passed | `6bfb468c05d6f30a8c29900b475045df70ebbc51705da3070674f438a967126e` |
| Worktree archive | Gzip/tar validation passed; 791 entries | `c67d4c709ddc51ecf8d57d3a77c43a1cdbfc5dcaa10f15a70aa73013b3392946` |
| Media archive | Gzip/tar validation passed | `cfe4f7a310bbd135af8ebb995fc399e99d3bc17b5472f217f96925f0f39ad166` |
| Encrypted media checksum manifest | 487 entries, retained only in backup | `95595c0cb8715059384188f6b4c4afa2a2458666536cca5b985c3be87b51f1e5` |
| SQLite copy | SQLite integrity checks passed | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Preserved private-key artifact | Encrypted preservation only; contents not read or printed | `f51c7f0e9fb42e0cc0292f9b4268db5c8f75f45c29b10369fd27fadcf1d940f9` |
| Root checksum file | All listed hashes revalidated | Stored as `CHECKSUMS.sha256` |

The worktree archive excludes virtual environments, Python/tool caches, and temporary caches. It includes tracked, modified, deleted-state context through Git plus relevant untracked project artifacts in the worktree archive. Originals were not modified.

## PostgreSQL restore test

- Source: `diagnosysdb` on `localhost:5434`, dumped with PostgreSQL custom format.
- Temporary database: uniquely named for the Phase 1B timestamp and confirmed absent before creation.
- Restore: passed.
- Schema validation: 19 application/database tables present.
- `django_migrations`: 72 records.
- Aggregate validation: 8 users, 39 patients, 163 exams, and 4,336 samples.
- Basic relationship comparison: 0 mismatches in the checked relations.
- Source database writes: 0.
- Temporary database writes: yes, only for restore verification.
- Cleanup: only the Phase 1B temporary restore database was dropped; absence was confirmed afterward.

`POSTGRESQL_BACKUP_CREATED = PASS`
`POSTGRESQL_RESTORE_TEST = PASS`
`POSTGRESQL_RESTORE_VALIDATION = PASS`

## SQLite copy validation

The original `db.sqlite3` was not changed. On the encrypted copy:

- `PRAGMA quick_check` returned `ok`.
- `PRAGMA foreign_key_check` returned 0 violations.

SQLite remains a reconciliation artifact and is not a runtime or test database.

## Media validation

- Files: 487.
- Total bytes: 37,765,746.
- Per-file SHA-256 manifest entries: 487.
- Original media writes: 0.

`WORKTREE_BACKUP = PASS`
`POSTGRESQL_BACKUP = PASS`
`SQLITE_BACKUP = PASS`
`MEDIA_BACKUP = PASS`
`CHECKSUMS = PASS`
