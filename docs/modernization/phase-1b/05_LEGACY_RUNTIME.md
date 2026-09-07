# Phase 1B — Legacy runtime

Date: 2026-08-29

## Reconstructed baseline

| Component | Version/status |
|---|---|
| Python | 3.11.16 |
| Virtual environment | `.venv-legacy311/` (Git-ignored) |
| Django | 5.1.4 |
| Pillow | 10.2.0 |
| xhtml2pdf | 0.2.11 |
| reportlab | 3.6.13 |
| Channels | 3.0.5 |
| Daphne | 3.0.2 |
| Celery | Not installed; 0 business tasks |

Python 3.11 was unavailable initially and was installed through Homebrew without replacing any system/global Python or alias. Homebrew completed Python 3.11.16 but its automatic `pip` post-install step warned/faulted; `python3.11 -m ensurepip --upgrade` completed successfully, after which isolated `venv` and `pip` validation passed. Homebrew also refreshed its required `pkgconf`, CA certificate, and `expat` dependencies as part of the authorized installation.

The environment first installed the current `requirements.txt`, preserving Django 5.1.4. PDF and Channels dependencies were then installed from the exact historical pins recorded by the repository rather than allowing the resolver to select arbitrary 2026 transitive releases. `pip check` reports no broken requirements.

## Isolated PostgreSQL settings

`exam_core/settings_baseline.py` imports the current settings and overrides only the database connection required for validation:

- PostgreSQL only;
- default host `localhost`;
- default port `5434`;
- credentials from environment/libpq mechanisms;
- no password literal;
- `default_transaction_read_only=on` on every connection;
- no persistent connection reuse.

The production/default settings file was not modified. Business behavior was not changed.

## Exact lock and install procedure

`requirements/baseline.lock.txt` contains the 86 exact packages from the environment that passed every baseline check. SHA-256:

`239f2830ecf317f8dc902c08d8c4c21a140f1ddaabe74dc32891036b146394a0`

Reproduction procedure:

```bash
/usr/local/bin/python3.11 -m venv .venv-legacy311
.venv-legacy311/bin/python -m pip install -r requirements/baseline.lock.txt
.venv-legacy311/bin/python -m pip check
export DJANGO_SETTINGS_MODULE=exam_core.settings_baseline
export DIAGNOSYS_BASELINE_DB_NAME=diagnosysdb
export DIAGNOSYS_BASELINE_DB_USER=diagnosys
export DIAGNOSYS_BASELINE_DB_HOST=localhost
export DIAGNOSYS_BASELINE_DB_PORT=5434
# Supply DIAGNOSYS_BASELINE_DB_PASSWORD only through an approved secret source if required.
.venv-legacy311/bin/python manage.py check --settings=exam_core.settings_baseline
.venv-legacy311/bin/python manage.py showmigrations --plan --settings=exam_core.settings_baseline
```

A fresh temporary Python 3.11 virtual environment installed the lock successfully, passed `pip check`, imported the legacy components, retained Django 5.1.4, and confirmed Celery absent.

## Channels status

`CHANNELS_STATUS = LEGACY_BUT_REACHABLE`

ASGI exposes the WebSocket router, a concrete consumer and routing expression exist, the HTTP view/URL exists, and a legacy template opens the WebSocket endpoint. It is not the primary current streaming flow, but direct legacy reachability means it cannot be classified as dead or removed before characterization.
