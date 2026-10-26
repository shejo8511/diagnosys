# Regression results

Status: BLOCKED_FOR_USER_ACTION. Functional tests pass; live dependency security
does not. No exact staged candidate is claimed.

Executed on 2026-10-24 using fresh Python 3.13.15 / Django 5.2.17, PostgreSQL
17.11, Node 24.20.0 / npm 11.19.0. All 59 current lock pins match; pip check PASS.

| Check | Actual result |
| --- | --- |
| Unmodified base full backend | 458 passed |
| New targeted tests | 81 passed, including 7 independent-connection races |
| Candidate full backend | 539 passed; 0 failed; 0 xfail |
| Characterization | 56 passed, included in full suite |
| Security baseline / hardening | 88 / 70 passed, included in full suite |
| Existing audit suite / rate-limit suite | 15 / 33 passed, included in full suite |
| Fresh PostgreSQL test-schema migrations | PASS |
| Synthetic current-schema backup/restore + forward migration | PASS |
| manage.py check / makemigrations --check | PASS / PASS |
| Fresh npm ci | PASS |
| Frontend tests | 146 passed |
| Typecheck / lint / build | PASS / PASS / PASS |
| Dependency security gate | FAIL: 58 raw, 1 exact approved exception, 57 unapproved |
| npm audit | 0 Critical, 3 High, 2 Moderate |
| scripts/security_gate.sh / preproduction_gate.sh | NOT_RUN after live dependency blocker |
| Exact staged-index materialization/validation | NOT_RUN; changes remain unstaged |

Coverage uses identical user/company/patient/exam/diagnosys_api/security_audit
scopes for the base and final worktree runs, including loaded migrations.

| Scope | Base | Candidate |
| --- | ---: | ---: |
| Total line coverage | 84.51% | 85.32% |
| Patient app | 86.60% | 89.96% |
| update_patient function | N/A | 100.00% |
| PatientDetailView.patch | N/A | 94.74% |
| Audit service module | — | 89.13% |
| Patient update rate adapter | N/A | 100.00% |

No total or Patient coverage regression. Existing React source is unchanged.

The first parallel full-suite attempt used a separately named test database.
An unchanged startup test requires the literal test_diagnosys_phase2 name; that
attempt was interrupted after identifying the harness mismatch (311 passed,
1 failed). The definitive full run used the required database and passed all
539 tests without changing the test. Both logs are preserved privately.

The synthetic restore comparison initially detected dropped-column ordinal
compaction and equivalent array-cast rendering by pg_dump/restore. Exact
logical schema equivalence was verified; the forward-migration comparison
then used the restored schema and allowed only lock_version and the approved
catalog extensions. Existing rows and append-only triggers were unchanged.

Python unapproved findings: certifi 1, DRF 3, Pillow 37, pypdf 11, Twisted 5.
The separate sixth Twisted finding is the existing exact exception, not a new
approval. npm High packages: undici, vite, zod. Requirements, frontend locks,
historical migrations and exception policy remain unchanged. Remediation needs
owner authorization; do not bypass the gate or extend the exception.

External evidence directory:
/Users/shejo8511/Documents/DiagnoSys-Private-Evidence/phase-13a-implementation-20261024.2Hs7DK

These are worktree validation results, not an exact staged-tree approval.
