# Phase 4 checkpoint manifest

No path was staged and no commit was created. The future checkpoint must use the
following path-level allowlist and manual review; `git add .` and `git add -A`
are explicitly prohibited.

## A. FILES_SAFE_TO_VERSION (154)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `company/templates/location/city/city.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/location/city/list_city.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/location/country/country.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/location/country/list_country.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/location/province/list_province.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/location/province/province.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/membership/list_membership.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/templates/membership/membership.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/urls.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/views.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `exam/urls.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `exam_core/asgi.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `exam_core/celery.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `user/templates/base.html` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `user/views.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `.env.example` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `company/authorization.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/adr/ADR-001-backend-technology.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/adr/ADR-002-frontend-technology.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/adr/ADR-003-database.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/adr/ADR-004-authentication.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/adr/ADR-005-architecture.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/adr/ADR-006-background-processing.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/00_EXECUTIVE_SUMMARY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/01_CURRENT_ARCHITECTURE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/02_FUNCTIONAL_MAP.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/03_CURRENT_DATA_MODEL.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/04_SECURITY_AUDIT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/05_TECHNICAL_DEBT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/06_TECHNOLOGY_COMPARISON.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/07_ASYNC_ANALYSIS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/08_TARGET_ARCHITECTURE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/09_MIGRATION_PLAN.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/10_DATABASE_MIGRATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/11_API_CONTRACT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/12_TEST_STRATEGY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/13_DEPLOYMENT_STRATEGY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/14_RISK_REGISTER.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/15_ROLLBACK_PLAN.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/16_FUTURE_GROWTH_STRATEGY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/17_FUNCTIONAL_MIGRATION_MATRIX.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/01_GIT_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/02_POSTGRESQL_SOURCE_OF_TRUTH.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/03_DEPENDENCY_RECONCILIATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/04_MIGRATION_STATE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/05_REPRODUCIBLE_ENVIRONMENT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/06_PHASE_1_RISK_AND_BLOCKERS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1/07_PHASE_2_HANDOFF.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/01_DATA_RECONCILIATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/02_MIGRATION_RECONCILIATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/03_SECRET_ROTATION_PLAN.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/04_BACKUP_AND_RESTORE_VALIDATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/05_LEGACY_RUNTIME.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/06_BASELINE_VALIDATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1b/07_PHASE_2_READINESS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/01_LEGACY_DELTA_FREEZE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/02_MIGRATION_FORWARD_REPRODUCIBILITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/03_SCHEMA_EQUIVALENCE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/04_UNTRACKED_MIGRATION_CLASSIFICATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/05_SECRET_REMEDIATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/06_POSTGRESQL_TEST_DATABASE_STRATEGY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-1c/07_PHASE_2_FINAL_READINESS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/01_TEST_INFRASTRUCTURE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/02_CHARACTERIZATION_RESULTS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/03_AUTH_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/04_COMPANY_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/05_PATIENT_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/06_EXAM_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/07_CAPTURE_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/08_PDF_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/09_WEBSOCKET_CHARACTERIZATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/10_SECURITY_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/11_COVERAGE_REPORT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/12_PHASE_3_READINESS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/MIGRATION_FILES_TO_VERSION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-2/SECURITY_ACCESS_MATRIX.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/00_PRE_CHANGE_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/01_AUTHORIZATION_MODEL.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/02_COMPANY_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/03_USER_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/04_PASSWORD_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/05_SECURITY_TEST_TRANSITIONS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/06_REGRESSION_RESULTS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3a/07_PHASE_3B_HANDOFF.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/00_PRE_CHANGE_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/01_RESOURCE_OWNERSHIP_MODEL.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/02_PATIENT_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/03_EXAM_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/04_SAMPLE_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/05_CAPTURE_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/06_PDF_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/07_SECURITY_TEST_TRANSITIONS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/08_SECURITY_ACCESS_MATRIX.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/09_REGRESSION_RESULTS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3b/10_PHASE_3C_HANDOFF.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/00_PRE_CHANGE_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/01_CSRF_SURFACE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/02_WEBSOCKET_SECURITY_MODEL.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/03_CLINICAL_MEDIA_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/04_GLOBAL_LISTS_AND_ROUTES.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/05_SECURITY_TEST_TRANSITIONS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/06_SECURITY_ACCESS_MATRIX.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/07_REGRESSION_RESULTS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3c/08_NEXT_PHASE_HANDOFF.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/00_PRE_CHANGE_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/01_SETTINGS_SECURITY_MODEL.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/02_CSP_READINESS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/03_DJANGO_DEPLOY_CHECK.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/04_SESSION_SECURITY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/05_DEPENDENCY_SECURITY_AUDIT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/06_GIT_SECRET_HISTORY_PLAN.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/07_RATE_LIMITING_PLAN.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/08_AUDIT_TRAIL_PLAN.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/09_PRODUCTION_SECURITY_CONFIGURATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/10_SECURITY_GATE_RESULTS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-3d/11_PHASE_4_HANDOFF.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/00_PRE_CHANGE_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/02_PROTECTED_MIGRATION_VERSIONING.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/03_DEPENDENCY_INVENTORY.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/04_CELERY_FINAL_AUDIT.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/05_DEPENDENCY_SECURITY_DELTA.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/06_SETTINGS_CONSOLIDATION.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/08_REPRODUCIBLE_PHASE4_BASELINE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/09_PHASE_5_READINESS.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `exam/media_views.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `exam_core/settings_baseline.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | environment/test safety |
| `exam_core/settings_production.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | environment/test safety |
| `exam_core/settings_test.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | environment/test safety |
| `patient/authorization.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `pytest.ini` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `requirements/baseline.lock.txt` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | reproducible runtime baseline |
| `requirements/phase4.lock.txt` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | reproducible runtime baseline |
| `requirements/runtime.txt` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | reproducible runtime baseline |
| `requirements/test.txt` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | reproducible runtime baseline |
| `scripts/security_gate.sh` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_auth.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_capture.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_company.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_exam.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_patient.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_pdf.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_startup.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/characterization/test_websocket.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/conftest.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_baseline/test_authorization.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_baseline/test_global_lists_and_routes.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_baseline/test_password_and_csrf.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_baseline/test_pdf_media.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_baseline/test_websocket_security.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_hardening/__init__.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_hardening/test_error_safety.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `tests/security_hardening/test_production_settings.py` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | environment/test safety |
| `docs/modernization/phase-4/01_REPOSITORY_CHANGE_PROVENANCE.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |
| `docs/modernization/phase-4/07_CHECKPOINT_MANIFEST.md` | completed audited modernization change | MODERNIZATION_ONLY | reviewed modernization/security baseline | none identified |

