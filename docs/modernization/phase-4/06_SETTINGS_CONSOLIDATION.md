# Phase 4 settings consolidation review

No settings-package redesign was performed.

| File | Purpose | Runtime references | Classification | Phase 4 action |
| --- | --- | --- | --- | --- |
| `exam_core/settings.py` | Shared development/runtime settings; PostgreSQL-only environment loading | WSGI, ASGI and default manage.py | KEEP_RUNTIME | preserved |
| `exam_core/settings_baseline.py` | Transaction-level read-only wrapper used by the historical baseline procedure | migration documentation/operator validation | TEMPORARY_MODERNIZATION_TOOL | retained as a safe read-only validation tool |
| `exam_core/settings_test.py` | Fail-closed local PostgreSQL test target and process-owned temporary media | pytest, security gate, startup tests | KEEP_TEST | preserved |
| `exam_core/settings_production.py` | Production security overlay | deploy check and hardening tests | KEEP_PRODUCTION | preserved |
| `exam_core/settings_migration_probe.py` | Phase 1C disposable migration probe | no current test, script or runtime consumer | REMOVE_IF_NO_LONGER_NEEDED | removed after `settings_test` proved the same guarded fresh-migration use case |

The remaining four files all enforce PostgreSQL; none provides SQLite fallback.
Production and test settings remain directly exercised by the security gate.
Historical documentation that names the removed Phase 1C probe remains intact
as a record of the earlier procedure.
