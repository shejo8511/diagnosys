# Phase 9 external secret rotation runbook

`STATUS = MANUAL_ACTION_REQUIRED`

No external provider was contacted and no secret value or private-key content
was read, displayed, copied or rotated in Phase 9.

## Inventory without values

| Secret type | Known reference | Consumer/integration | Status |
| --- | --- | --- | --- |
| TLS/private key material | adjacent artifact previously recorded as `../dianosysprepro.pem`; historical references in Phase 1B/1C/3D docs | unknown external TLS endpoint or deployment identity | production-capable; rotation/revocation not evidenced |
| historical Django signing secret | earlier Git/settings history and possibly deployed secret stores | Django session/signing consumers | source externalized; deployed rotation not evidenced |
| historical PostgreSQL credential | earlier Git/settings history and possibly deployed database consumers | PostgreSQL role/deployments | local remediation recorded; all deployed reuse/revocation not evidenced |

## Authorized rotation procedure

1. Assign deployment, PKI, Django and database owners; inventory consumers by
   identifier only and confirm maintenance/rollback windows.
2. For the TLS identity, issue a new key and certificate through the approved
   CA/secret manager. Generate/store the key outside Git with least privilege.
3. Deploy the new certificate chain/key paths to the Nginx-rendered
   configuration, validate configuration, hostname, chain and expiry, then
   reload with monitored rollback available.
4. Validate HTTPS and WebSocket handshakes, `/app/`, legacy and `/api/` on the
   real hostname. Revoke the old certificate/key identity through its issuer or
   provider and remove old deployed copies according to policy.
5. Generate an independent Django signing key in the secret manager, coordinate
   session/reset-token invalidation impact, deploy all workers consistently,
   validate login/CSRF/logout and retire the former value everywhere.
6. Rotate each affected database credential/role using least privilege. Deploy
   consumers with the new secret, validate allowed operations and backup/jobs,
   then revoke the old credential and test that it can no longer authenticate.
7. Only after rotation/revocation evidence exists, execute the separately
   coordinated Git-history procedure in `06_GIT_HISTORY_REMEDIATION_RUNBOOK.md`.

Rollback may restore the immediately previous TLS configuration only while the
old credential remains unrevoked and the incident owner explicitly accepts the
risk. Once compromised material is revoked, rollback means issuing/deploying a
new credential, never reactivating the exposed value.

Completion evidence must record secret identifier/fingerprint (never value),
owner, environment, timestamps, affected consumers, successful checks,
revocation confirmation, old authentication failure, rollback disposition and
incident/change-ticket reference. Until all affected environments provide that
evidence, `EXTERNAL_SECRET_ROTATION = MANUAL_ACTION_REQUIRED`.
