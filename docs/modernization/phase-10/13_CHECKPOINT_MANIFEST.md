# Phase 10 checkpoint manifest

Scope: React Auth UI and session lifecycle only. No automatic Git commit.
PHASE_10_STATUS = PASS. Backend 283/283; frontend 146/146; security and
preproduction automated gates PASS; Python/npm known vulnerabilities 0.
READY_FOR_PRODUCTION = NO.
Baseline branch/head: main / c45f19188b3b990dd2fb39a9387204199d6cf261.
The starting worktree had 109 porcelain entries (53 M, 19 D, 37 untracked)
and no staged paths. Phase 8/9 implementation and user edits were already dirty.

## Classification

| Classification | Phase 10 paths / responsibility |
| --- | --- |
| REACT_AUTH_UI | frontend/src/features/session/LoginPage.tsx, LogoutButton.tsx; app/AppShell.tsx; styles/global.css |
| SESSION_INFRASTRUCTURE | features/session/hooks.ts, types.ts, SessionGate.tsx, lifecycle.ts; app/queryClient.ts; features/company/api.ts and hooks.ts (AbortSignal) |
| LOGIN | features/session/api.ts and hooks.ts: explicit POST, fresh CSRF, authoritative context bootstrap |
| LOGOUT | features/session/api.ts and hooks.ts, LogoutButton.tsx: explicit DELETE, failure-aware confirmation |
| SAFE_REDIRECT | shared/config/routes.ts; app/router.tsx; SessionGate.tsx |
| CACHE_ISOLATION | features/session/lifecycle.ts and hooks.ts; app/queryClient.ts; features/exams/SampleImageViewer.tsx and ExamReportViewer.tsx |
| SESSION_INFRASTRUCTURE | api/client.ts (bounded Retry-After metadata), api/csrf.ts (AbortSignal) |
| FRONTEND_TEST | features/session/LoginPage.test.tsx, api.test.ts, lifecycle.test.ts, returnPath.test.ts; api/retryAfter.test.ts; app/router.test.tsx; test/architecture.test.ts |
| BACKEND_AUTH_TEST | tests/api/test_auth_session_lifecycle.py (only backend file added by Phase 10) |
| DOCS | all 14 docs/modernization/phase-10 files and phase-8/04_FRONTEND_STRANGLER_MAP.md |
| MIXED_PROVENANCE | existing frontend and docs directories are untracked prior-phase work; API/tests/migrations and tracked legacy edits predate Phase 10 |
| DO_NOT_VERSION | .venv*, node_modules, frontend/dist, build metadata, temporary Node archive/runtime, browser profile/screenshots, caches, .DS_Store, local DB/media and private key material |

Paths abbreviated after the first row are relative to frontend/src, except
explicit tests/docs paths. Consecutive bare filenames share the preceding
directory. Categories overlap intentionally.

## Existing-source boundary

SHA-256 comparison against 205 pre-change source files found exactly these
17 changed existing files; all are within the approved frontend slice:

- `frontend/src/api/client.ts`
- `frontend/src/api/csrf.ts`
- `frontend/src/app/AppShell.tsx`
- `frontend/src/app/queryClient.ts`
- `frontend/src/app/router.test.tsx`
- `frontend/src/app/router.tsx`
- `frontend/src/features/company/api.ts`
- `frontend/src/features/company/hooks.ts`
- `frontend/src/features/exams/ExamReportViewer.tsx`
- `frontend/src/features/exams/SampleImageViewer.tsx`
- `frontend/src/features/session/SessionGate.tsx`
- `frontend/src/features/session/api.ts`
- `frontend/src/features/session/hooks.ts`
- `frontend/src/features/session/types.ts`
- `frontend/src/shared/config/routes.ts`
- `frontend/src/styles/global.css`
- `frontend/src/test/architecture.test.ts`

New frontend files: LoginPage.tsx, LogoutButton.tsx, lifecycle.ts and the five
test modules listed above (excluding existing router/architecture tests).
One new backend test file; no backend application changes. 25 frontend
files + 1 backend test + 15 documentation files = 41 Phase 10 owned paths.

## Data and dependency integrity

Post-change normalized PostgreSQL data/schema hashes, SQLite, 487-file media
tree, Python lock, frontend package/lock and Phase 9 security model/migration
match every fingerprint in 00_PRE_CHANGE_BASELINE.md. Production dump reads
were forced read-only; tests use the fail-closed isolated PostgreSQL settings
and temporary media/static roots. No runtime database, SQLite or real-media
write was performed by this phase. Protected migration hashes are also checked
by the preproduction gate.

No new migrations; no model changes; no runtime dependency changes; no Django
template removal; Celery/Redis remain absent; Channels remains required.
Generated test databases/media are disposable synthetic fixtures, not backups
or production changes. No dump contents, credentials or clinical files are
copied into this checkpoint.

## Review and handoff

Git HEAD and index remain unchanged. Top-level porcelain counts remain 109
because existing untracked frontend/docs directories contain the new work.
This does not mean Phase 10 produced no files.

Whole-tree git diff --check reports existing whitespace in legacy templates
outside this phase. Those lines were not modified by Phase 10 and were not
silently formatted. Phase 10 files have no trailing whitespace.

Do not stage entire mixed-provenance directories blindly. Review Phase 10
against this manifest and prior-phase checkpoints before any later authorized
commit. Do not version generated dist, local data, environments or temporary
browser evidence. No git add, commit, stash, restore, reset, clean or history
rewrite was run.

Verification results: 09_FRONTEND_TEST_RESULTS.md and
10_BACKEND_REGRESSION_RESULTS.md. Production status remains NO; the sole next
recommendation is PRODUCTION_OPERATIONAL_COMPLETION, not executed here.
