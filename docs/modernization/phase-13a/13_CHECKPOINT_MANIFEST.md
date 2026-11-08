# Phase 13A checkpoint

## Historical initial Phase 13A checkpoint

Base commit: e4bd398c26087c5f90f786f8f72561088ace1e5a.
Branch: feature/phase-13a-patient-update-contract.

Checkpoint status: BLOCKED_FOR_USER_ACTION due to live dependency security
findings. Changes are preserved UNSTAGED; no Phase 13A staged candidate or exact
index validation is claimed. HEAD and the index remain at the approved base.

Scope: one Patient concurrency field/migration; Patient domain/API helpers;
creation serialization; audit catalog/privacy validation and its required
catalog migration; one rate policy and adapter; focused tests; these documents.

No frontend source, dependency/lock, historical migration, protected limiter,
legacy template/route or historical Phase 7 document is changed.
No commit, push, tag, remote branch, rewrite or deployment is authorized.

The external receipts record reviewed worktree paths and SHA-256 values, the
security blocker and actual validation results. Exact staging/materialization
and final preproduction validation remain pending. No new tree ID is embedded
in repository documentation.

## Current Phase 13A.3C import-boundary supplement

This supplement supersedes only the current-state interpretation of the
historical checkpoint above. The 45-path Phase 13A.2 staged candidate and its
Patient Update implementation are preserved in the private before manifest.
Historical receipts and dependency decisions are not rewritten.

Phase 13A.3B isolated `COLD_START_IMPORT_LATENCY`: the first real URLconf
resolution imported the report/signing stack before the liveness view ran:

`exam_core.urls -> diagnosys_api.urls -> exam.api.urls -> exam.api.views ->
exam.services.__init__ -> exam.services.reports -> exam.reporting ->
xhtml2pdf -> pyHanko/cryptography`.

The legacy `exam.urls -> exam.views` branch also imports the same renderer.
The root ASGI cold requests took 4.47–6.03 seconds; direct health view calls
took less than 2 ms. This is not evidence of a Twisted/Daphne deadlock or a
database-dependent liveness view.

The selected correction is design A: import `xhtml2pdf.pisa` locally inside
the existing synchronous `render_pdf_bytes` function. The lightweight
`exam.reporting` callable remains available to the service's default renderer
and legacy compatibility adapter; importing that callable no longer imports
the third-party PDF/signing stack. No URL, authorization, storage, report
response, Patient Update, dependency, lock or migration contract changes.
Import errors still propagate when report execution requests the renderer.

Fresh-process structural regressions check URLconf, health, Patient list,
detail and update resolution, delayed import errors, and an authorized report
that loads the real renderer and persists a nonempty, one-page PDF. The tests
target the observed PDF/signing modules, not the general `cryptography`
package when another legitimate component independently requires it.

The reviewed worktree measurements on 2026-10-25 are:

| Control | Actual result |
| --- | --- |
| Ten cold root-ASGI health requests | 10/10 within 3 s; 0.992–1.327 s |
| Ten cold root URLconf imports | 10/10 within 3 s; 0.905–1.293 s |
| Ten sequential health requests, first request included | 10/10 within 3 s; maximum 0.974 s |
| Direct view, sync Client, corrected AsyncClient, ASGI communicator | 5/5 each, HTTP 200 within 3 s |
| Structural and existing module-boundary tests | 21 passed |

The private AsyncClient helper now uses exactly one default Host. Its previous
HTTP 400 was a diagnostic defect, not a product failure. It remains outside
Git. Repository timeout values are unchanged: no preloading, warm-up request,
startup sleep, skipped first request, retry or reduced security probe is added.

Full reporting, Daphne, dependency, coverage, migration, frontend, security,
proxy and preproduction validation remain mandatory on both the worktree and
the new exact staged materialization. Their actual outcomes and the new tree
identity are bound externally by `19_phase13a3c_final_receipt.json` in
`phase-13a3c-import-decoupling-20261025.rDhLNp` under the private evidence root.
No self-referential tree ID is embedded in this document. Neither these
focused measurements nor historical PASS receipts authorize a release commit;
only a completed new exact-tree receipt may support a separate owner decision.

Twisted 26.10.0rc1 remains non-production-only under the unchanged exact wheel
and provenance policy. The mandatory review checkpoint is 2026-11-07; the
absolute cutoff is 2026-11-18, with no automatic extension. A corrected stable
release blocks the RC immediately; unavailable metadata/audits/provenance fail
closed. Image-format allowlisting, historical TLS revocation and GitHub Support
cleanup remain separate production follow-ups. No commit, push or deployment
is authorized in Phase 13A.3C.
