# Phase 6 checkpoint manifest

Captured on 2026-08-30 after the definitive Phase 6 gates. No staging, commit,
push, reset, restore, checkout, stash, clean, merge, or rebase was performed.

## Checkpoint identity

| Field | Result |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Phase 6 status | `PASS` |
| Staged paths | 0 |
| Model/schema changes | 0 |
| New migrations | 0 |
| New runtime dependencies | 0 |

The dirty worktree predates this phase. At final capture it has 101 porcelain
status entries: 53 modified, 19 deleted and 29 untracked entries, with no
staged path. These totals describe the shared multi-phase worktree and must not
be attributed wholesale to Phase 6.

## Phase 6 path inventory

### `ARCHITECTURE_NEW` + `LOGIC_EXTRACTED` (11)

- `company/selectors.py`
- `company/services.py`
- `patient/selectors.py`
- `patient/services.py`
- `exam/selectors.py`
- `exam/reporting.py`
- `exam/services/__init__.py`
- `exam/services/exams.py`
- `exam/services/samples.py`
- `exam/services/capture.py`
- `exam/services/reports.py`

`exam/reporting.py` is reporting infrastructure. The six implementation
service modules are Company, Patient, Exam, Sample, Capture and Report; package
`__init__.py` only exports their contracts.

### `ADAPTER_CHANGED` (4)

- `user/views.py`
- `company/views.py`
- `patient/views.py`
- `exam/views.py`

Only service/selector routing and associated imports/compatibility adapters
belong to Phase 6. `patient/views.py` and `exam/views.py` are also in the prior
mixed-provenance list, so their Phase 6 hunks require manual review.

### `TESTS` (8 paths, 7 created + 1 existing Phase 6 hunk)

- `tests/architecture/__init__.py`
- `tests/architecture/test_module_boundaries.py`
- `tests/services/__init__.py`
- `tests/services/test_company_services.py`
- `tests/services/test_patient_services.py`
- `tests/services/test_exam_services.py`
- `tests/services/test_selectors.py`
- `tests/security_hardening/test_error_safety.py` — only the Pillow monkeypatch
  owner changed from the old view module to `exam.services.capture`; the
  generic-error contract is unchanged.

### `DOCS` (13)

- `docs/modernization/phase-6/00_PRE_CHANGE_BASELINE.md`
- `docs/modernization/phase-6/01_DOMAIN_BOUNDARIES.md`
- `docs/modernization/phase-6/02_LOGIC_EXTRACTION_MAP.md`
- `docs/modernization/phase-6/03_MODULAR_CONVENTIONS.md`
- `docs/modernization/phase-6/04_APPLICATION_USE_CASE_CATALOG.md`
- `docs/modernization/phase-6/05_SELECTOR_CATALOG.md`
- `docs/modernization/phase-6/06_TRANSACTION_BOUNDARIES.md`
- `docs/modernization/phase-6/07_FINAL_MODULE_DEPENDENCY_GRAPH.md`
- `docs/modernization/phase-6/08_VIEW_RESPONSIBILITY_DELTA.md`
- `docs/modernization/phase-6/09_API_READINESS.md`
- `docs/modernization/phase-6/10_BUSINESS_RULE_CATALOG.md`
- `docs/modernization/phase-6/11_REMAINING_ARCHITECTURAL_DEBT.md`
- `docs/modernization/phase-6/12_CHECKPOINT_MANIFEST.md`

`PHASE_6_PATHS = 36` (31 created, 5 modified)

## Mixed provenance

The 13-path pre-change mixed-provenance list remains unchanged:

1. `.gitignore`
2. `company/templates/list_patient.html`
3. `exam/consumers.py`
4. `exam/templates/reports/reportExam01.html`
5. `exam/templates/stream/listExams.html`
6. `exam/templates/stream/streamExam.html`
7. `exam/views.py`
8. `exam_core/settings.py`
9. `exam_core/urls.py`
10. `patient/urls.py`
11. `patient/views.py`
12. `requirements.txt`
13. `user/templates/home.html`

Phase 6 altered only `exam/views.py` and `patient/views.py` from this list.
They remain `MIXED_PROVENANCE = MANUAL_HUNK_REVIEW_REQUIRED`; none of the other
11 mixed paths received a Phase 6 edit.

## Definitive gate evidence

| Gate | Result |
| --- | --- |
| Python / Django | 3.13.15 / 5.2.17 |
| Characterization | 52 passed |
| Security baseline strict | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Architecture | 9 passed |
| Direct services/selectors | 19 passed |
| Full suite with comparable coverage | 181 passed |
| Security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |
| Coverage | 79.26% (1357/1712), Phase 5 78.39% |
| `pip check` | PASS |
| dependency audit | no known vulnerabilities; 0 Critical/High/Medium/Low |
| lock reproducibility | 57 installed lines, exact sorted Phase 5 lock match |
| Django check | PASS |
| migration drift | PASS, `No changes detected` |
| fresh PostgreSQL migration | PASS, 70 graph rows; disposable DB removed |
| architecture import/cycle check | PASS, 0 new cycles |

Two diagnostic runs were classified and resolved without production changes:

- `OUTDATED_TEST_ASSUMPTION`: one hardening test patched `exam.views.Image`
  after Pillow ownership moved to `exam.services.capture`; only that patch
  target changed and the external generic-error assertion still passes.
- `TEST_ENVIRONMENT_MISMATCH`: an isolated characterization run used
  `test_diagnosys_phase6_characterization`, while the baseline startup test
  deliberately requires `test_diagnosys_phase2`; the canonical rerun passed
  52/52.

Neither is an application behavior or security regression.

## Schema, dependency and data invariants

All nine protected migration SHA-256 values match the pre-change manifest.
The Phase 5 requirement hashes remain:

- runtime: `5168ad6009a793e1e05cf2df8ce925db0c9c12153e9379a74a4281b8338b7de1`
- test: `71e14cd63b7c85ee6b28f1b4ad9abe27cb420b5b8b61592a27a7daead82ec28e`
- lock: `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29`

| Artifact | Pre Phase 6 | Final | Result |
| --- | --- | --- | --- |
| production PostgreSQL data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | same | no writes |
| production PostgreSQL schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | same | no writes |
| SQLite SHA-256 | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | same | no writes |
| media fingerprint / files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 | same / 487 | no real-media writes |

Production aggregates remain 8 users, 8 companies, 39 patients, 163 exams,
4336 samples and 72 recorded migrations. No `test_diagnosys*` database remains.

## Explicit checkpoint recommendation

Review and checkpoint by path group; do not use a repository-wide add:

1. review the 11 new architecture/application modules as one coherent unit;
2. review Phase 6 hunks in `user/views.py` and `company/views.py`;
3. manually review only the intended adapter hunks in mixed-provenance
   `patient/views.py` and `exam/views.py` against the pre-change hashes;
4. review the seven new architecture/service test files and the one targeted
   `test_error_safety.py` ownership update;
5. review the 13 Phase 6 documents;
6. keep all other dirty-worktree paths under their Phase 4/5 provenance
   classifications.

### `DO_NOT_VERSION`

Do not checkpoint `.coverage`, `htmlcov/`, `.pytest_cache/`, any
`__pycache__/`, `*.pyc`, Phase virtual environments, `/tmp` evidence, database
dumps, test databases, `.DS_Store`, secrets, the legacy SQLite artifact, or
clinical media. Existing tracked/untracked provenance rules remain
authoritative.

`CHECKPOINT_MANIFEST_STATUS = PASS`
