# Phase 9 durable rate limiting

## Design

The limiter uses PostgreSQL `RateLimitBucket` rows with a fixed window, scope,
HMAC-SHA256 key, count and expiry. A unique constraint covers
scope+key+window. Each attempt is one `INSERT ... ON CONFLICT DO UPDATE` with
`count = count + 1 RETURNING count` inside a transaction, so simultaneous
Django workers share one atomic count. No process-local cache, Redis, Celery or
new runtime dependency is used.

Identity components include authenticated actor/company technical IDs and only
the minimum operation subject. Anonymous login additionally uses normalized
credential input and validated network address. The complete identity is keyed
with `RATE_LIMIT_HASH_KEY`; only the 64-character digest reaches PostgreSQL.
Raw username, email, IP address, patient identifier and credential are not
stored. Production requires a dedicated key of at least 32 bytes, distinct from
`DJANGO_SECRET_KEY`.

## Central policies

| Scope | Default | API surface | Legacy surface |
| --- | --- | --- | --- |
| `AUTH_LOGIN` | 10 / 300 s | session login | signin and old login adapter |
| `PASSWORD_CHANGE` | 5 / 900 s | managed password change | managed password change |
| `PATIENT_CREATE` | 30 / 60 s | Patient Create | covered through current exam-start workflow by its stricter operation scope |
| `EXAM_CREATE` | 20 / 60 s | start exam | videoStream/streamExam exam start |
| `CAPTURE` | 120 / 60 s | exam capture | capture adapter |
| `REPORT_GENERATION` | 10 / 300 s | report generation | report selection/generation workflow |

The defaults are conservative initial controls, not load-tested product limits.
Every limit and window can be overridden with a positive production environment
setting. Tuning must use sanitized load/abuse evidence and preserve deterministic
boundary tests. Clinical image/report GETs are not mechanically limited in
Phase 9 because they are already authorization checked and their read-abuse
policy needs separate product/load evidence.

DRF denial is HTTP 429 with standardized `rate_limited` code and integer
`Retry-After`. Legacy denial is a sanitized Spanish response (plain text or the
existing JSON shape), also HTTP 429 with `Retry-After`; it reveals neither
username existence nor supplied values.

The first denied attempt for a bucket emits one minimal best-effort
`RATE_LIMIT_BLOCKED` audit event containing only the allowlisted scope. Further
attempts in that bucket do not create more events, bounding attack-driven audit
volume. The denial itself never depends on audit availability.

## Cleanup and operations

Expired buckets can be removed in bounded batches:

```sh
python manage.py cleanup_rate_limits --dry-run
python manage.py cleanup_rate_limits --batch-size 1000 --grace-minutes 5
```

Schedule the second command with the deployment's systemd timer or cron, under
the application identity and after a dry-run/metrics check. It deletes only
operational buckets whose `expires_at` is older than the grace cutoff; it never
touches AuditEvent. No distributed queue is required.

Tests cover below/above limit, API and legacy contracts, Retry-After, actor and
scope isolation, window reset, no raw identity, threaded concurrent increments,
endpoint coverage, bounded audit interaction and cleanup behavior.