## B. PROTECTED_MIGRATIONS_TO_VERSION (9)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `exam/migrations/0003_typeexam_type_exam_url.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | 9/9 hash and fresh-migrate validation PASS | PRE_EXISTING_BEFORE_MODERNIZATION | schema integrity evidence | required migration graph node |

## C. MIXED_PROVENANCE_FILES_REQUIRING_REVIEW (13)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `company/templates/list_patient.html` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `exam/consumers.py` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `exam/templates/reports/reportExam01.html` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `exam/templates/stream/listExams.html` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `exam/templates/stream/streamExam.html` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `exam/views.py` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `exam_core/settings.py` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | environment/test safety |
| `exam_core/urls.py` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `patient/urls.py` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `patient/views.py` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `requirements.txt` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | reproducible runtime baseline |
| `user/templates/home.html` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |
| `.gitignore` | pre-existing diff plus later modernization edits; MANUAL_HUNK_REVIEW_REQUIRED | MIXED_PROVENANCE | may combine security remediation and prior user content | none identified |

## D. PRE_EXISTING_USER_CHANGES (3)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `celery.py` | existed before Phase 1; modernization does not claim ownership | PRE_EXISTING_BEFORE_MODERNIZATION | unknown user-owned impact; preserve | none identified |
| `patient/templates/list_patient.html` | existed before Phase 1; modernization does not claim ownership | PRE_EXISTING_BEFORE_MODERNIZATION | unknown user-owned impact; preserve | none identified |
| `static/favicon.ico` | existed before Phase 1; modernization does not claim ownership | PRE_EXISTING_BEFORE_MODERNIZATION | unknown user-owned impact; preserve | none identified |

