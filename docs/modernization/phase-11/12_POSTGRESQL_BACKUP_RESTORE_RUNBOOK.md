# PostgreSQL and private media backup/restore runbook

MANUAL, NOT EXECUTED against production. Owner: DBA + storage/security owner.
Observed local PostgreSQL server/client is 17.11; this phase makes no upgrade
or downgrade. RPO, RTO, frequency and retention remain owner-approved inputs,
not invented legal requirements. A pre-deploy backup is mandatory but is not a
replacement for scheduled backups and measured restore drills.

Use an approved encrypted volume/repository outside code, web/static and media
delivery roots, restrictive directory/file permissions, separate controlled
encryption keys and least-privilege backup identity. Do not put passwords on
the command line; use owner-managed credential injection/0600 passfile. Keep
backup metadata/logs private too. Never publish a dump or archive listing.

PostgreSQL custom archive `pg_dump --format=custom` provides a consistent
single-database backup and flexible restore. It does not include cluster-wide
roles/tablespaces; DBA separately manages reviewed role/grant definitions.
Compression is NOT encryption. Reference:
[PostgreSQL 17 pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html).

Illustrative placeholders below require owner verification and authorization;
they are NOT commands to run on the current local database:

```sh
# Approved encrypted filesystem, identity, hostname and database required.
umask 077
pg_dump --host=APPROVED_PRIVATE_DB_HOST --port=5432 \
  --username=APPROVED_BACKUP_ROLE --dbname=APPROVED_DATABASE \
  --format=custom --file=/APPROVED_ENCRYPTED_BACKUP_VOLUME/release.dump
```

Before accepting a backup: check exit status/warnings, encrypt/protect off-host
copy, record ciphertext/archive checksum, timestamp, release ID, DB version,
schema migration state, media snapshot ID and owner. Avoid recording clinical
row values or private paths. Validate recoverability, not just file existence.

Media is separate: capture/report files live at private persistent
`BASE_DIR/media`. Freeze application writes (including capture/report/WS flows)
for the coordinated DB/media snapshot, or use a separately reviewed consistent
snapshot mechanism. Preserve permissions, ownership and a protected manifest;
encrypt off-host copies and validate coverage with DB references without
printing names or clinical contents. Backing up PostgreSQL alone is insufficient.

Restore drill: authorize a fresh isolated PostgreSQL instance/database, never
overwrite production. Restore only trusted approved archives (a restore can
execute source-controlled SQL). Restore errors abort the exercise; review
ownership/grants instead of silently dropping them. Example for the empty
drill database, with roles created and reviewed independently:

```sh
pg_restore --host=APPROVED_ISOLATED_RESTORE_HOST --port=5432 \
  --username=APPROVED_RESTORE_ROLE --dbname=APPROVED_EMPTY_DRILL_DATABASE \
  --no-owner --no-privileges --exit-on-error --single-transaction \
  /APPROVED_ENCRYPTED_BACKUP_VOLUME/release.dump
```

Apply separately reviewed grants, restore matched media to a private drill
mount, verify migration history/counts/relationships and aggregate hashes,
authenticate synthetic approved accounts, verify tenant-denied image/PDF paths,
exercise approved capture/report checks and measure restore time. Never expose
restored clinical data publicly or use it in the automated synthetic test suite.
Record pass/fail, RPO/RTO achieved, backup/media IDs and owner approval. See
[PostgreSQL 17 pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html).

Production restore is a separate incident-owner decision: fence writes, preserve
post-backup deltas/audit evidence, determine loss window and matching media point,
approve target and rollback plan. Do not run blanket DROP/clean restores, reverse
unknown migrations or erase newer media automatically. Periodic restore drill
cadence, backup retention, legal holds and deletion approvals must be signed
before release. Phase 11 validates fresh schema migration, NOT a production
backup, real restore drill or PITR configuration.
