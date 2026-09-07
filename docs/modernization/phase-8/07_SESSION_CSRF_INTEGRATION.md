# Phase 8 session and CSRF integration

## Bootstrap sequence

1. `SessionGate` queries `GET /api/v1/users/current/`.
2. An authenticated response enters a typed current-User context.
3. `CompanyGate` queries `GET /api/v1/company/current/`.
4. The shell renders only after both authorities are available.
5. Patient queries then use the same browser session cookie.

Loading, recoverable network error, and expired-session UI are distinct.
Authentication-required 401 or the API's expected 403 code is not retried.
The QueryCache invokes one guarded redirect to `/user/signin/`; a direct
legacy link remains visible if browser navigation is blocked.

`buildLegacyLoginUrl` accepts the current location but preserves `next` only
when the path is already `/app` or below `/app/`. It cannot accept a remote
URL. The current legacy login does not yet consume `next`, so successful login
continues its characterized `/user/home/` behavior; the parameter is safe
forward-compatible context, not a claimed redirect feature.

## CSRF

`fetchCsrfToken()` performs `GET /api/v1/auth/csrf/`; the returned masked value
is not logged or stored. `csrfRequestHeaders()` creates an ephemeral
`X-CSRFToken` header for a future mutation. Phase 8 invokes neither Patient
POST nor any other mutation, so the helper is foundation only and server CSRF
enforcement remains unchanged.

Vite presents `/app/` and `/api/` at one browser origin. Its development proxy
uses the backend target's Host and Origin so Django receives a coherent local
same-origin request. Production must use one external TLS origin; no CORS
fallback is defined.

Tests cover successful bootstrap, auth failure, one-shot expiry handling,
same-origin credentials, CSRF endpoint/header, and absence of token storage.

`SESSION_CSRF_INTEGRATION_STATUS = PASS`
