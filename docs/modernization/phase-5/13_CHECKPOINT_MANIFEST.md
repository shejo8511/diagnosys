# Phase 5 checkpoint manifest

This manifest classifies Phase 5 work without staging or committing it. It does
not supersede the path-by-path Phase 4 provenance manifest and does not claim
pre-existing user changes as upgrade work.

## Repository checkpoint

| Field | Final checkpoint |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Porcelain status entries | 94 |
| Tracked diff paths | 72 |
| Untracked physical files after this manifest | 164 |
| Staged paths | 0 |
| Commit/push performed | NO / NO |
| Reset/restore/checkout/stash/clean/merge/rebase performed | NO |

The dirty worktree predates Phase 5. Its user work, legacy artifacts,
modernization work from prior phases, generated files, and clinical-media
status remain intentionally untouched.

## A. FILES_CHANGED_FOR_UPGRADE

| Path | Phase 5 purpose | Provenance | Safe to version? |
| --- | --- | --- | --- |
| `requirements/runtime.txt` | exact direct Python 3.13/Django 5.2 runtime set | MODERNIZATION_ONLY; existed untracked from Phase 4 and changed in Phase 5 | YES |
| `requirements/test.txt` | exact test tool entrypoint | MODERNIZATION_ONLY; existed untracked from Phase 4 and changed in Phase 5 | YES |
| `requirements/phase5.lock.txt` | complete 57-package resolved environment | PHASE_5_ONLY | YES |
| `tests/characterization/test_pdf.py` | synthetic page/text/image PDF compatibility contract | MULTI_PHASE_MODERNIZATION; existing untracked test file with one Phase 5 test addition | YES; review the Phase 5 hunk if splitting commits by phase |

## B. FILES_CHANGED_FOR_COMPATIBILITY

NONE. No application source, settings, templates, consumers, views, models,
forms, URLs, or migration file was modified by Phase 5.

## C. REQUIREMENT_FILES

| Path | Final state | SHA-256 | Disposition |
| --- | --- | --- | --- |
| `requirements.txt` | runtime entrypoint; unchanged during Phase 5 | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` | retain Phase 4 mixed-provenance/manual-review classification |
| `requirements/runtime.txt` | 10 direct runtime pins and Phase 5 constraint | `5168ad6009a793e1e05cf2df8ce925db0c9c12153e9379a74a4281b8338b7de1` | safe modernization file |
| `requirements/test.txt` | runtime plus 3 direct test pins | `71e14cd63b7c85ee6b28f1b4ad9abe27cb420b5b8b61592a27a7daead82ec28e` | safe modernization file |
| `requirements/phase5.lock.txt` | 57 exact pins | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` | safe Phase 5 file |
| `requirements/baseline.lock.txt` | historical | unchanged | preserve; not Phase 5 |
| `requirements/phase4.lock.txt` | historical | unchanged | preserve; not Phase 5 |

## D. TEST_CHANGES

| Path | SHA-256 | Security expectation weakened? | Result |
| --- | --- | --- | --- |
| `tests/characterization/test_pdf.py` | `bc49c559778bf2e8b812bae83161a19d1337e9427b8bd56b48b49f756e833b67` | NO | legacy stack PASS; final stack PASS |

No security-baseline or security-hardening test was edited in Phase 5.

## E. DOCS

All 14 paths are `MODERNIZATION_ONLY`, safe to version, and currently part of
the untracked `docs/` worktree established by prior phases:

1. `docs/modernization/phase-5/00_PRE_UPGRADE_BASELINE.md`
2. `docs/modernization/phase-5/01_COMPATIBILITY_MATRIX.md`
3. `docs/modernization/phase-5/02_DEPRECATION_BASELINE.md`
4. `docs/modernization/phase-5/03_CHANNELS_DAPHNE_UPGRADE.md`
5. `docs/modernization/phase-5/04_PDF_RUNTIME_UPGRADE.md`
6. `docs/modernization/phase-5/05_DJANGO_52_UPGRADE.md`
7. `docs/modernization/phase-5/06_DEPENDENCY_SECURITY_DELTA.md`
8. `docs/modernization/phase-5/07_RUNTIME_VERSION_DIFF.md`
9. `docs/modernization/phase-5/08_COMPATIBILITY_CHANGES.md`
10. `docs/modernization/phase-5/09_PYTHON_313_UPGRADE.md`
11. `docs/modernization/phase-5/10_FINAL_REPRODUCIBLE_ENVIRONMENT.md`
12. `docs/modernization/phase-5/11_REGRESSION_RESULTS.md`
13. `docs/modernization/phase-5/12_PHASE_6_HANDOFF.md`
14. `docs/modernization/phase-5/13_CHECKPOINT_MANIFEST.md`

## F. MIXED_PROVENANCE

These 13 Phase 4 paths still require manual hunk review. Phase 5 did not edit
them and does not change their provenance:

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

Do not bulk-stage these paths as “Phase 5”. Use the Phase 4 manifest for their
line-level provenance and preserve user-authored hunks.

## G. PROTECTED_MIGRATIONS_TO_VERSION

The nine previously classified migration files are present, have the exact
Phase 4 hashes, apply from an empty PostgreSQL database, and remain
`READY_TO_VERSION`. They were not generated or modified in Phase 5:

- `company/migrations/0027_company_custom_signature_text_and_more.py`
- `exam/migrations/0003_typeexam_type_exam_url.py`
- `exam/migrations/0004_alter_typeexam_type_exam_url.py`
- `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py`
- `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py`
- `patient/migrations/0018_alter_examsample_url_folder_sample.py`
- `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py`
- `patient/migrations/0020_alter_examsample_sample_url_and_more.py`
- `patient/migrations/0021_patientexam_additional_procedures_and_more.py`

## H. DO_NOT_VERSION

Do not stage or commit:

- `.venv/`, `.venv-phase4/`, `.venv-phase5*/`, or
  `.venv-phase5-audit/`;
- `.coverage`, `htmlcov/`, `.pytest_cache/`, `__pycache__/`, `*.pyc`, or
  `.DS_Store`;
- real `media/` clinical content or its pre-existing deletion/status entries;
- `db.sqlite3` as an upgrade artifact (preserve it read-only under the legacy
  reconciliation policy);
- local `.env`, credentials, private keys, tokens, dumps, or test secrets;
- external backup archives under `/Users/shejo8511/DiagnoSys-Backups/`;
- disposable PostgreSQL databases or temporary test media.

The Phase 5 virtual environments and coverage artifact are confirmed ignored
by `.gitignore`; their presence is verification evidence, not repository
content.

## Phase 5 versioning set

- Phase 5 safe paths: **18** (3 requirement files, 1 test path, 14 documents).
- Phase 5 application compatibility paths: **0**.
- Phase 5 migration changes: **0**.
- Protected prior migration paths ready to version: **9**, separately
  classified.
- Mixed-provenance paths: **13**, manual review mandatory.

No automatic Git action is authorized by this manifest.

`CHECKPOINT_MANIFEST_STATUS = PASS`
