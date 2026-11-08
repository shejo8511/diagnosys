# Regression validation

The focused suite covers real PDF regeneration after identification, name,
birthday, date and TypeExam-name changes; image presence in the resulting PDF;
unchanged legacy files; deterministic report replacement and rollback; both
capture-first and report-first creation; tenant rejection; invalid references,
symlink escapes and missing resources.

Initial focused execution: 124 passed, one failed. The isolated diagnostic
confirmed an assertion on extracted display text, after successful PDF/image
checks. The test now normalizes PDF text whitespace before checking the same
exact display name. It does not relax the image or artifact-identity assertions.

Corrected candidate results: 125 focused checks and 171 Patient update/search/
rate checks passed. Full preproduction executed 160 audit/rate/deployment,
116 characterization, 88 security baseline, 244 security hardening and
877 complete backend tests, plus 270 frontend tests. All passed.

Fresh and forward PostgreSQL migration, manage check, makemigrations check,
pip check, frontend typecheck/lint/build, dependency security, security,
local proxy and preproduction gates passed. Fresh Python audit: zero raw
findings. Fresh npm audit: zero critical/high and ten moderate findings.

The exact staged materialization must repeat validation after staging. Its
results are recorded separately in the private final receipt, bound to the
resulting tree ID. Prior review results are not carried as new execution.
