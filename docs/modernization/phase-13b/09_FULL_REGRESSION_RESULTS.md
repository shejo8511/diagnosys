# Phase 13B — Full regression results

## Historical implementation validation

Fresh worktree backend regression: 675/675 PASS with `--runxfail`.
Total coverage: 85.46944858420268% (85.47% displayed).
Patient coverage: 89.95983935742971% (89.96% displayed).
Both equal the approved baseline; there is no coverage reduction.

The worktree preproduction gate was interrupted after the owner-confirmed
frontend repetition failed (223 passed, 22 failed). Only this validation's
verified pytest child received SIGINT; its parent gates exited with code 2.
The completed gate subsets were audit/rate/deployment 156 PASS,
characterization 96 PASS, security baseline 88 PASS and security hardening
159 PASS. Its second full-suite invocation stopped after 186 passing tests;
that partial count is NOT a complete backend result. The standalone 675-test
result above is separate and remains preserved.

Fresh migration, Django checks, no-new-migrations and pip check had passed.
The interrupted gate did not reach the dependency audit, frontend or proxy
steps. Dependency-security, security, local proxy and preproduction therefore
had no completed PASS for that interrupted execution. An unexecuted audit is UNKNOWN, not zero
findings. No exact-index validation was started.

The approved interpreter is Python 3.13.15. That historical runtime check verified
59/59 approved pins and `pip check` PASS. Backend, migrations, requirements and
frontend dependency manifests remain byte-identical to the approved base.
Runtime consistency is not a substitute for fresh security audits or gates.

Those historical results included 675 passing tests, 85.47% total coverage and
89.96% Patient coverage. Fresh validation uses the unchanged gate scripts,
isolated localhost:5434 synthetic PostgreSQL databases and temporary media.
No real application database, SQLite or real media is a test target.

## Current committed base and exact candidate boundary

BASE_SHA: `c09f582aaa6f2316a0196303c191edea0f841236`.
DEPENDENCY_REPORT_BASE: committed separately in Phase 13B.0E, with 780 backend
passes and stable Twisted 26.10.0. The previous 675-test and RC results remain
historical evidence only. Backend source, migrations, requirements and
security/report policies remain unchanged from the current committed base.

Phase 13B.2 requires an exact-index materialization with Python 3.13.15 and
PostgreSQL 17.11. Its external receipt records fresh and forward migrations,
Django checks, no new migrations, at least 780 backend passes, a fresh dependency
audit with zero raw/unapproved/unmapped findings and no exceptions, and the
complete security, local proxy and preproduction gates. An unexecuted or failed
gate is never recorded as PASS. The unchanged security gate includes the full
backend suite; the unchanged preproduction gate also invokes regression suites,
frontend checks and synthetic proxy validation. Required gate invocations are
not substitutes for their actual recorded outcomes.

The exact frontend materialization separately requires a fresh install, at least
245 passing tests with standard concurrency, typecheck, lint, build and npm audit.
Phase 13B.1A's isolated passes and Phase 13B.1B's 245/245 standard worktree pass
are context, not proof about the new staged tree. No coverage percentage is
carried forward as a newly measured Phase 13B.2 result.

PHASE_13B_STAGED_TREE: `RECORDED_IN_EXTERNAL_PHASE_13B2_RECEIPT`.
The external hash-bound receipt is authoritative for exact-tree completion.

## Production limits

Even a completed local PASS is not production approval. Stable Twisted replaced
the former time-bound RC in the separate dependency/report commit. Unknown audit,
metadata or provenance results fail closed. npm moderate findings (ten in Phase
13B.1B), the image-format allowlist, TLS revocation and GitHub Support cleanup
remain separate production follow-ups; the exact audit records actual counts.
