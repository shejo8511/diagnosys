# Phase 8E next-phase decision

## Recommendation

`PRE_PRODUCTION_SECURITY_FOUNDATION`

The React foundation and its Patient/Exam read paths are mature, Patient
Create already introduces one clinical write, and Phase 8E safely migrates a
sensitive read. The remaining candidate UI slices are either mutation-heavy
or identity-sensitive. Adding Patient Update, Exam Create, report generation,
capture or auth UI before closing cross-cutting controls would expand clinical
risk and write volume without improving the production boundary that all of
those features depend on.

| Foundation control | Status | Evidence/gap |
| --- | --- | --- |
| audit trail | OPEN | report-access event required but not implemented |
| rate limiting | OPEN | no reviewed cross-endpoint policy |
| TLS/same-origin proxy | OPEN | trusted proxy topology/header contract not configured |
| production hosts/origins | PARTIAL | fail-closed settings exist; deployed values/topology unverified |
| CSP | OPEN | report/image requirements documented; final policy not enabled |
| HSTS | PARTIAL | one-year max-age exists; TLS topology, subdomains and preload unresolved |
| external secret rotation | OPEN | external rotation not evidenced |
| Git secret history | OPEN | repository history cleanup not evidenced |

The foundation phase should design privacy-minimal audit events and retention,
rate-limit policy, trusted TLS proxy/same-origin deployment, exact hosts and
origins, report-only then enforced CSP (including `img-src 'self' blob:` and
`frame-src blob:`), HSTS rollout, external secret rotation and coordinated Git
history remediation. It must preserve the current gates and should not bundle
a new clinical UI migration.

This recommendation is a handoff only; it is not executed in Phase 8E.

`SAFE_TO_BEGIN_PRE_PRODUCTION_SECURITY_FOUNDATION = YES`

`READY_FOR_PRODUCTION = NO`
