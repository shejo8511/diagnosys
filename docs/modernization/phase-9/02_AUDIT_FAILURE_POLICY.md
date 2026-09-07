# Phase 9 audit failure policy

## Policy vocabulary

- `TRANSACTION_BOUND / FAIL_CLOSED`: evidence and business database mutation
  commit together. Audit failure aborts the operation.
- `FAIL_CLOSED`: a successful sensitive delivery is not returned if mandatory
  evidence cannot be stored.
- `BEST_EFFORT`: database storage failure is contained so the primary security
  action can complete. Invalid event construction is never silently swallowed.

| Event/category | Policy | Reason |
| --- | --- | --- |
| login success | `FAIL_CLOSED` | do not establish an unaudited new session |
| login failure | `BEST_EFFORT` | failed credentials remain denied during audit outage |
| logout | `BEST_EFFORT` | session termination must not be prevented |
| password change | `TRANSACTION_BOUND / FAIL_CLOSED` | credential mutation and evidence are one database transaction |
| patient create/reuse | `TRANSACTION_BOUND / FAIL_CLOSED` | clinical identity write/reuse is mandatory evidence |
| exam create/reuse | `TRANSACTION_BOUND / FAIL_CLOSED` | clinical episode write/reuse is mandatory evidence |
| sample create/state change | `TRANSACTION_BOUND / FAIL_CLOSED` | clinical mutation and evidence commit together |
| capture create | `TRANSACTION_BOUND / FAIL_CLOSED` | DB writes roll back and a newly created file is removed on failure |
| report generation | `TRANSACTION_BOUND / FAIL_CLOSED` | DB writes roll back and file content is removed/restored on failure |
| successful clinical image view | `FAIL_CLOSED` | authenticated, authorized access must be evidenced before delivery |
| successful report file view | `FAIL_CLOSED` | authenticated, authorized access must be evidenced before delivery |
| blocked rate bucket | `BEST_EFFORT`, once per blocked bucket | denial still occurs; bounded signal avoids attack-driven audit spam |

Denied clinical reads are not recorded in Phase 9. This avoids turning resource
enumeration into privacy-bearing evidence and avoids unbounded denial spam. The
authorization response remains unchanged. A future denied-access catalog would
need aggregation, retention and disclosure review.

`record_event_best_effort()` catches only Django `DatabaseError`. Catalog,
metadata and programming errors still surface. Mandatory callers use
`record_event()` directly. Tests demonstrate patient mutation rollback and
capture/report filesystem compensation when mandatory evidence fails.

Operational alerting for best-effort storage failure is not implemented because
no approved telemetry sink exists. Deployment must add an external health/error
signal without request bodies, credentials or clinical values before claiming
audit-outage observability.
