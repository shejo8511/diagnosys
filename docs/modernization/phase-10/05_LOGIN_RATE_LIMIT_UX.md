# Login rate-limit UX

The existing backend AUTH_LOGIN bucket and PostgreSQL limiter remain authoritative
(default 10 attempts per 300 seconds). The UI does not rotate keys, usernames,
endpoints or proxy identifiers, and does not add a bypass.

Shared ApiError carries optional `retryAfterSeconds` only for HTTP 429. Parser
accepts bounded integer seconds or a parseable weekday HTTP date; values must be
finite and between 0 and 86400 seconds. Missing, negative, huge, malformed or
expired values produce no countdown, not a crash or fabricated wait duration.

Every 429 displays generic Spanish “Demasiados intentos” guidance. A valid
deadline disables submission and displays remaining seconds. Expiry only enables
the button: it never submits, refetches credentials or schedules a mutation.
If no usable header exists, the generic message remains and another attempt
requires explicit user action; the server limiter still applies.

Pending login is guarded both by disabled controls and an immediate ref, so
double submit cannot race React state. Password is cleared after failure.
Backend failure messages and Retry-After raw values are not rendered.
Tests cover header parsing, typed propagation, visible countdown, disabled
submit and no POST when the countdown ends. Existing backend rate tests remain
the authority for actual limiting; mock UI tests do not substitute for them.
