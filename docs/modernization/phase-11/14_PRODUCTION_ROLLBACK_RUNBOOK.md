# Production rollback — owner-controlled, not executed

Triggers: failed acceptance, auth/tenant/media leakage, elevated approved error
thresholds, failed readiness, corrupted/missing artifacts, TLS failure or
unexpected clinical behavior. Incident commander freezes changes and controls
traffic; preserve sanitized request IDs and audit evidence, never raw bodies.

| Layer | Controlled rollback | Constraint / evidence |
| --- | --- | --- |
| Backend application | Switch supervisor to reviewed previous immutable release and restart private listeners | Must support current schema and secret versions; no compromised credentials or unsafe settings restored |
| Frontend | Switch matching reviewed HTML/assets; retain prior hashed assets during client transition | HTML no-cache; stale tabs may require reload, session caches must stay identity-isolated |
| Proxy | Restore last reviewed configuration, `nginx -t`, controlled reload | Keep private binds, media denial, header trust and TLS; no DEBUG or public backend bypass |
| TLS | Restore valid noncompromised chain/key through certificate owner | Never disable verification or offer HTTP-only fallback; HSTS persists in clients |
| Database schema | DBA compares actual migration state with previous release; reverse only individually verified reversible operations | No blanket `migrate zero`; Phase 11 has no new migration, but existing release migrations still require review |
| PostgreSQL data | Separate approved restore to verified target only when required | Backup point, loss window, newer writes/audit and grants must be reconciled; app rollback is preferable when schema-compatible |
| Private media | Match DB restore point with authorized private snapshot and preserve newer files separately | Do not delete or expose newer clinical files; DB-only rollback may break references |

Before switching: record current and rollback artifact IDs, schema plan, secret
references, matched backup/media IDs, compatibility check and commander/DBA
approvals. Keep a usable forward-fix path. Do not use the dirty developer
worktree, force-push history or run destructive Git restoration.

After switching: repeat verified HTTPS smoke, private readiness, actual
session/CSRF, legacy and React acceptance, tenant-denied media/report checks and
approved audit/rate checks. Monitor during the agreed window; reopen traffic
only with owner acceptance. If schema/data compatibility is uncertain, stay in
maintenance and request DBA/incident direction, never assume reversibility.

A restore may lose post-backup writes. Preserve those deltas and legal/audit
evidence for approved reconciliation. Rollback completion requires service
checks AND a signed data/media consistency decision; success of a process
restart is insufficient. No rollback command was executed in Phase 11.
