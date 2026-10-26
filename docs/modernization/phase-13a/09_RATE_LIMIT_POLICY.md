# Patient update rate limit

Scope: patient_update. Policy: 20 requests per 300-second fixed window.
Identity: authenticated actor ID + authorized Patient's effective Company ID +
scope, hashed by the existing keyed HMAC mechanism. Superuser quotas remain
separate per effective Company. No Patient PK, payload or demographic value is
part of the identity.

The API resolves tenant authorization first. Foreign/absent IDs both return
404 without quota effects. Authorized no-op, malformed, invalid and stale
requests consume quota. Authentication/CSRF failures do not reach the limiter.

Beyond the limit: shared 429 envelope and positive Retry-After until the next
window; no retries. One best-effort RATE_LIMIT_BLOCKED event per blocked window.
Limiter persistence failure returns sanitized 500 before business mutation.

Existing numeric policies and the protected durable limiter implementation are
unchanged. The new adapter supplies effective Company to its public primitive.
Production's existing environment mechanism also applies to this scope:
RATE_LIMIT_patient_update_LIMIT and RATE_LIMIT_patient_update_WINDOW_SECONDS.
