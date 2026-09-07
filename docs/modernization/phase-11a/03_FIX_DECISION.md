# Fix decision

`FIX_DECISION = TEST_ONLY_FIX`

Fix Path A applies: Phase 9 explicitly selected fixed windows; original tests
specify wall-clock expiry and renewal; no rolling protection promise was found;
the deterministic diagnosis demonstrates the old test's uncontrolled window
membership. Changing the production algorithm would change that contract.

## Minimal correction

- A function-scoped `rate_limit_clock` fixture replaces only the limiter's
  module-local `timezone` binding. Its default is 12:00:10 UTC, safely inside
  the synthetic 300-second policy. It is opt-in, not global/autouse.
- The three existing endpoint-limit tests request this clock explicitly.
  The required 429 assertions remain; Retry-After assertions become exact 290
  seconds rather than merely positive.
- The existing cross-connection increment test supplies a fixed `now` to
  avoid the same clock defect at its 60-second boundary.
- Explicit service and real HTTP tests preserve boundary renewal, expiry,
  retry rounding, privacy and settings/clock restoration. Additional checks
  cover non-enumerating legacy denial, one allowed slot under eight concurrent
  attempts, and operational cleanup leaving audit evidence untouched.

No production Python file, caller, setting, limit, model, migration, API
response shape, frontend source or dependency changes. No Redis, Celery,
freezegun or time-machine. No xfail, flaky marker, removed assertion, increased
limit, disabled limiter, retry, sleep-until-boundary or retry-until-green.

The unchanged PostgreSQL unique scope/key/window constraint plus atomic upsert
continues to serialize increments in a window. No application-level locking
or schema change is necessary for this test-only repair.

Boundary bursts remain intentionally allowed under the existing fixed-window
policy; this patch does not weaken that policy or claim to strengthen it.
