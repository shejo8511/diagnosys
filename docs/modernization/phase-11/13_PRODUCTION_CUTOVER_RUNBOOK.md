# Controlled production cutover — not executed

Owner: release commander, with Security, DBA, Network and Product signoffs.
Entry condition: all blocking manual checklist rows have approved evidence,
reviewed release artifact, current automated gate PASS and explicit deployment
authorization. Current workspace is dirty; do not deploy it as-is.

1. Review all accumulated changes, preserve user work and freeze the approved
   release artifact/commit, backend/frontend hashes and rollback release IDs.
2. Verify canonical `requirements.txt`, Phase 5 lock and frontend lock hashes;
   install in fresh build environments with Python 3.13.15 / Node 24.20.0 and
   npm 11.19.0; rerun all gates/audits. No implicit dependency upgrades.
3. Verify external secret replacement and old-credential revocation evidence.
4. Verify coordinated Git-history remediation status and fresh release scans;
   no historical compromised credentials may return through a rollback clone.
5. Start the approved maintenance/write-freeze window and confirm private
   PostgreSQL backup has completed successfully.
6. Capture a matching private media backup/snapshot and verify restoration
   evidence, RPO/RTO and hold/retention decisions.
7. Inject approved production environment outside Git; mount persistent private
   media at release `BASE_DIR/media`, not static roots. Verify least-privilege
   account, database authentication, write permissions and secret permissions.
8. DBA reviews `showmigrations` and `migrate --plan` against the ACTUAL target,
   backup and release. Apply only the approved plan. Phase 11 adds no migration;
   existing Phase 9 security audit migration must be present. Stop for any
   unreviewed schema/data operation. Never point test settings at production.
9. Build frontend with `/app/` base (`npm ci`, typecheck/lint/tests/build/audit);
   deploy complete artifact with prior hashed assets retained for old clients.
   Run production `collectstatic --noinput`; verify admin/legacy assets and
   ensure no media, key, backup or `.env` is in public trees.
10. Render the Nginx reference with real external certificate paths, canonical
    host and matched body limit; `nginx -t` with actual chain/key must PASS.
11. Start private HTTP/ASGI via `scripts/run_production.sh http` and `asgi` under
    the approved supervisor; one Daphne process for the current in-memory layer.
    Validate production module, loopback binds and local readiness with approved
    Host and X-Forwarded-Proto=https. Only then acknowledge proxy trust.
12. Start/reload Nginx under approved firewall rules; backend ports must fail
    external connection probes. Restore/public ingress is still controlled.
13. Verify real HTTPS chain, exact FQDN, HTTP canonical redirect and expiry alerts.
14. Verify `/app/`, login and seven direct-refresh routes, actual asset MIME/cache
    and strict CSP. Browser devtools: no mixed content or public secret values.
15. Verify required legacy patient update, exam create, capture, report and
    camera UI using approved synthetic/nonclinical acceptance records.
16. Verify `/api/v1/` unauthorized envelope and canonical X-Request-ID.
17. Verify actual authenticated `wss:` connection, allowed origin, group/lifecycle
    parity and rejected anonymous/foreign-origin/foreign-tenant cases. The local
    synthetic 101 proxy test is not a replacement for this acceptance test.
18. Verify session/CSRF lifecycle, Secure/HttpOnly/SameSite flags, login/logout,
    safe return paths, identity switching and no stale cross-user React cache.
19. Verify owned clinical image access and denied anonymous/cross-tenant access;
    direct `/media/` remains inaccessible. Never attach clinical contents.
20. Verify authorized report-file delivery and denied foreign/no-session access.
21. With explicit synthetic acceptance authority, check configured rate limits
    and 429/Retry-After without changing production policy or flooding users.
22. Verify expected audit events/UUIDs and no sensitive logs; do not purge audit.
23. Run the credential-free smoke below; authenticated/clinical acceptance stays
    a separate owner-controlled credential-injected path.
24. Confirm owner acceptance, gradually admit traffic and monitor aggregate
    errors/latency/413/429, liveness/private readiness, DB capacity, storage,
    private media failures, backup status and certificate expiry. Owners set
    thresholds/observation window and alert delivery before the change.
25. If acceptance/monitoring fails, keep/fence traffic, preserve evidence and
    follow the rollback runbook with the incident commander.

```sh
python scripts/production_smoke.py --base-url https://app.example.invalid
```

Smoke performs fixed GETs only, uses certificate verification/timeouts, follows
no redirects, carries no credentials and prints only fixed check names. It
tests unauthenticated ingress, not patient existence (SPA `/1` paths only load
HTML), account authorization, real WebSocket behavior or clinical correctness.
Never pass credentials/query secrets in its URL. The HTTP escape hatch accepts
only explicit loopback IPs for local fixtures, not a production host.

Abort conditions: missing owner evidence, unexpected migrations/dependencies,
public backend/media, failed TLS/auth/CSRF/tenant checks, leaking logs, missing
backup/media pair or gate failure. New clinical concurrency findings require a
separate bounded engineering phase, not an in-window patch or React migration.
