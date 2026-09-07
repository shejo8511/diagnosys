# Phase 4 repository change provenance

## Scope and counting

This manifest combines every tracked changed/deleted path with every physical
untracked file at the Phase 4 checkpoint. It includes this document and the
checkpoint manifest. Clinical media names are replaced one-for-one by stable
redacted labels, preserving status/count without reproducing patient identifiers.

| Provenance | Path count |
| --- | ---: |
| GENERATED_LOCAL_ONLY | 21 |
| LEGACY_DATA_ARTIFACT | 1 |
| MIXED_PROVENANCE | 13 |
| MODERNIZATION_ONLY | 154 |
| PRE_EXISTING_BEFORE_MODERNIZATION | 12 |
| SENSITIVE_ARTIFACT | 20 |
| **Total physical changed paths** | **221** |

A path is `MIXED_PROVENANCE` whenever it was already changed before Phase 1 and
later received modernization/security work. Those files are not owned wholesale
by modernization and require manual hunk review. The nine migrations existed
before Phase 1 but are separately proven `READY_TO_VERSION` by exact hash and
fresh-migrate evidence.

## Per-path classification

| Path | Status | Provenance | First known phase | Should be versioned | Should be ignored | Requires user review |
| --- | --- | --- | --- | --- | --- | --- |
| `.DS_Store` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `celery.py` | D | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | ONLY_WITH_USER_APPROVAL | NO | YES |
| `company/__pycache__/forms.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `company/__pycache__/models.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `company/__pycache__/urls.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `company/__pycache__/views.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `company/templates/list_patient.html` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `company/templates/location/city/city.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/location/city/list_city.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/location/country/country.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/location/country/list_country.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/location/province/list_province.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/location/province/province.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/membership/list_membership.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/templates/membership/membership.html` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/urls.py` | M | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `company/views.py` | M | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `db.sqlite3` | M | LEGACY_DATA_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `exam/.DS_Store` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/__pycache__/consumers.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/__pycache__/forms.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/__pycache__/models.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/__pycache__/urls.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/__pycache__/views.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/consumers.py` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `exam/templates/.DS_Store` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam/templates/reports/reportExam01.html` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `exam/templates/stream/listExams.html` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `exam/templates/stream/streamExam.html` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `exam/urls.py` | M | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `exam/views.py` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `exam_core/__pycache__/asgi.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam_core/__pycache__/settings.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam_core/__pycache__/urls.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `exam_core/asgi.py` | M | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `exam_core/celery.py` | D | MODERNIZATION_ONLY | PHASE_1_TO_4 | YES | NO | NO |
| `exam_core/settings.py` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `exam_core/urls.py` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `media/[REDACTED_CLINICAL_PATH_01]` | M | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_02]` | M | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_03]` | M | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_04]` | M | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_05]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_06]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_07]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_08]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_09]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_10]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_11]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_12]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_13]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_14]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_15]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_16]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_17]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_18]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_19]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `media/[REDACTED_CLINICAL_PATH_20]` | D | SENSITIVE_ARTIFACT | BEFORE_PHASE_1 | NO | YES | YES |
| `patient/__pycache__/models.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `patient/__pycache__/urls.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `patient/__pycache__/views.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `patient/templates/list_patient.html` | D | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | ONLY_WITH_USER_APPROVAL | NO | YES |
| `patient/urls.py` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `patient/views.py` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `requirements.txt` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `static/favicon.ico` | M | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | ONLY_WITH_USER_APPROVAL | NO | YES |
| `user/__pycache__/forms.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `user/__pycache__/urls.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `user/__pycache__/views.cpython-311.pyc` | M | GENERATED_LOCAL_ONLY | BEFORE_PHASE_1 | NO | YES | NO |
| `user/templates/base.html` | M | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `user/templates/home.html` | M | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `user/views.py` | M | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `.env.example` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `.gitignore` | ?? | MIXED_PROVENANCE | BEFORE_PHASE_1 | AFTER_MANUAL_HUNK_REVIEW | NO | YES |
| `company/authorization.py` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `docs/adr/ADR-001-backend-technology.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/adr/ADR-002-frontend-technology.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/adr/ADR-003-database.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/adr/ADR-004-authentication.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/adr/ADR-005-architecture.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/adr/ADR-006-background-processing.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/00_EXECUTIVE_SUMMARY.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/01_CURRENT_ARCHITECTURE.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/02_FUNCTIONAL_MAP.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/03_CURRENT_DATA_MODEL.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/04_SECURITY_AUDIT.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/05_TECHNICAL_DEBT.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/06_TECHNOLOGY_COMPARISON.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/07_ASYNC_ANALYSIS.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/08_TARGET_ARCHITECTURE.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/09_MIGRATION_PLAN.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/10_DATABASE_MIGRATION.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/11_API_CONTRACT.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/12_TEST_STRATEGY.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/13_DEPLOYMENT_STRATEGY.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/14_RISK_REGISTER.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/15_ROLLBACK_PLAN.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/16_FUTURE_GROWTH_STRATEGY.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/17_FUNCTIONAL_MIGRATION_MATRIX.md` | ?? | MODERNIZATION_ONLY | AUDIT | YES | NO | NO |
| `docs/modernization/phase-1/01_GIT_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1/02_POSTGRESQL_SOURCE_OF_TRUTH.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1/03_DEPENDENCY_RECONCILIATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1/04_MIGRATION_STATE.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1/05_REPRODUCIBLE_ENVIRONMENT.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1/06_PHASE_1_RISK_AND_BLOCKERS.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1/07_PHASE_2_HANDOFF.md` | ?? | MODERNIZATION_ONLY | PHASE_1 | YES | NO | NO |
| `docs/modernization/phase-1b/01_DATA_RECONCILIATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1b/02_MIGRATION_RECONCILIATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1b/03_SECRET_ROTATION_PLAN.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1b/04_BACKUP_AND_RESTORE_VALIDATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1b/05_LEGACY_RUNTIME.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1b/06_BASELINE_VALIDATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1b/07_PHASE_2_READINESS.md` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `docs/modernization/phase-1c/01_LEGACY_DELTA_FREEZE.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-1c/02_MIGRATION_FORWARD_REPRODUCIBILITY.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-1c/03_SCHEMA_EQUIVALENCE.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-1c/04_UNTRACKED_MIGRATION_CLASSIFICATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-1c/05_SECRET_REMEDIATION.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-1c/06_POSTGRESQL_TEST_DATABASE_STRATEGY.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-1c/07_PHASE_2_FINAL_READINESS.md` | ?? | MODERNIZATION_ONLY | PHASE_1C | YES | NO | NO |
| `docs/modernization/phase-2/01_TEST_INFRASTRUCTURE.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/02_CHARACTERIZATION_RESULTS.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/03_AUTH_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/04_COMPANY_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/05_PATIENT_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/06_EXAM_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/07_CAPTURE_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/08_PDF_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/09_WEBSOCKET_CHARACTERIZATION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/10_SECURITY_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/11_COVERAGE_REPORT.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/12_PHASE_3_READINESS.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/MIGRATION_FILES_TO_VERSION.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-2/SECURITY_ACCESS_MATRIX.md` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `docs/modernization/phase-3a/00_PRE_CHANGE_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/01_AUTHORIZATION_MODEL.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/02_COMPANY_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/03_USER_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/04_PASSWORD_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/05_SECURITY_TEST_TRANSITIONS.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/06_REGRESSION_RESULTS.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3a/07_PHASE_3B_HANDOFF.md` | ?? | MODERNIZATION_ONLY | PHASE_3A | YES | NO | NO |
| `docs/modernization/phase-3b/00_PRE_CHANGE_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/01_RESOURCE_OWNERSHIP_MODEL.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/02_PATIENT_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/03_EXAM_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/04_SAMPLE_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/05_CAPTURE_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/06_PDF_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/07_SECURITY_TEST_TRANSITIONS.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/08_SECURITY_ACCESS_MATRIX.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/09_REGRESSION_RESULTS.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3b/10_PHASE_3C_HANDOFF.md` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `docs/modernization/phase-3c/00_PRE_CHANGE_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/01_CSRF_SURFACE.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/02_WEBSOCKET_SECURITY_MODEL.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/03_CLINICAL_MEDIA_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/04_GLOBAL_LISTS_AND_ROUTES.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/05_SECURITY_TEST_TRANSITIONS.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/06_SECURITY_ACCESS_MATRIX.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/07_REGRESSION_RESULTS.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3c/08_NEXT_PHASE_HANDOFF.md` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `docs/modernization/phase-3d/00_PRE_CHANGE_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/01_SETTINGS_SECURITY_MODEL.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/02_CSP_READINESS.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/03_DJANGO_DEPLOY_CHECK.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/04_SESSION_SECURITY.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/05_DEPENDENCY_SECURITY_AUDIT.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/06_GIT_SECRET_HISTORY_PLAN.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/07_RATE_LIMITING_PLAN.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/08_AUDIT_TRAIL_PLAN.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/09_PRODUCTION_SECURITY_CONFIGURATION.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/10_SECURITY_GATE_RESULTS.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-3d/11_PHASE_4_HANDOFF.md` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-4/00_PRE_CHANGE_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/02_PROTECTED_MIGRATION_VERSIONING.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/03_DEPENDENCY_INVENTORY.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/04_CELERY_FINAL_AUDIT.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/05_DEPENDENCY_SECURITY_DELTA.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/06_SETTINGS_CONSOLIDATION.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/08_REPRODUCIBLE_PHASE4_BASELINE.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/09_PHASE_5_READINESS.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `exam/media_views.py` | ?? | MODERNIZATION_ONLY | PHASE_3C | YES | NO | NO |
| `exam/migrations/0003_typeexam_type_exam_url.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `exam_core/settings_baseline.py` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `exam_core/settings_production.py` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `exam_core/settings_test.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `patient/authorization.py` | ?? | MODERNIZATION_ONLY | PHASE_3B | YES | NO | NO |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | ?? | PRE_EXISTING_BEFORE_MODERNIZATION | BEFORE_PHASE_1 | YES | NO | NO |
| `pytest.ini` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `requirements/baseline.lock.txt` | ?? | MODERNIZATION_ONLY | PHASE_1B | YES | NO | NO |
| `requirements/phase4.lock.txt` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `requirements/runtime.txt` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `requirements/test.txt` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `scripts/security_gate.sh` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `tests/characterization/test_auth.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_capture.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_company.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_exam.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_patient.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_pdf.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_startup.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/characterization/test_websocket.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/conftest.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/security_baseline/test_authorization.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/security_baseline/test_global_lists_and_routes.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/security_baseline/test_password_and_csrf.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/security_baseline/test_pdf_media.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/security_baseline/test_websocket_security.py` | ?? | MODERNIZATION_ONLY | PHASE_2 | YES | NO | NO |
| `tests/security_hardening/__init__.py` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `tests/security_hardening/test_error_safety.py` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `tests/security_hardening/test_production_settings.py` | ?? | MODERNIZATION_ONLY | PHASE_3D | YES | NO | NO |
| `docs/modernization/phase-4/01_REPOSITORY_CHANGE_PROVENANCE.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |
| `docs/modernization/phase-4/07_CHECKPOINT_MANIFEST.md` | ?? | MODERNIZATION_ONLY | PHASE_4 | YES | NO | NO |

## Interpretation

- `GENERATED_LOCAL_ONLY` bytecode/OS metadata must not be staged; later cleanup
  may remove tracked copies only under an explicit checkpoint.
- `SENSITIVE_ARTIFACT` media and `LEGACY_DATA_ARTIFACT` SQLite stay preserved
  and unstaged until their approved migration/history procedures.
- `PRE_EXISTING_BEFORE_MODERNIZATION` non-migration user changes require owner
  approval. The migrations are the documented exception because their content,
  graph and hashes have independent evidence.
- `MODERNIZATION_ONLY` files are eligible for the explicit checkpoint allowlist.
- No `UNKNOWN` path remains, but mixed files still require hunk-level ownership
  review rather than blanket staging.
