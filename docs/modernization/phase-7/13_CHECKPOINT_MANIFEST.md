# Phase 7 checkpoint manifest

Captured on 2026-08-30 after all definitive gates. No staging, commit, push,
reset, restore, checkout, stash, clean, merge or rebase was performed.

## Checkpoint identity

| Field | Result |
| --- | --- |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Phase 7 status | `PASS` |
| Phase 7 paths | 50 (44 created, 6 modified) |
| Staged paths | 0 |
| Model/schema changes / migrations | 0 / 0 |
| New runtime dependencies | 0 |

The final shared worktree has 106 porcelain entries: 53 modified, 19 deleted
and 34 untracked entries, with no staged path. The difference from Gate 0 is
the expected Phase 7 source/test directories; the rest retains its prior
provenance.

## `API_FOUNDATION` (4 created)

- `diagnosys_api/__init__.py`
- `diagnosys_api/exceptions.py`
- `diagnosys_api/pagination.py`
- `diagnosys_api/urls.py`

## `DOMAIN_API_ADAPTER` + `API_SERIALIZER` (16 created)

- `company/api/__init__.py`
- `company/api/serializers.py`
- `company/api/views.py`
- `company/api/urls.py`
- `user/api/__init__.py`
- `user/api/serializers.py`
- `user/api/views.py`
- `user/api/urls.py`
- `patient/api/__init__.py`
- `patient/api/serializers.py`
- `patient/api/views.py`
- `patient/api/urls.py`
- `exam/api/__init__.py`
- `exam/api/serializers.py`
- `exam/api/views.py`
- `exam/api/urls.py`

## `API_TEST` (10 created)

- `tests/api/__init__.py`
- `tests/api/helpers.py`
- `tests/api/test_api_foundation.py`
- `tests/api/test_api_authentication.py`
- `tests/api/test_company_api.py`
- `tests/api/test_patient_api.py`
- `tests/api/test_exam_api.py`
- `tests/api/test_capture_api.py`
- `tests/api/test_reporting_api.py`
- `tests/api/test_api_pagination_errors.py`

## `ARCHITECTURE_TEST`, selectors, `SETTINGS` and compatibility (6 modified)

- `tests/architecture/test_module_boundaries.py` — five API boundary tests;
- `company/selectors.py` — coherent location selector for the Company adapter;
- `patient/selectors.py` — consumed authorized Patient list/detail selectors;
- `exam_core/settings.py` — explicit DRF policy;
- `exam_core/urls.py` — sole `/api/v1/` namespace;
- `user/views.py` — explicit legacy login permission/parser compatibility only.

Pre/post Phase 7 hashes for the modified paths are recorded in Gate 0 and the
final evidence; no whole-file rewrite is attributed to Phase 7.

## `DOCS` (14 created)

- `docs/modernization/phase-7/00_PRE_CHANGE_BASELINE.md`
- `docs/modernization/phase-7/01_DRF_BASELINE.md`
- `docs/modernization/phase-7/02_API_V1_CONTRACT.md`
- `docs/modernization/phase-7/03_API_AUTHENTICATION_DECISION.md`
- `docs/modernization/phase-7/04_API_DATA_EXPOSURE_MATRIX.md`
- `docs/modernization/phase-7/05_PATIENT_API_GAP.md`
- `docs/modernization/phase-7/06_API_SECURITY_MATRIX.md`
- `docs/modernization/phase-7/07_FRONTEND_API_READINESS.md`
- `docs/modernization/phase-7/08_MOBILE_API_EVOLUTION.md`
- `docs/modernization/phase-7/09_API_SERVICE_REUSE_AUDIT.md`
- `docs/modernization/phase-7/10_API_TEST_RESULTS.md`
- `docs/modernization/phase-7/11_API_ENDPOINT_CATALOG.md`
- `docs/modernization/phase-7/12_PHASE_8_HANDOFF.md`
- `docs/modernization/phase-7/13_CHECKPOINT_MANIFEST.md`

## `MIXED_PROVENANCE`

The prior 13-path mixed-provenance list remains authoritative. Phase 7 changed
only these two paths from it:

- `exam_core/settings.py`
- `exam_core/urls.py`

Both remain `MANUAL_HUNK_REVIEW_REQUIRED`. The Phase 7 additions are narrowly
the `REST_FRAMEWORK` block and `/api/v1/` include. `user/views.py` is an
adapter changed in prior modernization but is not one of the 13 mixed paths;
its Phase 7 hunk is only explicit compatibility for its characterized legacy
DRF endpoint.

## Definitive validation

| Gate | Result |
| --- | --- |
| Python / Django / DRF / PostgreSQL | 3.13.15 / 5.2.17 / 3.18.0 / 17.5 |
| Characterization / security / hardening | 52 / 88 / 13 passed |
| Architecture / services / API | 14 / 19 / 46 passed |
| Full suite / coverage suite | 232 / 232 passed |
| Coverage | 82.70% total; 95.58% API modules |
| Security gate | PASS |
| `pip check` / exact 57-line lock | PASS / PASS |
| dependency audit | 0 Critical, 0 High, no known vulnerabilities |
| Django check / migration drift | PASS / no changes |
| fresh PostgreSQL migration | 70 graph rows, PASS; disposable DB removed |
| protected migrations | 9/9 SHA-256 match |
| circular/API architecture checks | PASS |

The deployment check retains exactly the accepted external-policy warnings
`security.W005` and `security.W021`; no new production warning was introduced.

## Data/file invariants

| Artifact | Pre Phase 7 | Final | Result |
| --- | --- | --- | --- |
| PostgreSQL data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | same | zero writes |
| PostgreSQL schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | same | zero writes |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | same | zero writes |
| media / file count | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 | same / 487 | zero real-media writes |

Production aggregates remain 8 users, 8 companies, 39 patients, 163 exams,
4336 samples and 72 recorded migrations. No `test_diagnosys*` database remains.
Requirement and lock hashes remain unchanged from Phase 6.

## Explicit path-oriented checkpoint recommendation

Do not use `git add .`. Review/checkpoint in this order:

1. the four `diagnosys_api` foundation files;
2. each four-file domain API package independently;
3. Company/Patient selector hunks and the six meaningful write-service call
   sites in API views;
4. the 10 API test files and architecture-test extension;
5. manually review the DRF/settings and URL hunks in the two mixed paths;
6. review the small legacy-login compatibility hunk in `user/views.py`;
7. review the 14 Phase 7 documents;
8. leave all other dirty paths under Phase 4–6 classifications.

## `DO_NOT_VERSION`

Do not checkpoint `.coverage`, `htmlcov/`, `.pytest_cache/`, any
`__pycache__/`, `*.pyc`, the obsolete generated `api/__pycache__/`, Phase
virtual environments, `/tmp` evidence, database dumps/test DBs, `.DS_Store`,
secrets, `db.sqlite3` or clinical media.

`CHECKPOINT_MANIFEST_STATUS = PASS`
