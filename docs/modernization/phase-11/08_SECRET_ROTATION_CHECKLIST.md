# External secret inventory and rotation checklist

No credential values or key material were read, printed, generated or rotated
in Phase 11. See Phase 1C secret remediation and Phase 9 rotation runbook.

| Secret / consumer | Classification | Required owner action | Evidence for COMPLETE |
| --- | --- | --- | --- |
| Local Django signing key | CURRENT_LOCAL_ONLY; created in Phase 1C | Do not mistake local replacement for deployed rotation | Local historical record only; production evidence separate |
| Deployed Django signing key / exposed historical copies | EXTERNAL_ROTATION_REQUIRED | Inventory deployments, replace independently, invalidate affected sessions; no compromised fallback | Secret version ID, deployment IDs/time, new signing behavior works, old behavior rejected, session impact accepted |
| Local PostgreSQL credential | ROTATED locally in Phase 1C, revocation unproven | Preserve local setup; do not change HBA here | Historical ALTER ROLE evidence; invalid synthetic password still accepted locally, therefore no revocation proof |
| Deployed DB credentials | EXTERNAL_ROTATION_REQUIRED | Rotate through DBA, require approved password authentication and least privilege | New credential works, old fails under enforced authentication, grants reviewed; never record either value |
| RATE_LIMIT_HASH_KEY | EXTERNAL_ROTATION_REQUIRED for first production provisioning | Independent secure key; assess counter/key rollover window with Security | Secret reference/version, independence confirmed, rate behavior/429 regression and overlap decision |
| Adjacent private key artifact outside Git root | UNKNOWN consumer; EXTERNAL_ROTATION_REQUIRED if deployed | Identify owner/issuer/consumer without exposing material, revoke/replace affected key/cert | Provider revocation/issuance IDs or fingerprints, consumer rollout and old-key rejection evidence |
| Production TLS private key | EXTERNAL_ROTATION_REQUIRED / NOT_CONFIGURED | Approved issuer/secret system provisioning outside repo | Nonsecret certificate fingerprint/expiry, owner and renewal/revocation evidence |
| External integration API keys | UNKNOWN external inventory; none found in active runtime environment reads | Product/Security inventory providers, CI, deployment and adjacent systems | Owner-signed inventory; provider replacement/revocation evidence for any discovered key |

Required sequence: identify all consumers -> provision replacement through
owner-controlled secret store -> test authorized nonclinical operation -> roll
consumers -> revoke old credential -> confirm old authentication fails -> scan
current release and coordinate history remediation. Rotation must precede
history cleanup; deleting Git text never revokes a key.

Evidence must use ticket/provider IDs, key version IDs, fingerprints, timestamps,
owner approvals and sanitized success/failure counts, never passwords, tokens,
session cookies or key contents. Production injection must avoid CLI arguments,
logs, tracked `.env`, screenshots and frontend bundles. Local file permissions
alone do not prove external revocation.

EXTERNAL_ROTATION=MANUAL_ACTION_REQUIRED. REVOCATION=MANUAL_ACTION_REQUIRED.
No external API call, secret-store mutation or history operation is authorized
by this checklist's existence.
