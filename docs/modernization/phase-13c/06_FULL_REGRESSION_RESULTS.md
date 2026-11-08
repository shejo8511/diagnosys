# Phase 13C — full regression evidence boundary

Pre-implementation characterization: backend 22 PASS, frontend 10 PASS.
Migration/rate validation: 37 PASS. Search API/legacy update target: 116 PASS.
The approved baseline had backend 780 and frontend 245; these are not substituted
for fresh candidate execution.

Fresh workspace execution: security gate PASS, with characterization 116,
security baseline 88, security hardening 244 and full backend 844 PASS. The
frontend targeted group passed 37 and the full suite passed 270 with zero failed
tests. Typecheck, lint and build passed after corrections to new test helpers.
The fresh dependency gate reported zero Python findings. Fresh npm audit reported
10 moderate, zero high and zero critical findings; no dependency files changed.

Workspace local proxy and full preproduction gates also passed. Preproduction
reran 160 audit/rate/deployment, 116 characterization, 88 security baseline,
244 security hardening and 844 full backend tests, plus 270 frontend tests.
Docker was stopped normally and its daemon/process shutdown was verified.

The final external receipt must record actual complete backend/frontend counts,
typecheck, lint, build, fresh install and dependency audits, fresh/forward migration,
empty-search-scope downgrade, manage check, migration-state check, security gate,
local proxy and preproduction. All are rerun as required against the exact index
materialization. A development result alone is not exact-tree approval.

Runtime contract: Python 3.13.15, Node 24.20.0, npm 11.19.0; approved locks unchanged.
No timeout, worker-configuration, dependency or audit-exception changes are made.
Docker is started only after backend/frontend validation succeeds and is stopped
normally after the approved proxy/preproduction work. Synthetic database/media
roots are isolated; no production data, local SQLite or real media is used.

SQL observations in external evidence distinguish top-level mutating statements
from affected rows/committed writes. Rejected statements and test rollbacks are
not described as persisted production writes. No production migration occurred.

PHASE_13C_STAGED_TREE: RECORDED_IN_EXTERNAL_PHASE_13C_RECEIPT
