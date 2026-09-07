# Phase 9 security schema changes

## Migration review

| Migration | Purpose | Tables | Constraints | Triggers | Rollback |
| --- | --- | --- | --- | --- | --- |
| `security_audit.0001_initial` | append-only audit evidence and durable fixed-window rate buckets | `security_audit_auditevent`, `security_audit_ratelimitbucket` | audit event/outcome/resource/source catalogs; rate scope catalog; count >= 1; unique scope+HMAC+window | `security_audit_event_append_only` calls `security_audit_reject_event_mutation()` before update/delete | drops trigger/function via reverse SQL, then Django drops new tables |

The migration is a single small initial migration, has no domain-app dependency,
contains deterministic PostgreSQL-compatible DDL and changes no historical
migration. Plain technical audit IDs avoid cross-domain cascade relationships.

Fresh validation created the empty PostgreSQL database
`test_diagnosys_phase9_fresh` on the isolated local cluster, applied all
migrations through `security_audit.0001_initial`, and passed `manage.py check`.
The trap then dropped the database. No migration was run on `diagnosysdb`.

Application and raw-SQL tests verify the new trigger. A reverse migration is
destructive by definition because it removes Phase 9 evidence and buckets; it
must not be used on production as an ordinary rollback. Operational rollback
should first stop writers, preserve evidence under approved policy and deploy
forward remediation.

The nine protected company/exam/patient migration files remained present and
their pre-recorded SHA-256 hashes passed in `scripts/preproduction_gate.sh`.
`manage.py makemigrations --check --dry-run` reported no changes.
