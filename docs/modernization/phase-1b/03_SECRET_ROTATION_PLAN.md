# Phase 1B — Secret rotation plan

Date: 2026-08-29
Rotation performed: no
Secret values included in generated artifacts: no

Three previously detected secret-bearing locations were reconfirmed. No value was copied into the worktree or these reports. During Phase 1B, however, a diagnostic display of the existing settings module inadvertently emitted the two literals stored there to tool output. They are not repeated here and must now be treated as exposed. The external private-key value was never displayed.

| Order | Type | File/location | Classification | Probable use | Risk |
|---|---|---|---|---|---|
| 1 | PostgreSQL credential | Main Django settings module | `UNKNOWN` | Database authentication | The literal was exposed in diagnostic output; reuse could expose any environment accepting it |
| 2 | Django signing secret | Main Django settings module | `PRODUCTION_CAPABLE` | Sessions, signed values, reset/security tokens | The literal was exposed in diagnostic output; disclosure permits forgery of artifacts protected by it |
| 3 | TLS/private key material | `../dianosysprepro.pem` | `PRODUCTION_CAPABLE` | TLS endpoint or deployment identity | Key disclosure can permit endpoint impersonation or unauthorized decryption/signing, depending on deployment |

## Rotation procedures

### 1. PostgreSQL credential

1. Identify every consumer and determine whether the credential is local-only or reused.
2. Create a new least-privilege role/credential or rotate through the managed database procedure.
3. Inject the new value through an environment/secret store; do not hard-code it.
4. Deploy consumers, validate connectivity and authorization, then revoke the old credential.
5. Audit failed authentication and remove obsolete role grants.

Impact: incorrect sequencing can interrupt database access. Do not rotate until every consumer and rollback route is known.

### 2. Django signing secret

1. Generate a strong independent value in the deployment secret manager.
2. Update each application instance consistently during a coordinated rollout.
3. Restart workers and validate authentication/signing flows.
4. Expire or invalidate sessions and other signed artifacts as required.
5. Remove the source literal only in the authorized security-remediation phase.

Impact: active sessions and signed links/tokens may become invalid. A maintenance and user-communication plan may be required.

### 3. TLS/private key

1. Confirm the endpoint/certificate inventory and responsible operator without transmitting the old key.
2. Generate a new key and certificate through the approved certificate manager or CA.
3. Store the new key in the deployment secret store with least-privilege permissions; never place it in Git.
4. Deploy and reload the endpoint during an approved window.
5. Validate certificate chain, hostname, expiration, and service health.
6. Revoke/retire the old certificate and remove all old key copies from active hosts after rollback time expires.

Impact: coordinated deployment/reload and possible short connection interruption. Rotation requires external-infrastructure authorization.

## Phase 2 constraints

- Tests must use synthetic, test-only secret values.
- Tests must not read the main settings literals or the external private key.
- Rotation evidence must record operator, time, target environment, validation, rollback decision, and old-secret revocation without recording any value.
