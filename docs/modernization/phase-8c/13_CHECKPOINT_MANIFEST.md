# Phase 8C checkpoint manifest

Captured on 2026-08-30 after all definitive gates. No staging, commit, push,
reset, restore, checkout, stash, clean, merge, rebase, package installation,
forced audit fix, or production-data mutation was performed.

## Checkpoint identity

| Field | Result |
| --- | --- |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Phase 8C status | `PASS` |
| Phase 8C paths | 29: 14 frontend, 15 documentation/map |
| Versionable frontend files after slice | 63 |
| Phase 8C documents | 14 |
| Default porcelain entries | 107: 53 modified, 19 deleted, 35 untracked |
| Staged paths | 0 |
| Model/schema changes / migrations | 0 / 0 |
| New frontend/backend dependencies | 0 / 0 |

`frontend/` and `docs/` were already untracked parent entries, so the default
worktree summary remains identical to Gate 0. Unrelated dirty-worktree content
is user-owned and preserved.

## `PATIENT_CREATE_FEATURE` (3)

- `frontend/src/features/patients/PatientCreatePage.tsx`
- `frontend/src/features/patients/PatientListPage.tsx`
- `frontend/src/features/patients/types.ts`

## `ROUTING` (1)

- `frontend/src/app/router.tsx`

## `API_CLIENT_USAGE` (1)

- `frontend/src/features/patients/api.ts`

The existing `frontend/src/api/client.ts` and `frontend/src/api/csrf.ts` remain
byte-identical; the Patient adapter consumes them without raw fetch.

## `QUERY_MUTATION` (2)

- `frontend/src/features/patients/hooks.ts`
- `frontend/src/app/queryClient.ts`

## `TEST` (6)

- `frontend/src/features/patients/api.test.ts`
- `frontend/src/features/patients/hooks.test.tsx`
- `frontend/src/features/patients/PatientCreatePage.test.tsx`
- `frontend/src/features/patients/PatientListPage.test.tsx`
- `frontend/src/app/router.test.tsx`
- `frontend/src/test/architecture.test.ts`

## `STYLE` (1)

- `frontend/src/styles/global.css`

The frontend categories total 14 Phase 8C-touched paths.

## `DOCS` (15)

- `docs/modernization/phase-8/04_FRONTEND_STRANGLER_MAP.md`
- `docs/modernization/phase-8c/00_PRE_CHANGE_BASELINE.md`
- `docs/modernization/phase-8c/01_PATIENT_CREATE_API_CONTRACT.md`
- `docs/modernization/phase-8c/02_LEGACY_PATIENT_CREATE_PARITY.md`
- `docs/modernization/phase-8c/03_CLINICAL_WRITE_FAILURE_MODEL.md`
- `docs/modernization/phase-8c/04_AUDIT_EVENT_REQUIREMENT.md`
- `docs/modernization/phase-8c/05_PATIENT_CREATE_ARCHITECTURE.md`
- `docs/modernization/phase-8c/06_PATIENT_CREATE_MIGRATION.md`
- `docs/modernization/phase-8c/07_CSRF_WRITE_VALIDATION.md`
- `docs/modernization/phase-8c/08_DUPLICATE_SUBMISSION_STRATEGY.md`
- `docs/modernization/phase-8c/09_FRONTEND_TEST_RESULTS.md`
- `docs/modernization/phase-8c/10_BUILD_AND_SECURITY_RESULTS.md`
- `docs/modernization/phase-8c/11_STRANGLER_STATUS.md`
- `docs/modernization/phase-8c/12_PHASE_8D_HANDOFF.md`
- `docs/modernization/phase-8c/13_CHECKPOINT_MANIFEST.md`

## `BACKEND_UNCHANGED`

Pre/post SHA-256 matches exactly for Patient serializers, views, service,
selectors, models and API tests. Package metadata/lock, central API/CSRF
clients, production PostgreSQL data/schema, SQLite, 487 media files and all
nine protected migrations also match their Gate 0 fingerprints.

Backend source changes attributable to Phase 8C are zero. Django routes,
templates/forms, settings, dependencies, Channels/Daphne/ASGI/consumers,
Celery/Redis posture and migration graph are unchanged.

## `MIXED_PROVENANCE`

The Phase 8 map and ten existing frontend files carry small Phase 8C hunks as
classified above. Review those hunks instead of treating whole files as new
Phase 8C provenance. Wider dirty-worktree paths are not part of this manifest.

## Definitive validation

| Gate | Result |
| --- | --- |
| Frontend typecheck / lint / tests / build | PASS / PASS / 62 PASS / PASS |
| npm audit Critical / High / total | 0 / 0 / 0 |
| Backend independent full suite | 232 PASS |
| Backend security gate | PASS: 52 + 88 + 13 + 232 |
| directed CSRF/reuse/tenant tests | 3 PASS |
| migration drift / protected files | none / 9 of 9 match |
| PostgreSQL / SQLite / real-media writes | 0 / 0 / 0 |

## `DO_NOT_VERSION`

- `frontend/node_modules/`, `frontend/dist/`, coverage and Vite caches;
- task-owned Node under `/tmp/diagnosys-phase8-node.dqeqQ9`;
- Python bytecode/caches, `.coverage`, local test databases/dumps;
- secrets, `db.sqlite3`, `.DS_Store`, clinical media and generated PDFs;
- unrelated dirty-worktree paths not explicitly classified above.

Do not use `git add .`. Review feature, API/mutation, route, tests, style,
strangler map and Phase 8C docs as separate checkpoint groups.

`CHECKPOINT_MANIFEST_STATUS = PASS`
