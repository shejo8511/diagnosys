# Root cause

`ROOT_CAUSE = TEST_CLOCK_NONDETERMINISM`

`CONFIDENCE = CONFIRMED` for the defect and deterministic reproduction.

## Proof before repairing existing tests

The new diagnostic suite ran against the unchanged production limiter and
unchanged original endpoint tests: **20 PASS in 23.66 seconds**. It patches
the `timezone` reference looked up by `security_audit.rate_limits`, replacing
only that module's binding with a controlled `now()` callable. Django's shared
`timezone.now` is untouched, so authentication, audit timestamps and sessions
cannot accidentally consume the limiter's synthetic clock values.

For the same synthetic username, client address, HMAC key and scope, with an
initially empty isolated bucket table and policy 1/300:

- 12:05:10 then 12:05:11 UTC: one bucket, count 2; legacy 200 then 429;
  API 403 then 429; Retry-After=289.
- 12:04:59.900 then 12:05:00.100 UTC: two buckets, count 1 each, identical
  identity hashes; legacy 200 then 200; API 403 then 403. This reproduces the
  exact observed legacy status mismatch, separated by only 200 ms.

The original test's assertion 429 assumes both calls belong to one window but
never establishes that assumption. Its wrong-password authentication work
occurs between real-clock samples. Execution timing can therefore change the
expected result without any code, identity, settings or database leak.

## Answers and limits of the evidence

**Why did the second login return 200 in the reproduction?** The limiter used
the new wall-clock bucket, so count=1 was allowed; invalid credentials then
rendered the normal legacy failure form. It was not a successful login.

**Was the real clock involved in the original test?** Yes. Neither the test
nor its fixtures supplied `now` or patched the limiter clock.

**Was a boundary crossed?** Yes, deterministically in the reproduction. The
historical failed gate did not record request timestamps or bucket snapshots;
its precise instants cannot be recovered. Confirming the defect and exact
failure mechanism does not fabricate those missing historical observations.

**Was test order involved?** It is unnecessary to reproduce the failure.
Each diagnostic case starts with zero buckets. Inspection found no persistent
rate-limit cache, mutable-policy write or leaking time patch. Order can change
where real time falls within a window, which is timing dependence, not a
leaked counter. Deliberate forward/reverse validation is recorded in the
regression results, separately from this pre-fix proof.

**Was production security affected?** No violation of the documented
fixed-window contract was established. The boundary allowance exists in
production by design and is now explicit; it is not a rolling bound.
No conclusion about protection against every abuse pattern is implied.

## State/isolation review

- `override_settings` is function-scoped; policy construction returns new
  dictionaries, and the limiter reads but does not mutate them.
- The limiter computes HMAC per call from settings. It has no module cache.
- Original service tests use explicit `now` for fixed-window assertions.
  The old threaded increment test also used real time and is stabilized.
- Function-scoped pytest-Django transactions isolate ordinary tests;
  concurrent tests use separate connections and transactional flush teardown.
- Test environment injection is confined to the pytest process and explicitly
  targets the isolated PostgreSQL database. Production-config tests use copied
  environment mappings in subprocesses.
- Cleanup only deletes expired operational buckets; it does not mutate policy,
  keys, clock, active counters or AuditEvent retention.
- Request context middleware resets ContextVars in `finally`; request IDs do
  not participate in rate-limit identity.
- A diagnostic regression enters/exits clock and settings/key overrides,
  verifies restoration, verifies the unchanged shared Django clock and proves
  that switching back to the original key restores its already-consumed slot.

No state-isolation or production-algorithm repair was indicated. This decision
was made after deterministic proof and before changing the existing tests.
