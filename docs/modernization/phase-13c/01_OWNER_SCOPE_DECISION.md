# Phase 13C — owner scope decision

The owner selected O1: private Patient search and ordering. O2 audit activity and
O3 frontend coverage instrumentation are excluded. No runtime dependency changes
or historical Phase 13A/13B documentation rewrites are included.

The initial preflight correctly stopped because the durable rate-limit catalog
excluded `patient_search`. Phase 13C.1A authorizes exactly one exception:
`security_audit/migrations/0003_patient_search_scope.py`, depending on 0002,
changes only RateLimitBucket.scope choices and `rate_scope_catalog`.

The prior ordered scope values remain AUTH_LOGIN, PASSWORD_CHANGE,
PATIENT_CREATE, patient_update, EXAM_CREATE, CAPTURE, REPORT_GENERATION;
patient_search is appended. Its policy is 30 requests per 60 seconds. All prior
policies are preserved. Field type/max_length=64/null/default/column stay intact.

Allowed operations are RemoveConstraint, AlterField and AddConstraint. There
is no RunPython, RunSQL, data migration, new table, new index, Patient model or
Patient schema change. Historical migrations 0001 and 0002 are unchanged.
AuditEventType is unchanged; no success-search audit event is introduced.

Migrations are exercised only against isolated synthetic PostgreSQL databases.
No production or diagnosysdb migration is authorized or represented as executed.

Reversing the schema is safe only when no patient_search bucket exists. A future
downgrade with active search buckets requires a separate operational decision.
No automatic deletion or downgrade cleanup is implemented. Existing bucket data
is preserved across the forward and tested empty-search-scope reverse paths.
