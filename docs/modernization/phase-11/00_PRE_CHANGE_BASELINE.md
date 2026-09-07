# Phase 11 pre-change baseline — BLOCKED

Captured 2026-09-05. This is the Gate 0 evidence record, not a Phase 11
implementation or production-readiness approval.

`PHASE_11_STATUS = BLOCKED`

`PRE_CHANGE_BASELINE = FAIL`

Gate 1 explicitly requires STOP if the baseline fails. No application,
configuration, test, dependency or deployment changes were made. Gates 2 onward
were not executed. This baseline report is the only Phase 11 repository edit.
No fix or rerun was attempted after the failure. Further work requires explicit
authorization.

## Repository and runtime

| Field | Observed evidence |
| --- | --- |
| Git root | `exam_core/` |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Initial porcelain entries | 109: 53 modified, 19 deleted, 37 untracked |
| Initial staged paths | 0 |
| Initial tracked diff | 72 files, 884 insertions, 2107 deletions |
| Python / Django | 3.13.15 / 5.2.17, existing `.venv-phase5-verify` |
| PostgreSQL server / dump client | 17.11, local Homebrew installation |
| Node / npm | 24.20.0 / 11.19.0 |
| Required backend / frontend baseline | 283 / 146 passing tests |

All pre-existing changes were preserved. No staging, commit, checkout, reset,
restore, stash, clean, merge, rebase, history rewrite, fetch or push occurred.
The locally configured origin and refs were inspected without contacting the
remote. No production provider, certificate, DNS or external secret operation
was performed.

Node 24.20.0 was selected per command from the already verified temporary
Phase 10 runtime, without changing the system installation or shell profile.
PostgreSQL 17.11 is the observed version, not the older 17.5 in historical
planning material. No runtime dependency was upgraded.

## Required documentation read

The following prerequisite documents were read before implementation was
considered:

- Phase 9: `04_PRODUCTION_PROXY_ARCHITECTURE.md`,
  `05_EXTERNAL_SECRET_ROTATION_RUNBOOK.md`,
  `06_GIT_HISTORY_REMEDIATION_RUNBOOK.md`, `10_REACT_CSP_POLICY.md`,
  `11_PRODUCTION_SECURITY_CONTRACT.md`, `12_PREPRODUCTION_GATE_RESULTS.md`,
  `14_PHASE_10_HANDOFF.md`.
- Phase 10: `03_REACT_AUTH_ARCHITECTURE.md`, `06_SESSION_CACHE_ISOLATION.md`,
  `08_AUTH_SECURITY_REVIEW.md`, `10_BACKEND_REGRESSION_RESULTS.md`,
  `12_NEXT_PHASE_DECISION.md`, `13_CHECKPOINT_MANIFEST.md`.

The entire Phase 11 request was read. Historical SQLite reconciliation and
secret-remediation evidence was also inspected read-only; no disposition,
rotation or revocation decision was inferred from it.

## Gate execution and failure

The existing `scripts/preproduction_gate.sh` was the baseline entry point. It
invokes the security gate and complete backend regression suite before the
Python vulnerability audit and frontend validation. Its existing fail-fast
behavior stopped the command with exit code 1.

Checks used `exam_core.settings_test`, the required isolated local PostgreSQL
test database `test_diagnosys_phase2` at `localhost:5434`, and synthetic test
credentials. No credential values are included in this record. The fresh
migration check created only the gate-owned `test_diagnosys_phase9_fresh` after
verifying it did not already exist, and removed it after verification.

| Check | Actual result in this Phase 11 baseline |
| --- | --- |
| Fresh isolated PostgreSQL migration | PASS, including `security_audit.0001_initial` |
| Fresh database Django check | PASS |
| Audit / rate-limit / deployment focused suites | 28 PASS, 25.16 s |
| Django system check | PASS |
| Migration drift before regression | No changes detected |
| Production deploy check | Only previously accepted W005 and W021 |
| Existing environment `pip check` | PASS |
| Characterization | 52 PASS, 49.35 s |
| Strict security baseline | 88 PASS, 103.69 s |
| Security hardening | 20 PASS, 9.31 s |
| Complete backend suite | **282 PASS, 1 FAIL, 381.25 s** |
| Security gate | FAIL; full backend regression did not pass |
| Preproduction gate | FAIL; exit code 1 |
| Post-regression drift check | NOT REACHED |
| Python vulnerability audit | NOT REACHED; no new advisory-count claim |
| Canonical frontend typecheck / lint / tests / build / audit in gate | NOT REACHED |
| Nine-protected-migration gate tail | NOT REACHED; source fingerprints unchanged independently |

