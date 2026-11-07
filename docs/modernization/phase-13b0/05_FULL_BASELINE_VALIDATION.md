# Complete stable baseline validation

Validation runs only from the exact index materialization, never the mutable
React worktree. It requires a fresh Python 3.13.15 runtime matching all 59 lock
pins, pip check, fresh machine-readable audit, fresh frontend npm ci, typecheck,
lint, at least 146 committed-baseline frontend tests and build.

Backend validation requires fresh and forward synthetic PostgreSQL migrations,
Django checks, no-new-migrations, at least 675 full-suite passes, security,
dependency-security, local proxy and preproduction gates. The unchanged full
backend invocation inside security_gate.sh is the full regression run; it is
not replaced by subsets. Focused cold-health/PDF-import/PDF-report tests and
the 26 runtime probes are also required. No preproduction step is omitted.

Only localhost:5434 synthetic test databases and temporary media are allowed.
The preproduction script owns its fresh synthetic database. The forward check
keeps a synthetic sentinel across migration of an already-current schema;
this dependency-only transition adds no migrations.

Actual outcomes belong to the external hash-bound `11_dependency_audit.json`,
`12_full_validation.json` and `14_exact_tree_validation.json`. Unknown results
remain UNKNOWN/FAIL, never zero advisories. Historical 675/146 passes are not
carried as proof of the new candidate. No 245-test Phase 13B run is authorized.

## Current Phase 13B.0D validation authority

The continuation first validates the isolated dependency/report-policy candidate,
then stages only reviewed paths and repeats the focused and complete validation
from a fresh exact-index materialization. Each complete run uses a fresh Python
environment with all 59 locked packages, fresh machine-readable Python and npm
audits, synthetic migrations, the unchanged preproduction/security/proxy scripts,
and the committed frontend baseline. No failed or unknown audit means zero findings.

Current results are recorded in external `final-full-validation.json` and
`exact-full-validation.json`, with their underlying command and case receipts.
The final authority is `23_phase13b0d_final_receipt.json`. This document does not
predeclare complete or exact-index validation PASS. The original receipt names
above remain historical Phase 13B.0 evidence.
