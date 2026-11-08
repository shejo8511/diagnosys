# Phase 13C — security and privacy results

Targeted backend search and legacy-update regression validation passed 116 tests.
The migration/rate group passed 37 tests, including unchanged historical buckets,
prior/new/unknown scope acceptance, actor/Company/scope isolation and 30/60 quota.
The initial targeted frontend group exposed one test-harness ambiguity: a
location probe used an output element with an implicit status role. Replacing
that test-only probe with a span resolved it; the corrected group passed 37.
Strict typing/lint feedback in new test helpers is addressed without changing
application timeouts, workers, dependency files or test retry configuration.

The fresh workspace security gate passed. The dependency gate passed with zero
raw or unapproved Python findings, without exceptions. npm audit reported 10
moderate findings, zero high and zero critical findings. A bounded synthetic
browser review at 1440 and 390 pixels verified explicit submission, no query in
URL/referrer, responsive controls and focused safe errors. The existing scrollable
table is retained on narrow screens. This is not full accessibility certification.

These development results do not certify a future staged tree. Final fresh
security/dependency/proxy/privacy scans and exact-tree results are authoritative
only in the external Phase 13C receipt, bound to that precise tree.

Required closure: no query in URL, query keys, storage, logs, analytics, durable
audit values or limiter state; no client Company trust; no cross-tenant results;
no automatic search retry; no raw fetch in Patient components; no unsafe HTML.
Prior synthetic secret fixtures require exact unchanged-blob verification and
new tree-bound adjudication. No scanner relaxation is authorized.

Production remains unapproved. Image-format allowlist, historical TLS revocation
and GitHub Support cleanup retain their existing separate statuses. npm moderate
findings remain open at the measured count of 10 in the workspace audit; the
exact-tree audit result is recorded in the external receipt.
