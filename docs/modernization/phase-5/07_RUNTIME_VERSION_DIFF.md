# Phase 5 runtime version diff

This table compares the verified Phase 4 environment with the exact clean
Phase 5 lock. PostgreSQL was intentionally kept outside the dependency upgrade.

| Component | Phase 4 | Phase 5 | Reason | Breaking change | Test evidence |
| --- | --- | --- | --- | --- | --- |
| CPython | 3.11.16 | 3.13.15 | explicit supported platform target | Python 3.13 removes/deprecates old APIs; third-party wheels/builds required validation | clean venv, imports, warnings, 153 tests, security gate |
| Django | 5.1.4 | 5.2.17 | explicit LTS and security target | 5.2 framework boundary reviewed; no project incompatibility found | checks, no model delta, all suites |
| PostgreSQL server | 17.5 | 17.5 | database upgrade out of scope | NONE | real read-only probe and two fresh test-DB migrations |
| channels | 3.0.5 | 4.3.2 | supported Channels 4 / Python 3.13 | Daphne decoupling and routing/runserver changes; project already used supported routing | 9 focused Stage A tests; final WebSocket gate |
| daphne | 3.0.2 | 4.2.3 | Channels 4 compatibility and advisory remediation | Daphne 4 major boundary | ASGI import and WebSocket suites |
| djangorestframework | 3.15.2 | 3.18.0 | maintained Django 5.2-compatible runtime | target requires Django 5.2; no API created | isolated import/pip check, all suites |
| gunicorn | 23.0.0 | 26.2.0 | maintained Python 3.13 deployment server | version/config boundary | import and production `--check-config` smoke |
| Pillow | 10.2.0 | 12.3.0 | Python 3.13 support and mapped security fixes | 12.x removals reviewed | PDF/capture/media tests |
| psycopg2-binary | 2.9.10 | 2.9.12 | current compatible psycopg2 patch | NONE observed; psycopg 3 deliberately not introduced | import and read-only PostgreSQL 17.5 connection |
| pytz | 2024.1 | 2026.3.post1 | current direct runtime dependency | timezone database update | Guayaquil import/probe and all behavior tests |
| ReportLab | 3.6.13 | 4.4.10 | secure Python 3.13 target within xhtml2pdf `<5` constraint | ReportLab 4 rendering boundary | canonical PDF page/text/image contract |
| xhtml2pdf | 0.2.11 | 0.2.17 | maintained secure version with Python 3.13 testing | PDF closure/API boundary | legacy and upgraded contract, PDF authorization |
| pytest | 8.3.5 | 9.1.1 | Python 3.13 support and test-only advisory fix | pytest 9 major boundary | 153-test final suite |
| pytest-django | 4.11.1 | 4.14.0 | Django 5.2/pytest 9-compatible test integration | NONE observed | database setup/teardown and all suites |
| pytest-cov | 6.0.0 | 7.1.0 | maintained pytest/coverage integration | plugin major boundary | final coverage run |

## Major transitive security changes

| Component | Phase 4 | Phase 5 | Boundary evidence |
| --- | --- | --- | --- |
| ASGIRef | 3.8.1 | 3.12.1 | Django/Channels imports pass |
| Twisted | 23.10.0 | 26.4.0 | Daphne/ASGI and WebSocket tests pass |
| cryptography | 41.0.7 | 50.0.1 | TLS closure imports and PDF closure pass |
| pyOpenSSL | 23.3.0 | 26.4.0 | Daphne TLS closure passes |
| pypdf | 4.0.0 | 6.16.2 | canonical PDF inspection passes |
| lxml | 5.1.0 | 6.1.2 | xhtml2pdf generation passes |
| SQLParse | 0.5.3 | 0.6.0 | Django checks and ORM tests pass |

No Redis, Celery, `channels-redis`, React, TypeScript, psycopg 3, or alternate
PDF engine was added.

`RUNTIME_VERSION_DIFF_STATUS = PASS`
