# Phase 13B — Checkpoint manifest

Current base commit: `c09f582aaa6f2316a0196303c191edea0f841236`.
Current base tree: `d333331078390fed6b72e602e524c18785f20932`.
Dependency/report base: committed separately in Phase 13B.0E.
Historical implementation base: `d210decfbe442bab686e77aba2be82e5d301e4cb`,
tree `d40792b32a5c0258a1f56d2ff4dcc04e4960c5bc`.
Local branch: `feature/phase-13b-react-patient-update-ui`.
Phase 13A branch, local main and origin/main must remain unchanged.

## Reviewed candidate scope

The planned explicit staging set contains 35 paths: 23 frontend implementation,
test and fixture paths, plus these 12 Phase 13B documents. Fourteen existing
files are modified and 21 previously untracked files are added, yielding 676
candidate files from the current 655-file base. No additional repository path,
path deletion, rename, mode change, dependency change or
backend/migration change is authorized.

The exact literal path list, change type, file mode, blob ID and SHA-256 belong
in the private staged manifest. No final tree ID is embedded here: editing this
document to insert it would change that very tree.

## Preserved historical checkpoint

Historical status: BLOCKED_FOR_USER_ACTION. Implementation and bounded visual
review were complete, but that checkpoint lacked a full passing validation.
After the owner's stabilization confirmation, one standard repetition passed
typecheck/lint and returned 223 passed, 22 failed, zero skipped tests. Output
again contained 5,000 ms timeouts, including failures in unchanged features.
Host load remained very high; the exact root cause is not represented as proven.
No further automatic repetition or test-limit change was made.

Earlier results (245/245 before the HTTP-cache follow-up, then 212/245 with
33 failures after it) remain private historical evidence only. Standalone
backend regression passed 675/675 with unchanged 85.47% total and 89.96% Patient
coverage. The subsequent preproduction invocation was interrupted after the
frontend failure; no complete gate PASS is claimed. See the precise scope in
09_FULL_REGRESSION_RESULTS.md.

At that checkpoint, all 35 paths were unstaged and no exact candidate had been
materialized. The failed and interrupted evidence remains preserved.

## Phase 13B.2 closure scope

Phase 13B.1A Attempt 2 passed resource readiness, 8/8 controls and all 22
historical cases once in isolation. Phase 13B.1B passed the complete 11 files
(125 tests), those files combined (125 tests), and the standard suite (245 tests,
zero failures/skips), plus typecheck, lint and build. No product/test correction,
timeout change, retry or repository worker-configuration change followed the
diagnosis. HISTORICAL_ROOT_CAUSE: UNPROVEN. Resource observations do not prove
Docker or general resource contention caused the historical failures.

Phase 13B.2 freezes the 23 source/test/style/route paths and finalizes only
existing documents within the frozen 35-path candidate. Explicit staging and
fresh frontend/backend/security/proxy/preproduction validation must bind to the
same materialized index. The documentation records requirements and prior
completed results; it does not predeclare the later exact-tree gates as passed.

PHASE_13B_STAGED_TREE: `RECORDED_IN_EXTERNAL_PHASE_13B2_RECEIPT`.

The external final receipt is the authority for completed validation. It must
bind all required evidence to one unchanged staged tree, verify zero tracked
unstaged changes and preserve failed historical attempts without treating them
as current passes. Materialization must come from `git checkout-index`, followed
by fresh npm installation and complete frontend/backend/gate validation.

## Handoff

No commit, push, tag, remote branch, history rewrite or deployment is authorized.
Only after all required gates and exact-tree checks pass may the owner be asked
to review and approve that exact Phase 13B staged tree for a separate commit.
Production remains blocked by the limits documented in this phase's handoff.
