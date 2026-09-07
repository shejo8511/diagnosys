# Phase 9 production security contract

## Required configuration

`exam_core.settings_production` fails closed unless it receives non-empty
database settings and Django key from the base settings plus explicit
`DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`,
`RATE_LIMIT_HASH_KEY` and `TRUST_PROXY_HEADERS`.

- hosts are comma-separated, non-empty, without wildcard or localhost;
- CSRF origins are explicit HTTPS origins, without wildcard or localhost;
- the rate HMAC key is at least 32 UTF-8 bytes and differs from Django's key;
- proxy trust is exactly `true` or `false`;
- optional rate limits/windows are positive integers;
- production remains PostgreSQL-only and `DEBUG=false`.

`.env.example` contains only blanks/invalid examples, never real values. All
secrets must come from the deployment secret manager. Frontend configuration
contains no API key or server secret.

## Trusted proxy contract

For the reference Nginx topology, backends bind privately, Nginx is the only
client, it terminates TLS and overwrites forwarding headers. Only after those
conditions are verified set `TRUST_PROXY_HEADERS=true`; this enables Django's
`SECURE_PROXY_SSL_HEADER` and avoids an HTTPS redirect loop behind the proxy.
Keep it false for a directly reached development/backend topology. Direct public
access to Django/Daphne is prohibited in production.

The real public hostname must match the Nginx `server_name`, certificate,
allowed hosts and HTTPS CSRF origin. These real values are deployment inputs and
remain unconfigured in the repository.

## Cookies, HTTPS and public headers

Production forces HTTPS redirect, Secure session/CSRF cookies, HttpOnly session
cookie, SameSite Lax, nosniff, strict-origin-when-cross-origin and DENY framing.
SessionAuthentication and CSRF remain the browser API contract. Nginx is the
public header owner and hides equivalent upstream values to avoid duplicates.

HSTS is one year (`31536000`) on React, API, legacy and WebSocket handshake
responses. `includeSubDomains=false` until every subdomain is proven HTTPS;
`preload=false` until an owner approves the irreversible operational
requirements. `FINAL_PRELOAD_DECISION = OPEN`.

Nginx must use a real CA-issued certificate and externally stored key. The
template contains paths/placeholders only. `/media/` is never directly served;
clinical content uses authorized endpoints with no-store behavior already
characterized.

## Release contract

Automated deployment requires `scripts/preproduction_gate.sh` PASS against an
isolated PostgreSQL test cluster and the canonical Python/Node environments.
Production release additionally requires documented completion of external
secret rotation/revocation, real TLS and domain inputs, coordinated Git-history
remediation, a capture request-size product value, audit retention/legal policy
and the HSTS preload decision (approval or explicit rejection).

Redis and Celery remain absent. Channels/Daphne remain required for the current
authenticated, tenant-scoped, Origin-validated WebSocket workflow.
