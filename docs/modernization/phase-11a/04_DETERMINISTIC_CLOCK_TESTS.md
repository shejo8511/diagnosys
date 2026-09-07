# Deterministic clock evidence

The pre-repair diagnostic suite passed 20/20 in 23.66 seconds against the
unchanged production implementation. These cases remain committed-ready
regression tests, not a discarded proof or an expected failure.

## Synthetic cases

B is 2026-08-30 12:05:00 UTC, an epoch-aligned 300-second boundary.
Policy N=1, W=300; the same identity is used for both attempts in each case.
Every case starts with no buckets. All data and credentials are synthetic.

| Case | First / second time | Second limiter result | Legacy statuses | API statuses | Second Retry-After computation |
| --- | --- | --- | --- | --- | --- |
| A, same window | B+10 / B+11 s | denied | 200 / 429 | 403 / 429 | 289 |
| B, boundary crossing | B−0.100 / B+0.100 s | allowed | 200 / 200 | 403 / 403 | 300, not sent as denial header |
| C, before fixed expiry | B / B+299 s | denied | 200 / 429 | 403 / 429 | 1 |
| D, after fixed expiry | B / B+301 s | allowed | 200 / 200 | 403 / 403 | 299, not sent as denial header |
| C with offset X | X=B+10 / X+299 s | allowed, next fixed window | 200 / 200 | 403 / 403 | 291, not sent as denial header |

The last row prevents confusing a fixed interval with a first-request-anchored
or sliding interval. Expiry is the fixed bucket boundary, not X+W.
Invalid credentials are used: an allowed attempt is **not** authentication
success. HTTP tests enforce CSRF using the existing synthetic bootstrap helper.

Service tests verify aligned starts, exact expiry, same HMAC identity, one row
with count 2 inside a window versus two rows with count 1 across a boundary.
HTTP tests verify the same persisted evidence through both login adapters.
Only the denied case has one `RATE_LIMIT_BLOCKED` audit event.

## Retry-After

At offsets 0, 0.1, 298.1 and 299.999 seconds, denied decisions return 300, 300,
2 and 1 seconds respectively. Tests assert positive values, a maximum of W,
ceiling rather than truncation, and the actual legacy HTTP 429 header.
API and legacy integration tests check exact headers at offsets 11 and 299.

## Clock and isolation mechanics

The fixture uses only pytest monkeypatch and stdlib `Mock` / `SimpleNamespace`.
It replaces `security_audit.rate_limits.timezone`, the binding used by
`consume_rate_limit` to call `now()`. It does not replace the shared
`django.utils.timezone.now`. Mock invocation counts prove that only the two
limiter attempts consume synthetic time, not middleware/audit/session work.
The patch is opt-in and restored on each test's teardown.

No sleeps, wall-clock boundary waiting, retry loop, new dependency or mutation
of the limiter's decision function is used. The real PostgreSQL atomic upsert,
HMAC, policy lookup, caller and HTTP adapters execute normally.

The original three endpoint tests now pin 12:00:10 UTC and continue to demand
429, with exact Retry-After=290. The existing concurrency increment test uses
an explicit fixed `now`. A second concurrency test starts eight attempts with
a barrier, one identity and limit 1: only one may be allowed, while counts must
be exactly 1 through 8 on separate database connections.
