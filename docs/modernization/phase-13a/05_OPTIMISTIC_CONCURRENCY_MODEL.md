# Optimistic concurrency and transaction model

Existing auto_now timestamps were not proven sufficient as a universal revision.
Add exactly one Patient field: PositiveBigIntegerField lock_version, default 0,
editable=False. Do not add another timestamp.

Runtime Patient writes were inventoried: creation/get-or-create and the new
update service; no admin Patient registration or legacy edit route exists.

Update transaction:
1. Resolve the enabled, tenant-visible Patient's Company.
2. Lock that authorized Company row.
3. Lock and re-resolve the same tenant-scoped Patient row.
4. Compare the single strong If-Match token against identity plus lock_version.
5. Validate fields and same-Company identifier conflict.
6. Return immediately for no-op.
7. Save only changed demographics/derived age, update_by, date_updated and
   lock_version + 1; append patient.updated in the same transaction.

All create/update services follow Company-before-Patient ordering. Audit failure
rolls back both data and revision. Creation/reuse never updates existing
demographics or increments revision. Direct SQL/ORM administrative writes are
not approved application write paths; any future write path must adopt this
protocol. This is service-level protection, not a database update trigger.

The concurrency tests use independent PostgreSQL connections and a rendezvous
before the actual Company lock. They exercise PATCH/PATCH, create/PATCH and
create/create, not just sequential stale requests.

Reference: [Django select_for_update documentation](https://docs.djangoproject.com/en/5.2/ref/models/querysets/#select-for-update).
