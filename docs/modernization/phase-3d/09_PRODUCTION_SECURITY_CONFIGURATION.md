# Phase 3D production security configuration

## Implemented controls

- Use `DJANGO_SETTINGS_MODULE=exam_core.settings_production`.
- `DEBUG=False`; Django debug error pages are disabled and synthetic 500 tests
  prove response bodies do not include exception, secret, database, patient or
  filesystem sentinels.
- Django secret and all PostgreSQL connection fields are required environment
  values with no default secret and no SQLite fallback.
- Allowed hosts and CSRF trusted origins are required; wildcards are rejected
  and CSRF origins must use HTTPS.
- Session/CSRF secure cookie flags, HTTPS redirect, one-year HSTS, MIME sniffing
  protection, strict referrer policy and frame denial are explicit.
- Clinical media remains behind the authenticated, tenant-aware application
  view. Production URLs never map `MEDIA_ROOT` through the development static
  helper.
- 106 active diagnostic `print()` calls were removed from user, company,
  patient, exam and Celery modules. Sensitive exception strings are no longer
  returned from the remediated responses.
- `.env.example` contains empty secret/password fields and synthetic invalid
  host/origin examples only.

## Required deployment inputs

| Variable | Requirement |
| --- | --- |
| `DJANGO_SECRET_KEY` | Strong, unique value injected from the secret manager. Never reuse test/development/history values. |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | Least-privilege production PostgreSQL identity and exact endpoint. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated exact production hostnames; no wildcard. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated exact HTTPS origins; no wildcard. |

## Release checklist

1. Complete and evidence historical credential cleanup and all required key/
   credential rotations.
2. Resolve or formally dispose of dependency advisories; unresolved reachable
   critical/high findings block release.
3. Provision TLS, confirm redirect behavior and decide HSTS subdomain/preload
   only after the DNS/service inventory.
4. If a reverse proxy is used, document header stripping and scheme-setting
   behavior before configuring `SECURE_PROXY_SSL_HEADER`.
5. Supply exact hosts/origins and run `scripts/security_gate.sh` in a controlled
   build environment against an isolated local PostgreSQL test cluster.
6. Collect static assets using the reviewed deployment flow; do not use Django
   development media serving for clinical files.
7. Validate backup/restore, media permissions, audit/event handling, monitoring,
   incident response and rollback without copying clinical content into logs.

## Current release decision

`READY_FOR_PRODUCTION = NO`

Primary blockers are the unresolved dependency findings, required external-key
rotation, required Git history cleanup/credential evidence, proxy/TLS topology
configuration, exact production host/origin configuration and the HSTS
subdomain/preload decision. Phase 3D hardening is complete, but it does not
constitute production authorization.
