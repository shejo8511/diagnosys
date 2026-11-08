# Phase 13B — Handoff boundary

The approved Phase 13A API remains the unchanged backend contract. This phase
adds Patient Update UI only: no delete, bulk edit, new clinical fields, tenant
controls, relationship editing, uploads or clinical workflow expansion.

Before any next phase, review the external final receipt and exact staged tree
identity. A commit requires separate owner approval for that tree; no commit,
push, tag, remote branch or deployment is authorized by this implementation.
Do not carry historical validation forward as if it validated a changed tree.

Keep the canonical detail cache versioned. Create must not seed plain Patient
data into it. Update entry requires a fresh ETag, all conflict decisions remain
explicit and any future change must preserve session cleanup and dirty-route
protection. Frontend coverage tooling is not established; adding it requires a
separate dependency decision, not an unreported addition in this phase.

The current base is `c09f582aaa6f2316a0196303c191edea0f841236`: Phase 13B.0E
separately committed stable dependencies and report-resource policy. The
time-bound Twisted RC restriction is historical and is not an active exception.
Production follow-ups remain: npm moderate findings (ten in Phase 13B.1B,
OPEN_NONBLOCKING for candidate validation), image-format allowlist, historical
TLS revocation and GitHub Support sensitive-history cleanup. No operational or
production readiness follows from a UI test pass.

The original 223 PASS / 22 FAIL result remains failed historical evidence. Later
diagnosis produced 22 isolated passes; complete-file and combined runs each
passed 125 tests, and the standard ready-environment suite passed 245/245.
No product or test corrections followed that diagnosis. The historical root
cause remains UNPROVEN. Phase 13B.2 exact staged-tree results must be reviewed
separately in its external receipt before any commit approval.

PHASE_13B_STAGED_TREE: `RECORDED_IN_EXTERNAL_PHASE_13B2_RECEIPT`.
