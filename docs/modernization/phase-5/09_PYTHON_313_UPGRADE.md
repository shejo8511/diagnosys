# Stage D — Python 3.13 upgrade

## Runtime installation

The host initially had Homebrew CPython 3.13.13. Homebrew metadata identified
3.13.15 as the current stable formula matching the explicit target, and the
official [Python 3.13.15 release page](https://www.python.org/downloads/release/python-31315/)
confirms the 2026-08-05 standard CPython maintenance release.

`brew upgrade python@3.13` built 3.13.15 from source because no bottle was
available for macOS 13/x86_64. Homebrew's redundant post-install step warned,
but direct verification passed:

| Control | Result |
| --- | --- |
| `/usr/local/bin/python3.13 --version` | Python 3.13.15 |
| `python3.13 -m pip --version` | PASS; pip 26.2 for Python 3.13 |
| `/usr/local/bin/python3.11 --version` | Python 3.11.16, unchanged |
| Free-threaded build | NO |
| System Python replacement | NO |
| Global alias change | NO |

## Target environment

`.venv-phase5` was created from `/usr/local/bin/python3.13`; site-packages were
not copied. It installed only the validated Phase 5 direct candidates plus the
existing test tools. Autobahn 23.6.2 was retained as a transitive constraint
because the newer Autobahn/cbor2 closure requires an unavailable Rust source
build on this host. It remains compatible with Daphne 4.2.3 and has no finding
in the current audit.

The resolver selected Python 3.13 wheels for Pillow 12.3.0,
psycopg2-binary 2.9.10, lxml 6.1.2, coverage 7.16.0, python-bidi 0.6.11,
zope-interface 8.6, and other compiled packages. cryptography 50.0.1 and
Autobahn 23.6.2 built successfully inside the isolated install process.

## Validation

| Gate | Result |
| --- | --- |
| Python | 3.13.15 |
| Django | 5.2.17 |
| `pip check` | PASS |
| Django import/setup | PASS |
| WSGI / ASGI | PASS / PASS |
| `manage.py check` | PASS |
| `makemigrations --check --dry-run` | PASS; no changes |
| PDF/capture/WebSocket focused tests | 17 passed |
| Characterization | 52 passed |
| Security baseline with `--runxfail` | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Full suite | 153 passed |
| Security release gate | PASS |

## Fresh PostgreSQL migration

A uniquely named empty database, `test_diagnosys_phase5_fresh`, was confirmed
absent, created on PostgreSQL 17.5 localhost:5434, migrated through all 70 graph
nodes, and then removed. The nine protected migration files applied normally.

| Control | Result |
| --- | --- |
| Fresh PostgreSQL migration | PASS |
| Migration rows | 70 |
| Probe database removed | YES |
| `diagnosysdb` used as target | NO |
| SQLite used | NO |

## Python warning review

`python -Wd manage.py check` and `pytest tests/ -q -W default` completed with
153 passing tests. No project-owned Python 3.13 compatibility or deprecation
warning occurred. The sole visible warning remains the guarded test-settings
temporary-directory cleanup at interpreter shutdown.

`PYTHON_313_COMPATIBILITY_SOURCE_CHANGES = NONE`

## Dependency audit

The isolated live audit reports one test-only finding:
`pytest==8.3.5`, CVE-2025-71176, fixed in 9.0.3. Runtime findings are zero in
this candidate environment. Stage E will update the test tool and the remaining
direct runtime packages that were intentionally held while crossing the Python
boundary.

## Decision

`STAGE_D_STATUS = PASS`
