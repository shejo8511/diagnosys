# Stage C — Django 5.2 LTS upgrade

## Before

`.venv-phase5c` was created from standard Python 3.11.16 and installed fresh
from the exact validated Stage B freeze. Initial `pip check` passed.

| Component | Before | After |
| --- | --- | --- |
| Django | 5.1.4 | 5.2.17 |
| SQLParse | 0.5.3 | 0.6.0 |
| Python | 3.11.16 | 3.11.16 |

No other direct runtime package was upgraded in Stage C. SQLParse is a Django
dependency and its update removes every mapped SQLParse finding.

## Official compatibility review

The [Django 5.2 release notes](https://docs.djangoproject.com/en/5.2/releases/5.2/)
confirm that 5.2 is LTS, supports Python 3.13, and supports PostgreSQL 14+.
PostgreSQL 17.5 is therefore within the supported range.

Reviewed 5.2 boundaries relevant to this project include:

- PostgreSQL 13 support removed — not applicable;
- ordering changes for `values()`/`values_list()` selections — covered by
  characterization and tenant-authorization tests;
- stricter aggregate argument counts — no incompatible project call found;
- request `Accept` ordering changes — no project dependency found;
- email attachment named-tuples/API adjustment — no incompatible project use;
- auth/password hasher iteration update — login/password tests pass;
- form/accessibility rendering additions — existing form contracts pass;
- new 5.2 deprecations for staticfiles `find(all=...)`, auth login fallback,
  PostgreSQL aggregate `ordering`, and async remote-user middleware — no
  project-owned use found.

Release/security notes through 5.2.17 were represented by selecting the latest
stable patch from official PyPI metadata rather than stopping at the initial
5.2 release.

## Compatibility code changes

None. No application source, settings, template, or test expectation needed a
Django compatibility edit.

## Validation

| Gate | Result |
| --- | --- |
| Django version | 5.2.17 |
| `pip check` | PASS |
| `manage.py check` | PASS |
| `manage.py makemigrations --check --dry-run` | PASS; no changes detected |
| Django import/setup | PASS |
| WSGI / ASGI | PASS / PASS |
| Synthetic production `check --deploy` | only accepted W005 and W021 |
| Characterization | 52 passed |
| Security baseline with `--runxfail` | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Full suite | 153 passed |
| Security release gate | PASS |
| New model changes | 0 |
| New migrations | 0 |

The security-gate full-suite sample took 140.73 seconds versus 123.82 seconds
in the preceding Stage B sample. This single measurement is recorded only; it
is insufficient for a performance-regression claim.

## Warning review

`python -Wd manage.py check` and `pytest tests/ -q -W default` completed with
153 passing tests. There are no project-owned Django deprecation warnings. The
only visible warning was the already classified guarded-test-settings
`TemporaryDirectory` cleanup at interpreter shutdown.

| Warning category | Count |
| --- | ---: |
| Project-owned Django deprecations | 0 |
| Project-owned Python deprecations | 0 |
| Third-party deprecations in pytest suite | 0 |
| Guarded test-harness resource warning | 1 distinct |

No warning was globally filtered.

## Dependency audit

The isolated live ESMS audit reports exactly one remaining finding:
test-only `pytest==8.3.5`, CVE-2025-71176, fixed in 9.0.3. No Django or SQLParse
finding remains. The pytest finding is reserved for Stage E so Stage D tests the
runtime boundary independently from test-runner modernization.

## Decision

`STAGE_C_STATUS = PASS`

The protected migrations remain untouched. Stage D may proceed to standard
CPython 3.13.15.
