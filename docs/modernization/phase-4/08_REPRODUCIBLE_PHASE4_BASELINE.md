# Phase 4 reproducible baseline

## Canonical installation surface

| File | Role |
| --- | --- |
| `requirements.txt` | compatibility entrypoint referencing `requirements/runtime.txt` |
| `requirements/runtime.txt` | 10 direct runtime dependencies only; exact versions retained |
| `requirements/test.txt` | runtime reference plus 3 direct test tools |
| `requirements/baseline.lock.txt` | immutable 86-package Phase 1B historical snapshot |
| `requirements/phase4.lock.txt` | exact 61-package clean application/test environment snapshot |

The sorted `.venv-phase4` freeze and `requirements/phase4.lock.txt` both hash to
`4c8f7a660ca56365b566da3b03e2766de0b56b2f348e8b055b769679a07bbee1`.
Virtualenv bootstrap tooling (`pip` and `setuptools`) is intentionally excluded
from the application lock. The root entrypoint resolves the canonical runtime
file; the test file installs the same runtime rather than the historical lock.

No direct runtime version was upgraded. The legacy lock constrains the first
clean resolution; the resulting exact Phase 4 lock now constrains repeat
installs without installing packages that are not selected by the clean
requirements.

## Fresh environment

| Validation | Result |
| --- | --- |
| Virtualenv | `.venv-phase4/` created new with Python 3.11.16 |
| Install from `requirements/test.txt` | PASS |
| `pip check` | PASS, no broken requirements |
| Django import | PASS, 5.1.4 |
| `django.setup()` | PASS |
| WSGI import | PASS, `WSGIHandler` |
| ASGI import | PASS, `ProtocolTypeRouter` |
| Django system check | PASS, 0 issues |
| Production deploy check | Exit 0; only documented HSTS W005/W021 |
| Synthetic xhtml2pdf smoke | PASS, valid `%PDF-` output |
| PostgreSQL driver | only `psycopg2-binary==2.9.10` installed |
| Celery/Flask/SQLAlchemy/SimpleJWT | not installed |
| Fresh PostgreSQL migration | PASS, 70 graph records and 9/9 protected migrations |
| Disposable database teardown | PASS, database absent afterward |

## Regression and security gate

| Suite / control | Clean-environment result |
| --- | --- |
| Characterization | 51 passed |
| Security baseline strict | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Complete suite | 152 passed |
| Complete suite with coverage | 152 passed |
| Known security failures | 0 |
| Security release gate | PASS |
| Migration drift | PASS, no changes detected |

Only the carried Python import-loader and Channels `cgi` deprecation warnings
remain. The migration-drift command also explains that its already-destroyed
disposable database is absent; it still returns no model changes.

## Coverage

| Scope | Phase 3D | Phase 4 |
| --- | ---: | ---: |
| Total | 78.39% | 78.39% (1201/1532) |
| User | 59.09% | 59.09% (117/198) |
| Company | 88.21% | 88.21% (419/475) |
| Patient | 89.66% | 89.66% (260/290) |
| Exam | 71.18% | 71.18% (405/569) |

The additional test asserts absence of the dead Celery scaffold and does not
artificially change application coverage.

## Safety constraints

Every test/migration run used local PostgreSQL test databases and temporary
media. `settings_test` rejects SQLite, the runtime database name and non-local
targets. `.venv-phase4`, caches, coverage, audit output, dumps, keys and new
SQLite artifacts are ignored. The preserved `db.sqlite3` and clinical media
remain untouched tracked legacy artifacts pending their separately approved
data/history procedure.

Final read-only verification matched the Phase 4 pre-change fingerprints:

| Protected target | Final fingerprint / result |
| --- | --- |
| `diagnosysdb` data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168`; unchanged |
| `diagnosysdb` schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba`; unchanged |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d`; unchanged |
| Real media | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3`, 487 files; unchanged |
| Runtime aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migration records; unchanged |
| Disposable test databases | 0 after teardown |
| Staged paths / commits | 0 / 0 |
