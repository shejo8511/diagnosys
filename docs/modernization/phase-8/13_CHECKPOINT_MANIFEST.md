# Phase 8 checkpoint manifest

Captured on 2026-08-30 after all definitive gates. No staging, commit, push,
reset, restore, checkout, stash, clean, merge, rebase, or forced dependency
fix was performed.

## Checkpoint identity

| Field | Result |
| --- | --- |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Phase 8 status | `PASS` |
| Phase 8 paths/hunks | 64 (63 created files, 1 pre-existing `.gitignore` path changed) |
| Frontend versionable files | 49 |
| Phase 8 documents | 14 |
| Staged paths | 0 |
| Model/schema changes / migrations | 0 / 0 |
| New backend runtime dependencies | 0 |

The shared worktree has 107 porcelain entries: 53 modified, 19 deleted, and
35 untracked, with no staged path. Gate 0 had 106 entries; the sole new
porcelain entry is the versionable `frontend/` tree. `docs/` and `.gitignore`
were already represented as untracked parent/path entries before Phase 8.

## `FRONTEND_CONFIG` (11)

- `frontend/.nvmrc`
- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/vite.config.ts`
- `frontend/tsconfig.json`
- `frontend/tsconfig.app.json`
- `frontend/tsconfig.node.json`
- `frontend/eslint.config.js`
- `frontend/index.html`
- `frontend/README.md`
- `frontend/src/shared/config/routes.ts`

## `FRONTEND_FOUNDATION` (8)

- `frontend/src/main.tsx`
- `frontend/src/app/AppShell.tsx`
- `frontend/src/app/ErrorBoundary.tsx`
- `frontend/src/app/HomePage.tsx`
- `frontend/src/app/RouteErrorPage.tsx`
- `frontend/src/app/queryClient.ts`
- `frontend/src/app/router.tsx`
- `frontend/src/styles/global.css`

## `FRONTEND_API` (2)

- `frontend/src/api/client.ts`
- `frontend/src/api/csrf.ts`

## `FRONTEND_FEATURE` (16)

- `frontend/src/features/session/api.ts`
- `frontend/src/features/session/context.ts`
- `frontend/src/features/session/hooks.ts`
- `frontend/src/features/session/types.ts`
- `frontend/src/features/session/SessionGate.tsx`
- `frontend/src/features/company/api.ts`
- `frontend/src/features/company/context.ts`
- `frontend/src/features/company/hooks.ts`
- `frontend/src/features/company/types.ts`
- `frontend/src/features/company/CompanyGate.tsx`
- `frontend/src/features/patients/api.ts`
- `frontend/src/features/patients/hooks.ts`
- `frontend/src/features/patients/types.ts`
- `frontend/src/features/patients/PatientListPage.tsx`
- `frontend/src/features/patients/PatientDetailPage.tsx`
- `frontend/src/shared/observability/clientErrorReporter.ts`

## `FRONTEND_TEST` (12)

- `frontend/src/api/client.test.ts`
- `frontend/src/api/csrf.test.ts`
- `frontend/src/app/queryClient.test.ts`
- `frontend/src/app/router.test.tsx`
- `frontend/src/features/session/SessionGate.test.tsx`
- `frontend/src/features/company/CompanyGate.test.tsx`
- `frontend/src/features/patients/PatientListPage.test.tsx`
- `frontend/src/features/patients/PatientDetailPage.test.tsx`
- `frontend/src/test/architecture.test.ts`
- `frontend/src/test/fixtures.ts`
- `frontend/src/test/render.tsx`
- `frontend/src/test/setup.ts`

The four category counts above total 49 versionable frontend files.

## `DOCS` (14)

- `docs/modernization/phase-8/00_PRE_CHANGE_BASELINE.md`
- `docs/modernization/phase-8/01_FRONTEND_COMPATIBILITY_MATRIX.md`
- `docs/modernization/phase-8/02_FRONTEND_DEPENDENCY_INVENTORY.md`
- `docs/modernization/phase-8/03_FRONTEND_SECURITY_MODEL.md`
- `docs/modernization/phase-8/04_FRONTEND_STRANGLER_MAP.md`
- `docs/modernization/phase-8/05_FRONTEND_ARCHITECTURE.md`
- `docs/modernization/phase-8/06_API_CLIENT_CONTRACT.md`
- `docs/modernization/phase-8/07_SESSION_CSRF_INTEGRATION.md`
- `docs/modernization/phase-8/08_PATIENT_BROWSER_MIGRATION.md`
- `docs/modernization/phase-8/09_FRONTEND_TEST_RESULTS.md`
- `docs/modernization/phase-8/10_BUILD_AND_SECURITY_RESULTS.md`
- `docs/modernization/phase-8/11_LEGACY_COEXISTENCE.md`
- `docs/modernization/phase-8/12_PHASE_8B_HANDOFF.md`
- `docs/modernization/phase-8/13_CHECKPOINT_MANIFEST.md`

## `MIXED_PROVENANCE`

`.gitignore` existed untracked before Phase 8. Only the explicit five
frontend artifact patterns at its end are Phase 8 content. Review that hunk
manually; do not treat the entire pre-existing file as Phase 8 provenance.

## `BACKEND_UNCHANGED`

Pre/post hashes match for `exam_core/settings.py`, `exam_core/urls.py`, the
API foundation/error handler, User/Company/Patient API adapters, Patient
serializer, Python requirement entrypoint/runtime list, SQLite, production
PostgreSQL data/schema, real media, and all nine protected migrations. Django
source paths changed by Phase 8: zero.

## Definitive validation

| Gate | Result |
| --- | --- |
| Node / npm | 24.20.0 / 11.19.0 |
| React / DOM / Router / Query | 19.2.8 / 19.2.8 / 8.3.1 / 5.102.8 |
| TypeScript / Vite | 6.0.3 / 8.2.2 |
| Frontend typecheck / lint / test / build | PASS / PASS / 31 PASS / PASS |
| npm audit Critical / High / total | 0 / 0 / 0 |
| Backend full / security gate | 232 PASS / PASS |
| Backend coverage | 82.70%; API modules 95.58% |
| Migration drift / protected files | none / 9 of 9 match |
| PostgreSQL / SQLite / media writes | 0 / 0 / 0 |

## `DO_NOT_VERSION`

- `frontend/node_modules/`
- `frontend/dist/`
- `frontend/coverage/`
- `frontend/.vite/`
- `frontend/.env*`
- `.coverage`, Python caches, test caches, local database dumps/test DBs;
- the task-owned Node distribution under `/tmp/diagnosys-phase8-node.dqeqQ9`;
- secrets, `db.sqlite3`, `.DS_Store`, and clinical media.

Do not use `git add .`. Review configuration/lock, central client, each feature,
tests, the `.gitignore` hunk, and documents as separate checkpoint groups.

`CHECKPOINT_MANIFEST_STATUS = PASS`
