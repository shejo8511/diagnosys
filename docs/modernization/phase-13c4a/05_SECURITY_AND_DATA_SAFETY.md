# Security and data safety

Patient update service, models, migrations, ETag/If-Match semantics, rate limits,
search, dependencies, lockfiles and report-resource policy remain unchanged.
Identification, full_name and birthday remain mutable. Missing If-Match remains
428 and stale If-Match remains 412.

No Patient update filesystem hook, media move, copy, deletion or bulk migration
is introduced. All phase database writes use owned synthetic PostgreSQL
databases on the isolated test cluster. Tests use temporary synthetic media.

Tenant authorization runs before artifact resolution. Selected sample graph
coherence and approved-root containment are checked before resource access.
Remote, loopback and private-network resources remain prohibited. Existing
resource budgets continue to apply.

The change does not resolve TLS revocation, GitHub Support cleanup, deployment
automation uncertainty or the production image-format allowlist. No production
readiness or universal secret-detection claim is made.
