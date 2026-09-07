# Phase 3D settings security model

## Environment separation

| Setting | Current source | Development value | Test value | Production target | Risk and Phase 3D action |
| --- | --- | --- | --- | --- | --- |
| Settings module | Deployment environment | `exam_core.settings` | `exam_core.settings_test` | `exam_core.settings_production` | Production is an explicit overlay; no runtime behavior or dependency versions were changed. |
| `DEBUG` | Base plus test/production override | `True` | `False` | `False` | Production and test responses cannot expose Django debug pages. |
| `SECRET_KEY` | Base required environment loader | Required `DJANGO_SECRET_KEY` | Required synthetic test value | Required `DJANGO_SECRET_KEY` | No fallback or committed example secret exists; production must use a secret manager. |
| `DATABASES` | Base, baseline read-only wrapper, test override | PostgreSQL with five required environment fields | PostgreSQL; exact local isolated target | PostgreSQL with five required environment fields | No SQLite fallback; tests fail closed and refuse `diagnosysdb`. |
| `ALLOWED_HOSTS` | Base plus test/production override | Existing explicit application list | `testserver`, `localhost` | Required explicit CSV | Production rejects empty values and any wildcard. |
| `CSRF_TRUSTED_ORIGINS` | Django default plus production override | Empty/default | Empty/default | Required explicit HTTPS CSV | Production rejects empty values, wildcards and non-HTTPS origins. |
| `SESSION_COOKIE_SECURE` | Django default plus production override | `False` | `False` | `True` | Secure cookies are mandatory under production HTTPS. |
| `SESSION_COOKIE_HTTPONLY` | Django default plus production override | `True` | `True` | `True` | Prevents script access to the session identifier. |
| `SESSION_COOKIE_SAMESITE` | Django default plus production override | `Lax` | `Lax` | `Lax` | Explicit production cross-site policy without disrupting ordinary navigation. |
| `CSRF_COOKIE_SECURE` | Django default plus production override | `False` | `False` | `True` | CSRF cookie is transmitted only over production HTTPS. |
| `CSRF_COOKIE_SAMESITE` | Django default plus production override | `Lax` | `Lax` | `Lax` | Explicit same-site CSRF baseline. |
| `CSRF_COOKIE_HTTPONLY` | Django default plus production override | `False` | `False` | `False` | Retained for AJAX compatibility; the token is still validated server-side. |
| `SECURE_SSL_REDIRECT` | Django default plus production override | `False` | `False` | `True` | Requires working TLS termination before traffic is enabled. |
| `SECURE_HSTS_SECONDS` | Django default plus production override | `0` | `0` | `31536000` | One-year host policy; verify HTTPS before first production response. |
| `SECURE_HSTS_INCLUDE_SUBDOMAINS` | Django default plus production override | `False` | `False` | `False` pending DNS review | Deployment-dependent; warning intentionally retained. |
| `SECURE_HSTS_PRELOAD` | Django default plus production override | `False` | `False` | `False` pending approval | Deployment-dependent and difficult to reverse; warning intentionally retained. |
| `SECURE_CONTENT_TYPE_NOSNIFF` | Django default plus production override | `True` | `True` | `True` | Explicit production MIME-sniffing protection. |
| `SECURE_REFERRER_POLICY` | Django default plus production override | `same-origin` | `same-origin` | `strict-origin-when-cross-origin` | Limits cross-origin referrer detail. |
| `X_FRAME_OPTIONS` | Django default plus production override | `DENY` | `DENY` | `DENY` | Denies framing/clickjacking. |
| `SECURE_PROXY_SSL_HEADER` | Django default plus production override | `None` | `None` | `None` pending trusted-proxy contract | Must stay disabled until a trusted proxy strips client headers and emits a canonical scheme header. |
| Media delivery | Root URL configuration | Authenticated application view | Authenticated view plus temporary media root | Authenticated application view | `MEDIA_ROOT` is never mapped through Django's development static helper. |

## Password validation decision

`PASSWORD_VALIDATION_STATUS = KEEP`

The existing four Django validators are retained: user-attribute similarity,
minimum length, common-password rejection and numeric-only rejection. This is
a safe baseline and changing password policy during stabilization could create
unexpected account-management behavior. The default minimum is currently eight
characters.

Before production onboarding, product/security owners should decide whether to
raise the minimum length and add breached-password screening. That review must
include Spanish UX text, administrator-created accounts, password-change flows
and recovery procedures. It is not a Phase 3D code blocker because the current
validators are active and covered by the existing security suite.

## Residual deployment requirements

- Inject the Django key and database credentials using the deployment secret
  manager; do not put them in `.env.example`, images, logs or tracked files.
- Replace the synthetic host/origin examples with the exact production names.
- Confirm TLS termination before enabling the production settings module.
- Make and record the HSTS subdomain/preload decision only after all relevant
  DNS names have been inventoried.
- Configure proxy scheme trust only with an explicit, reviewed proxy contract.
