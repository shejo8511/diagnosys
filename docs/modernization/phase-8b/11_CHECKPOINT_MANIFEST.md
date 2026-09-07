# Phase 8B checkpoint manifest

Captured on 2026-08-30 after all definitive gates. No staging, commit, push,
reset, restore, checkout, stash, clean, merge, rebase, dependency installation,
or forced audit fix was performed.

## Checkpoint identity

| Field | Result |
| --- | --- |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Phase 8B status | `PASS` |
| Phase 8B paths | 31: 18 frontend, 13 documentation/map |
| Versionable frontend files after slice | 59 |
| Phase 8B documents | 12 |
| Default porcelain entries | 107: 53 modified, 19 deleted, 35 untracked |
| Staged paths | 0 |
| Model/schema changes / migrations | 0 / 0 |
| New dependencies | 0 |

The default worktree summary is identical to Gate 0 because `frontend/` and
`docs/` were already untracked parent entries. The existing dirty worktree and
unrelated user changes were preserved.

## `FRONTEND_EXAM_FEATURE` (5)

- `frontend/src/features/exams/api.ts`
- `frontend/src/features/exams/hooks.ts`
- `frontend/src/features/exams/types.ts`
- `frontend/src/features/exams/ExamListPage.tsx`
- `frontend/src/features/exams/ExamDetailPage.tsx`

## `FRONTEND_SHARED_COMPONENT` (5)

- `frontend/src/shared/components/Pagination.tsx`
- `frontend/src/shared/format/date.ts`
- `frontend/src/features/patients/PatientListPage.tsx`
- `frontend/src/features/patients/PatientDetailPage.tsx`
- `frontend/src/styles/global.css`

The two Patient files only adopt the shared pagination/date utilities. Styles
add presentation/focus rules for the new feature without a framework change.

## `FRONTEND_TEST` (6)

- `frontend/src/features/exams/api.test.ts`
- `frontend/src/features/exams/ExamListPage.test.tsx`
- `frontend/src/features/exams/ExamDetailPage.test.tsx`
- `frontend/src/test/fixtures.ts`
- `frontend/src/test/architecture.test.ts`
- `frontend/src/app/router.test.tsx`

## `FRONTEND_ROUTING` (1)

- `frontend/src/app/router.tsx`

## `FRONTEND_NAVIGATION` (1)

- `frontend/src/app/AppShell.tsx`

The five frontend categories total 18 Phase 8B-touched paths.

## `DOCS` (13)

- `docs/modernization/phase-8/04_FRONTEND_STRANGLER_MAP.md`
- `docs/modernization/phase-8b/00_PRE_CHANGE_BASELINE.md`
- `docs/modernization/phase-8b/01_EXAM_API_CONTRACT.md`
- `docs/modernization/phase-8b/02_EXAM_BROWSER_ARCHITECTURE.md`
- `docs/modernization/phase-8b/03_EXAM_LIST_MIGRATION.md`
- `docs/modernization/phase-8b/04_EXAM_DETAIL_MIGRATION.md`
- `docs/modernization/phase-8b/05_PATIENT_EXAM_INTEROP.md`
- `docs/modernization/phase-8b/06_FRONTEND_SECURITY_REVIEW.md`
- `docs/modernization/phase-8b/07_FRONTEND_TEST_RESULTS.md`
- `docs/modernization/phase-8b/08_BUILD_AND_AUDIT_RESULTS.md`
- `docs/modernization/phase-8b/09_STRANGLER_STATUS.md`
- `docs/modernization/phase-8b/10_PHASE_8C_HANDOFF.md`
- `docs/modernization/phase-8b/11_CHECKPOINT_MANIFEST.md`

## `BACKEND_UNCHANGED`

Pre/post SHA-256 matches exactly for:

| Protected path/group | Result |
| --- | --- |
| Exam serializers | `8d0ccdb4…` match |
| Exam views | `c124adf5…` match |
| Exam API URLs | `68e2d95c…` match |
| Exam API tests | `fb4a09ca…` match |
| package metadata / lock | `57813b71…` / `8e32b36e…` match |
| protected migrations | 9/9 exact match |
| production PostgreSQL data/schema | `a8917b9c…` / `63fd64a9…` match |
| SQLite / media | `e438213…` / `aea985d1…`, 487 files, match |

Backend source changes attributable to Phase 8B are zero. Channels, Daphne,
ASGI, consumers, WebSocket routing, Celery/Redis posture, Django routes,
templates, models, migrations, and Python dependencies are unchanged.

## `MIXED_PROVENANCE`

The Phase 8 strangler map and eight existing Phase 8 frontend files now carry
small Phase 8B hunks as classified above. Review those hunks rather than
treating each whole file as new Phase 8B provenance. The wider dirty worktree
contains pre-modernization and earlier-phase changes outside this manifest;
they remain user-owned and must not be swept into a Phase 8B checkpoint.

## Definitive validation

| Gate | Result |
| --- | --- |
| Frontend typecheck / lint / tests / build | PASS / PASS / 46 PASS / PASS |
| npm audit Critical / High / total | 0 / 0 / 0 |
| Backend independent full suite | 232 PASS |
| Backend security gate | PASS: 52 + 88 + 13 + 232 |
| migration drift / protected files | none / 9 of 9 match |
| PostgreSQL / SQLite / media writes | 0 / 0 / 0 |

## `DO_NOT_VERSION`

- `frontend/node_modules/`, `frontend/dist/`, coverage and Vite caches;
- the task-owned Node distribution under `/tmp/diagnosys-phase8-node.dqeqQ9`;
- Python bytecode/caches, `.coverage`, local test databases and dumps;
- `.env*` containing secrets, `db.sqlite3`, `.DS_Store`, and clinical media;
- unrelated dirty-worktree paths not explicitly classified above.

Do not use `git add .`. Review Exam feature, shared/consumer changes, tests,
routing/navigation, strangler-map hunk, and Phase 8B docs as separate groups.

`CHECKPOINT_MANIFEST_STATUS = PASS`
