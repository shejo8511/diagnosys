# Phase 13C — handoff boundary

Review the exact external receipt and staged tree before requesting a separate
commit approval. No commit, push, remote branch, deployment or production approval
is implied by this phase. The Phase 13B branch pointer remains unchanged.

Preserve the POST-body search contract, no-store errors, strict request allowlist,
server-owned tenant scope, exact 30/60 quota, explicit UI submission and transient
state. Preserve the original ETag/If-Match Patient update contract, session cache
cleanup and explicit conflict choices. Do not copy historical validation to a
changed tree without the required new verification.

Legacy GET search deprecation requires a separate owner decision. A downgrade
while patient_search buckets exist requires a separate operational cleanup
strategy; there is no automatic bucket deletion. Existing bucket values and old
scopes are preserved by migration 0003. O2 audit UI and O3 coverage tooling were
not authorized or implemented.

Image-format allowlist remains OPEN_PRODUCTION_FOLLOW_UP; historical TLS revocation
and GitHub Support cleanup remain PENDING. The workspace audit's 10 npm moderate
findings remain explicit follow-ups; consult the fresh exact-tree audit in the
external receipt before approval. No next feature is selected.