## E. FILES_THAT_MUST_NOT_BE_VERSIONED (42)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `.DS_Store` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/forms.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/models.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/urls.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/views.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `db.sqlite3` | protected data artifact | LEGACY_DATA_ARTIFACT | sensitive legacy dataset; never stage | preserve until reconciliation |
| `exam/.DS_Store` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/consumers.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/forms.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/models.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/urls.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/views.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/templates/.DS_Store` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam_core/__pycache__/asgi.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam_core/__pycache__/settings.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | environment/test safety |
| `exam_core/__pycache__/urls.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `media/[REDACTED_CLINICAL_PATH_01]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_02]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_03]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_04]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_05]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_06]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_07]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_08]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_09]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_10]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_11]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_12]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_13]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_14]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_15]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_16]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_17]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_18]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_19]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_20]` | protected data artifact | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `patient/__pycache__/models.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `patient/__pycache__/urls.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `patient/__pycache__/views.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `user/__pycache__/forms.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `user/__pycache__/urls.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `user/__pycache__/views.cpython-311.pyc` | generated local artifact | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |

## F. LEGACY_ARTIFACTS_TO_PRESERVE_TEMPORARILY (21)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `db.sqlite3` | read-only reconciliation artifact | LEGACY_DATA_ARTIFACT | sensitive legacy dataset; never stage | preserve until reconciliation |
| `media/[REDACTED_CLINICAL_PATH_01]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_02]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_03]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_04]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_05]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_06]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_07]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_08]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_09]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_10]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_11]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_12]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_13]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_14]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_15]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_16]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_17]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_18]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_19]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |
| `media/[REDACTED_CLINICAL_PATH_20]` | preserved real clinical media | SENSITIVE_ARTIFACT | clinical confidentiality; never stage | preserve until media migration |

## G. FILES_SAFE_TO_DELETE LATER (22)

| Path | Reason | Provenance | Security impact | Migration impact |
| --- | --- | --- | --- | --- |
| `.DS_Store` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/forms.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/models.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/urls.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `company/__pycache__/views.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/.DS_Store` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/consumers.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/forms.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/models.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/urls.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/__pycache__/views.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam/templates/.DS_Store` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam_core/__pycache__/asgi.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam_core/__pycache__/settings.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | environment/test safety |
| `exam_core/__pycache__/urls.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `patient/__pycache__/models.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `patient/__pycache__/urls.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `patient/__pycache__/views.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `user/__pycache__/forms.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `user/__pycache__/urls.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `user/__pycache__/views.cpython-311.pyc` | tracked generated cache/OS metadata; delete only in controlled hygiene checkpoint | GENERATED_LOCAL_ONLY | none; binary/cache noise | none identified |
| `exam_core/settings_migration_probe.py` | obsolete untracked Phase 1C probe already removed in Phase 4 | MODERNIZATION_ONLY | superseded by guarded test settings | no longer required; fresh migration PASS |

## Checkpoint decision

- Files safe to version: 154 modernization-only paths plus 9 protected migrations.
- Mixed paths: 13; every one requires manual hunk review.
- Pre-existing non-migration user paths: 3; require explicit user approval.
- Must-not-stage generated/data paths: 42.
- `MANUAL_HUNK_REVIEW_REQUIRED = YES`.
- `COMMIT_CREATED = NO`.
