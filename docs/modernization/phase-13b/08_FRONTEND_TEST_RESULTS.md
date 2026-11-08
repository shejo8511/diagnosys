# Phase 13B — Frontend test results

## Historical failed worktree validation

Patient detail GET now uses `cache: "no-store"`, with an assertion in the
existing adapter test. Following the owner's environment-stabilization
confirmation, one complete standard revalidation was attempted on 2026-10-26.
Typecheck and lint passed. The full suite returned 223/245 PASS and 22 failures,
with zero skipped tests and exit code 1. Build was not run after that failure.
That execution was not a complete frontend PASS. No further automatic
retry, timeout increase, worker change or unrelated test modification was made.

The output contains 5,000 ms timeout diagnostics; failures span new Update
cases and existing Company, Exam, Patient and session flows. The one-minute
host load was observed at 627.35 during validation. Docker was the largest CPU
consumer in an earlier process snapshot. These observations support an
environment investigation, but do not prove the cause of every failed test.
The failed receipt is preserved privately without raw application output.

## Completed diagnosis and standard validation: 2026-11-07

The authoritative Phase 13B.1A Attempt 2 receipt verified resource readiness,
eight passing baseline controls and one isolated pass for each of the exact 22
historical cases. Isolation used a fresh process per case and an explicitly
authorized single-worker CLI selection. Repository worker configuration and
timeouts were not changed; no retry was performed. The classification was
PASS_ISOLATED for all 22, not proof that resources caused the historical failures.

Phase 13B.1B independently verified the preserved candidate and performed a
fresh npm installation using Node 24.20.0 and npm 11.19.0. Docker stayed stopped.
Its single resource snapshot passed. With normal repository concurrency and
timeouts, the complete 11 historical test files passed separately (125 tests),
then together (125 tests), followed by one standard suite (245 PASS / 0 FAIL).
No tests were skipped. No React act, unhandled-error, rejection or open-handle
warnings were reported. Typecheck, lint and build passed. npm audit reported
zero critical, zero high, ten moderate and zero low findings.

- INITIAL_FRONTEND_EXECUTION: 223 PASS / 22 FAIL; preserved as failed evidence.
- INITIAL_ENVIRONMENT: severe local resource contention observed.
- INITIAL_ROOT_CAUSE: not established.
- BASELINE_CONTROLS: 8/8 PASS.
- ISOLATED_REPRODUCTION: 22/22 PASS.
- FILE_LEVEL_REPRODUCTION: 125 PASS.
- COMBINED_HISTORICAL_FILES: 125 PASS.
- STANDARD_SUITE_UNDER_READY_ENVIRONMENT: 245 PASS / 0 FAIL.
- TIMEOUT_CHANGES: none. RETRIES: none.
- WORKER_CONFIGURATION_CHANGES: none in the repository; grouped and full runs
  used normal concurrency.
- PRODUCT_OR_TEST_CORRECTIONS_AFTER_DIAGNOSIS: none.
- HISTORICAL_ROOT_CAUSE: UNPROVEN.

No current failure justified an order-pair experiment in either diagnostic
phase. No product defect, test-harness defect or shared-state leak was proven.
These observations do not establish Docker as the cause of the old failures.

## Earlier attempts, preserved separately

The first full repetition after the HTTP-cache follow-up returned 212/245 PASS
and 33 failures. Its typecheck/lint passed; build was not run. These receipts
remain in a separate private archive and do not approve the current candidate.

A bounded three-case diagnostic reproduced two 5,000 ms test timeouts: the
unchanged CompanyGate context test and the Patient Update initial-form test.
The fresh-edit-GET case passed; 46 unselected cases were skipped by the explicit
diagnostic filter. This is not a full-suite PASS. High system load and a large
wall-clock discontinuity were observed, but the precise cause is not claimed
as proven. No timeouts, worker settings or unrelated tests were changed.

Before the HTTP-cache follow-up, Node 24.20.0 and npm 11.19.0 were used with a
fresh `npm ci`. The approved package.json and package-lock.json hashes remain
unchanged. That worktree `npm audit` reported zero vulnerabilities, including
zero high and critical findings. The following are historical pre-follow-up
results, not the outcome of the current failed validation:

- Typecheck: PASS.
- Lint, with zero warnings allowed: PASS.
- Full frontend suite: 245/245 PASS; zero failures or skipped tests.
- Build: PASS; generated dist is not a tracked release artifact.
- Baseline suite: 146 tests; net increase: 99 tests.

The full suite includes the existing Create, Patient Detail, Exam/media/report,
session and authentication flows, plus Update entry/write/conflict/navigation,
the versioned adapter, metadata, three-way helper and architecture boundaries.
No test timeout, worker configuration or unrelated feature test was changed.

Earlier runs are retained as failed evidence, not overwritten: lint exposed
test-code issues subsequently corrected; an earlier full run failed two existing
report/session tests. Both passed in the complete pre-follow-up 245-test run.
Host contention was observed but is not claimed as their proven root cause.
An isolated diagnostic pass was not used as a substitute for the full suite.

## Coverage and browser evidence

No supported frontend coverage command/provider is established in the approved
project. Statement/branch coverage for PatientUpdatePage, the Patient adapter,
reconciliation helper and API metadata is therefore NOT AVAILABLE. No coverage
dependency was added. Passing tests are not represented as coverage percentages.

The bounded desktop/mobile review and masked synthetic browser captures are
described in 06_ACCESSIBILITY_AND_PRIVACY.md. They supplement, rather than
replace, the automated suite.

## Exact Phase 13B.2 candidate authority

The Phase 13B.1B results validate the preserved worktree. A new checkout-index
materialization must independently pass
fresh installation, audit, typecheck, lint, all tests and build independently.
The external hash-bound staged manifest and exact-tree receipt are authoritative
for that result; this document deliberately contains no self-referential final
tree ID and does not predeclare exact-tree validation PASS.

PHASE_13B_STAGED_TREE: `RECORDED_IN_EXTERNAL_PHASE_13B2_RECEIPT`.
