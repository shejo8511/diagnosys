# Phase 10 authentication API contract

Evidence: `user/api/views.py`, `user/api/serializers.py`,
`diagnosys_api/exceptions.py`, `tests/api/test_api_authentication.py` and the
Phase 9 audit/rate-limit integration tests. This is the existing contract.

| Operation | Contract |
| --- | --- |
| CSRF bootstrap | `GET /api/v1/auth/csrf/`, public, 200 JSON `csrf_token` plus CSRF cookie |
| Login | `POST /api/v1/auth/session/`, JSON `username` (max 150) and `password` (max 128, whitespace preserved) |
| Login success | 200 safe User representation; Django `login()` establishes/rotates the session and CSRF secret |
| Invalid credentials | 403 `authentication_required`, generic message and empty error details |
| Invalid fields | 400 `validation_error` |
| Missing/invalid CSRF | 403 `permission_denied` |
| Rate denial | 429 `rate_limited`, integer `Retry-After` header |
| Logout | `DELETE /api/v1/auth/session/`, authenticated + CSRF, 204 with no body; Django `logout()` flushes the session |
| Current actor | `GET /api/v1/users/current/`, 200 safe User or 403 `authentication_required` |
| Current company | `GET /api/v1/company/current/`, authenticated, 200 company context; unavailable company is not successful bootstrap |

User fields are exactly `id`, `username`, `email`, `first_name`, `last_name`,
`is_superuser`. No password/hash, session value, permission internals or secret
is serialized. The UI does not add role administration or expose the
`is_superuser` field as a new control.

Every login POST explicitly enforces CSRF even for an anonymous client. Every
authenticated logout/mutation uses SessionAuthentication CSRF checks. The
browser carries the HttpOnly session cookie with same-origin credentials;
JavaScript needs only the ephemeral CSRF header. Production retains Secure
cookies, SameSite Lax and strict host/origin configuration.

Authentication failure and expired session intentionally share a stable error
code. A rejected explicit login must be handled by the form, while that error
from a protected resource ends the current client session. Treating every 403
as expiry would incorrectly include CSRF and permission denials.

`AUTH_LOGIN` uses the existing PostgreSQL limiter (10 attempts/300 seconds by
default). No alternate auth endpoint or replay path is needed. Backend events
are `AUTH_LOGIN_SUCCESS`, `AUTH_LOGIN_FAILURE` and `AUTH_LOGOUT`, correlated by
the server-generated `X-Request-ID`. Failure/logout use the existing explicit
best-effort audit policy; successful login is audit mandatory.

No backend API/schema change is required for React authentication.
