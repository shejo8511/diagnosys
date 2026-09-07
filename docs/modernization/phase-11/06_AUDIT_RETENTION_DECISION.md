# Audit retention decision package

LEGAL_PRODUCT_DECISION=OPEN. Jurisdiction, obligations, approved duration and
legal-hold rules are not established by this repository. This is a technical
decision package, not a legal retention determination.

| Option | Storage impact | Operational complexity | Privacy impact | Required decision |
| --- | --- | --- | --- | --- |
| Indefinite online retention | Unbounded growth, indexes/backups grow | Capacity and access reviews | Long-lived linkage/exposure | Legal/Product approval; not assumed compliant |
| Fixed approved years | Bounded after horizon | Cutoff, hold exceptions, reviewable purge evidence | Reduces old data after approved horizon | Duration, event classes, holds and authorization |
| Archive then approved purge | Smaller online set; archive/backups remain | Encryption, integrity checks, retrieval drills, deletion tracking | Moves exposure, does not erase it | Archive term, retrieval SLA, holds, key lifecycle |

Current: NO AUTOMATIC AUDIT PURGE. AuditEvent model/migration and event behavior
are unchanged. Do not add cron/tasks deleting audit rows or invoke such a purge.
Backups and exports require their own approved retention and access policy;
application deletion would not remove existing copies automatically.

RateLimitBucket is short-lived operational state, NOT audit evidence. The
existing `cleanup_rate_limits` command may remove expired buckets under
its existing semantics; it must never delete AuditEvent. Phase 11 adds no
scheduler and changes no rate cleanup/clock semantics.

Owner: Legal/Product chooses policy; Security approves access/holds; DBA owns
capacity and archival implementation after approval. Evidence: signed policy
identifier, scope, duration, holds, backup treatment, retrieval/deletion approval
and test plan. Until then retain audit evidence and monitor aggregate growth.
