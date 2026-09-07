# Phase 1C — Secret remediation

Date: 2026-08-29

## Result

```text
COMPROMISED_SECRETS = 3
HARDCODED_ACTIVE_SECRETS_REMAIN = NO
NEW_LOCAL_DJANGO_SECRET_CREATED = YES
DJANGO_SECRET_SOURCE = ENVIRONMENT
DATABASE_PASSWORD_ROTATED = YES
ACTIVE_SECRET_VALUES_PRINTED = NO
EXTERNAL_SECRET_ROTATION_REQUIRED = YES
GIT_HISTORY_CLEANUP_REQUIRED = YES
```

No active secret value is reproduced in this document.

## Current configuration

The main settings module now requires these environment variables and has no secret fallback:

- `DJANGO_SECRET_KEY`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`

The database engine remains hard-coded to `django.db.backends.postgresql`; SQLite is not a fallback. `.env.example` contains placeholders only. `settings_baseline.py` uses the same variables and adds transaction-level read-only enforcement.

## Local secret store

- Directory: `~/.config/diagnosys/`, mode `0700`.
- Environment file: `~/.config/diagnosys/runtime.env`, mode `0600`.
- Storage: local FileVault-encrypted filesystem, outside Git.
- Django key: newly generated with a cryptographically secure generator.
- PostgreSQL password: newly generated with a cryptographically secure generator.

Only variable names and permissions were displayed. Values were never printed during Phase 1C.

## PostgreSQL role rotation

The configured role is local to the detected DiagnoSys setup: PostgreSQL listens only on localhost, the only observed active role connection was local, and no other project configuration reference was found outside this repository. The role is not superuser or role-admin; it has `CREATEDB`, which was required for the authorized probe.

`ALTER ROLE` completed and a connection using the new environment credential passed. PostgreSQL reports that the role has a password set.

The host currently accepts a deliberately invalid synthetic password over TCP, proving that local password authentication is not enforced. Therefore rejection of the former password is not technically verifiable until local host authentication is changed from its trust-equivalent behavior. That authentication policy was not changed in Phase 1C because it is infrastructure/security-baseline work.

## External and historical remediation

- The adjacent private-key artifact is production-capable, outside the Git root, and was not rotated or read. Its mode is restrictive, but external certificate/key rotation remains required before production use.
- Any deployed copy of the former Django signing key or database credential must be rotated through its owning environment. Phase 1C did not contact external systems.
- Git `HEAD` and history still contain prior literals. History rewriting, BFG/filter-repo, rebase, and force-push were not performed. A coordinated history cleanup is still required after all affected credentials are neutralized.

## Files changed

- `exam_core/settings.py`: required environment loading; PostgreSQL-only database configuration.
- `exam_core/settings_baseline.py`: same environment source plus read-only connection policy.
- `exam_core/settings_migration_probe.py`: disposable-database name guard and PostgreSQL environment configuration.
- `.env.example`: six non-secret placeholders using the validated local database name/port.

No models, views, URLs, middleware behavior, permissions, authentication behavior, or business logic were changed.