The failing test was:

```text
tests/rate_limit/test_endpoint_limits.py:41
test_legacy_login_denial_is_sanitized_and_bounded

Expected second POST /user/signin/: HTTP 429
Actual second POST /user/signin/: HTTP 200
AssertionError: assert 200 == 429
```

The focused rate-limit suite passed earlier in the same gate. That does not
cancel the full-suite failure, nor prove that the login limiter is correct or
incorrect in production.

Read-only inspection found a possible timing dependency: this test uses the
real clock with a one-request, 300-second policy. `consume_rate_limit()` in
`security_audit/rate_limits.py` keys counters by fixed wall-clock windows. Two
requests crossing a window boundary would use different counters. The failed
run did not capture request timestamps, so this is a hypothesis, **not a
confirmed root cause**. No clock mocking, policy alteration or implementation
fix was applied, and the failure was not bypassed by retrying.

## Independent clean-install checks already started before failure

These checks completed in a newly created temporary directory outside the
repository. They do not replace the missing full frontend baseline or the
failed backend gate.

| Check | Result |
| --- | --- |
| New Python 3.13.15 virtual environment, exact `requirements/phase5.lock.txt` | Installation PASS |
| Fresh Python `pip check` | PASS |
| Fresh frontend `npm ci --workspaces=false` from copied frontend directory | PASS, 234 packages installed, 0 reported vulnerabilities |
| Fresh frontend typecheck | PASS |
| Fresh frontend production build | PASS, 160 modules |
| Fresh frontend `npm audit` | 0 vulnerabilities |
| Fresh frontend lint / test suite | NOT EXECUTED |

The first temporary npm invocation using `--prefix` from the repository
directory failed with a workspace/lock lookup error. Running from the actual
copied frontend directory with `--workspaces=false` succeeded using the
unchanged lockfile. No lock regeneration or dependency upgrade was performed.
The optional `fsevents` install-script warning was not automatically approved;
typecheck and build still passed.

An official Nginx validation image was downloaded to the local Docker cache
while the baseline ran. No container, proxy listener or deployed service was
started. No proxy runtime validation or TLS certificate generation occurred.
Temporary verification environments and tool caches are not deliverables and
must not be versioned.

## Data and source safety

The following before/after fingerprints matched after the gate stopped.
PostgreSQL was read with `default_transaction_read_only=on`. Dump streams were
hashed without saving or displaying their contents. Only the random
`\\restrict` / `\\unrestrict` control lines were removed before hashing.
Media contents were hashed, not inspected or modified.

| Artifact | Matching SHA-256 |
| --- | --- |
| `diagnosysdb` normalized data | `de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544` |
| `diagnosysdb` normalized schema | `d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e` |
| SQLite artifact | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Media tree, 487 files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| `requirements.txt` | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` |
| Python exact lock | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| Frontend package | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| Frontend lock | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| Phase 9 audit models | `65928184dfc92e058929a650182688e7ccd1a3bf06e6a8073ae7b5c93a4d1089` |
| Phase 9 audit migration | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` |

All 289 inventoried application, test, deployment, script, frontend-source and
requirements files matched the pre-change fingerprints, including the
protected migration files. No Phase 11 migration exists. This Markdown report
is outside that source inventory and is the only Phase 11 edit.

`DIAGNOSYSDB_DATA_WRITES = 0`

`DIAGNOSYSDB_SCHEMA_WRITES = 0`

`SQLITE_WRITES = 0`

`REAL_MEDIA_WRITES = 0`

## Stop condition and handoff

`CODE_CONFIGURATION_READY = NO`

`AUTOMATED_VALIDATION = FAIL`

`MANUAL_EXTERNAL_ACTIONS_COMPLETE = NO`

`READY_FOR_PRODUCTION = NO`

The immediate blocker is the failed baseline assertion, not an external manual
action. Diagnose and resolve or establish a deterministic explanation for it
only after explicit authorization, then rerun the required baseline before
starting Gate 2. Do not substitute the prior Phase 10 result of 283 backend /
146 frontend passes for evidence from this run. Do not begin production
cutover, clinical concurrency work, template removal or SQLite removal.
