# Manual production checklist

All owners are roles awaiting named assignees. PENDING blocks actual cutover,
not completion of locally automatable Phase 11 engineering. No row below was
completed by writing a runbook or running a synthetic local test.

| ITEM | OWNER | STATUS | EVIDENCE_REQUIRED | BLOCKING | AUTOMATABLE |
| --- | --- | --- | --- | --- | --- |
| Reviewed immutable release / dirty worktree disposition | Release + repository owner | PENDING | Reviewed diff, release ID, locks/artifact hashes, rollback IDs, latest gate PASS | YES | Build/gate yes; approval no |
| External signing/DB/integration/key inventory and rotation | Security + service owners | PENDING | Consumer inventory, new version IDs, rollout, old-auth rejection/provider revocation | YES | Partly after separate authority |
| Git history remediation | Repository + Security + teammates | PENDING | Rotation first, encrypted mirror, refs/clone/cache inventory, coordinated rewrite and clean scans | YES | Only after coordinated authorization |
| Real DNS/domain | Network | PENDING | Exact FQDN and A/AAAA ownership/resolution | YES | Probes after authorization |
| Real TLS issuance/renewal/expiry monitoring | Security + Network | PENDING | Valid chain/name/key access, renewal drill, expiry alert test | YES | Issuer automation owner-managed |
| Hosts / exact HTTPS CSRF / same origin | Release + Security | PENDING | Real host/origin contract, verified browser cookies and no mixed content | YES | Partly with target |
| Private HTTP/ASGI/DB networking | Network + DBA | PENDING | Loopback binds, firewall rules, independent external port rejection | YES | Probes after authorization |
| PostgreSQL authentication / least privilege | DBA | PENDING | Approved authentication, old credential fails, minimum grants; not local trust-equivalent evidence | YES | Partly |
| Persistent private media mount | Storage + Release | PENDING | BASE_DIR/media persistence, permissions, disjoint static roots, release-switch test | YES | Partly |
| HSTS keep/change decision | Domain owner + Security | PENDING | Signed keep-current decision or reviewed subdomain/preload plan and rollback risk | YES | Decision no |
| Audit retention / legal holds | Legal + Product + Security | PENDING | Approved duration/options, holds, archive/backup treatment; no auto purge | YES | Decision no |
| Capture final body-size policy | Product/clinical owner + Release | PENDING | Supported cameras/quality, synthetic size/load evidence, identical bounded proxy/Django values | YES | Measurements yes; decision no |
| Backup/media consistency, retention, RPO/RTO | DBA + Storage + Product | PENDING | Matched encrypted backups, retention/hold policy, measured isolated restore drill | YES | Owner-managed after authorization |
| Supervisor / capacity / logging / alerts | Operations + Security | PENDING | One Daphne, private launchers, safe logs, disk limits, thresholds and alert delivery tested | YES | Partly |
| Actual authenticated/clinical/WS acceptance | Product + QA + Security | PENDING | Approved synthetic accounts/records, auth/CSRF/tenant/media/report/WS/rate/audit checklist | YES | Separate credential-injected path |
| Production smoke and cutover approval | Release commander | PENDING | Real verified HTTPS smoke, all signoffs, monitoring window and rollback rehearsal | YES | Smoke yes; approval no |
| SQLite reconciliation/disposition | Data steward + DBA | PENDING | 31/26/user/countries decisions and media mapping | NO for PG-only cutover; YES for SQLite removal | Business decision required |

Evidence store: restricted owner-controlled tickets/registry; record IDs,
timestamps and sanitized results, not secret values or clinical content.
MANUAL_EXTERNAL_ACTIONS_COMPLETE=NO. READY_FOR_PRODUCTION=NO.
