# Phase 1B — Baseline validation

Date: 2026-08-29
Environment: `.venv-legacy311`
Database: PostgreSQL `diagnosysdb` on `localhost:5434`
Database connection policy: transaction read-only

## Results

| Check | Result | Evidence |
|---|---|---|
| Python compile | PASS | `compileall` completed for project Python sources with cache outside the worktree |
| Dependency integrity | PASS | `pip check`: no broken requirements |
| Django import | PASS | Django 5.1.4 imported |
| `django.setup()` | PASS | Application registry initialized |
| PostgreSQL read-only assertion | PASS | Connection reported transaction read-only `on` |
| WSGI import | PASS | `WSGIHandler` created |
| ASGI import | PASS | `ProtocolTypeRouter` created with legacy WebSocket route |
| `manage.py check` | PASS | 0 issues, 0 silenced |
| `showmigrations --plan` | PASS | 70 available graph nodes loaded and shown applied |
| xhtml2pdf/reportlab imports | PASS | Historical versions imported |
| PDF smoke | PASS | Synthetic in-memory HTML generated a valid 1,872-byte PDF |
| Fresh lock installation | PASS | Clean temporary Python 3.11 environment installed all 86 exact packages and passed imports/`pip check` |
| Celery absent | PASS | Module not installed; no business task required it |

No migration or makemigration command was executed. No synthetic record was inserted in PostgreSQL. The PDF test used only an in-memory buffer and synthetic text.

## Important migration qualification

The command-level `showmigrations` result is a startup PASS, not a migration-history resolution. The filesystem graph contains 70 total nodes, while PostgreSQL has 72 records because it also records the two patient migration names whose source files are unrecoverable. See `02_MIGRATION_RECONCILIATION.md`.

## Lock authorization

All lock prerequisites passed, including ASGI. Therefore `requirements/baseline.lock.txt` was created from the validated environment without replacing `requirements.txt`.

`DIAGNOSYSDB_WRITES = 0`
