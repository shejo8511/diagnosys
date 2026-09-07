# Next phase decision

Select exactly one: **PRODUCTION_OPERATIONAL_COMPLETION**. Do not execute it
as part of Phase 10.

The auth presentation and session lifecycle now use the established secured
backend contract, with expanded automated evidence. Completing operational
release requirements is the most direct next step; auth UI completion does not
make another clinical mutation safe.

| Candidate | Safe to migrate/complete now? | Required foundation |
| --- | --- | --- |
| Patient Update | NO | approved update API and ETag/version If-Match lost-update protection |
| Exam Create | NO | uniqueness/concurrency and idempotency/replay design |
| Report Generation | NO | serialization/versioning and idempotent replay |
| Capture | NO | unique reservation, cross-worker file/concurrency and replay safety |
| WebSocket UI | NO | bounded parity/security/lifecycle plan; capture writes remain blocked |
| Begin production operational completion | YES | owner-coordinated runbooks and explicit authority for each external action |
| Remove Django templates | NO | required legacy workflows remain |
| Remove Channels | NO | legacy WebSocket workflow remains |
| Remove SQLite | NO | unresolved legacy data freeze/delta decision |

Before release: rotate/revoke exposed external secrets and credentials;
coordinate Git-history remediation; provision real TLS certificate and domain
values, validate private backend topology; approve capture request-size policy;
make audit-retention/legal and HSTS subdomain/preload decisions. Real deployment
and operator acceptance checks are still required.

An automated gate is evidence about the code/security foundation, not evidence
that those external actions happened. **READY_FOR_PRODUCTION = NO**.
No deployment, external rotation, history rewrite, new clinical slice or next
phase is executed automatically.
