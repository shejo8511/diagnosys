# Rate-limit semantics

`DOCUMENTED_INTENT = FIXED_WALL_CLOCK_WINDOW`

`CURRENT_IMPLEMENTATION = FIXED_WALL_CLOCK_WINDOW`

`TEST_EXPECTATION = second same-identity attempt in the same window is denied`

`DO_THEY_MATCH = YES when the test controls window membership; the old endpoint test did not`

## Evidence beyond implementation

Phase 9 `08_RATE_LIMITING_IMPLEMENTATION.md`, Design, explicitly selects a
fixed window with scope/key/window uniqueness and atomic PostgreSQL increments.
Its operations section documents reset/expiry and cleanup. The Phase 9 schema
document also identifies fixed-window buckets. The original
`test_fixed_window_limit_retry_and_scope_identity_isolation` starts at
12:00:01 UTC with W=60 and requires Retry-After=59, not 60: expiry is the next
wall-clock boundary, not first-attempt time plus W. The original reset test
requires a new bucket in a new window. These executable expectations specify
wall-clock alignment independently of the implementation being diagnosed.

The Phase 9 production contract promises configured positive limit/window
values, shared persistence, privacy, 429 and Retry-After. It does not promise
a sliding/rolling interval or a first-request-anchored window. The Phase 10
handoff requires preserving that policy. There is no basis in these contracts
to silently replace it with a different algorithm.

## Exact contract and security implication

For one scope and HMAC identity, N attempts are permitted in each epoch-aligned
half-open interval `[k*W, (k+1)*W)`. All attempts, including denied attempts,
increment that interval's count. The expiry is `(k+1)*W`; Retry-After is the
remaining seconds rounded up, with a minimum of one. Scope/identity isolation
and cross-worker atomic increments do not merge neighboring intervals.

`SECURITY_IMPLICATION = up to 2N allowed attempts can cluster across a boundary`

Can two requests only milliseconds apart both pass the limiter solely because
they straddle a wall-clock boundary? **YES.** This is the existing fixed-window
tradeoff, not a rolling W-second guarantee. With invalid credentials, passing
the limiter still does not authenticate: legacy returns its existing 200
failure form and API returns its existing 403 error.

Boundary renewal is accepted here as the already selected fixed-window policy,
supported by the original reset and exact Retry-After tests. Phase 9 did not
spell out the 200 ms example; Phase 11A makes that consequence explicit rather
than inventing prior burst testing or a new security promise. It is acceptable
for preserving this contract, **not** evidence that fixed windows satisfy every
future product/load/abuse requirement. A requirement to prevent boundary bursts
would require an explicitly authorized policy change and separate validation.
No such new policy is introduced in this baseline repair.

## Unchanged caller mapping

| Scope | Callers inspected |
| --- | --- |
| AUTH_LOGIN | legacy `signin`, old `login_view`, API `SessionView.post` |
| PASSWORD_CHANGE | legacy company managed-password adapter, API `ManagedPasswordView` |
| PATIENT_CREATE | API `PatientListCreateView.post` |
| EXAM_CREATE | API `StartExamView`, legacy `videoStream` and `streamExam` |
| CAPTURE | API `CaptureView`, legacy `guardar_captura` |
| REPORT_GENERATION | API `GenerateReportView`, legacy report-selection POST |

These callers converge through `consume_request_limit` into the same
`consume_rate_limit`. API denial uses DRF `RateLimited`; legacy denial uses the
sanitized response adapter. No caller, scope, configured limit, key policy,
production setting or transaction boundary changes in Phase 11A.
