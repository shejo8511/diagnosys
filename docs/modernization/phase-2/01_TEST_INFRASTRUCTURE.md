# Phase 2 test infrastructure

## Result

The Phase 2 harness uses Python 3.11.16, Django 5.1.4, pytest 8.3.5,
pytest-django 4.11.1, pytest-cov 6.0.0, and PostgreSQL 17.5 only.
`requirements/test.txt` references the immutable `baseline.lock.txt`; no runtime
requirement was changed.

`exam_core.settings_test` requires these environment variables before import:

- `TEST_DB_NAME`
- `TEST_DB_USER`
- `TEST_DB_PASSWORD`
- `TEST_DB_HOST`
- `TEST_DB_PORT`
- `TEST_DJANGO_SECRET_KEY`

No real secret is loaded or printed. Test data and passwords are synthetic.

## Fail-closed database guard

Import raises `RuntimeError` unless all conditions hold:

- backend is exactly `django.db.backends.postgresql`;
- configured and Django-created database names match an approved test pattern;
- neither database name is `diagnosysdb`;
- host is exactly `localhost`;
- port is exactly `5434`.

The executed target was `test_diagnosys_phase2`. Five negative guard tests
cover SQLite, the main database name, an ambiguous name, a remote host, and the
wrong port. A positive guard test covers the approved target.

## Filesystem isolation

`TemporaryDirectory(prefix="diagnosys-phase2-")` owns a temporary `BASE_DIR`.
This also contains `MEDIA_ROOT`, `MEDIA_EXAM_USUARIOS_ROOT`,
`EXAMS_SAMPLE_ROOT`, `PDF_SAVE_ROOT`, and `STATIC_ROOT`. Rebasing `BASE_DIR` is
necessary because legacy PDF code concatenates `BASE_DIR` and media URL paths.
No temporary directory remained after the test processes exited.

## Database lifecycle evidence

The first and all subsequent cycles were:

```text
database absent -> Django creates test_diagnosys_phase2 -> all migrations
-> synthetic fixtures -> tests -> Django destroys test_diagnosys_phase2
```

The pre-cycle catalog query returned no test database. The final catalog query
returned count `0`. Migration output showed all project migrations, including
the nine `MUST_BE_VERSIONED` files, applied to the empty database.

## Synthetic fixture graph

```text
USER A -> COMPANY A -> PATIENT A -> EXAM A -> SAMPLE A
USER B -> COMPANY B -> PATIENT B -> EXAM B -> SAMPLE B
```

Each company has its own membership and location graph. Both tenants share one
synthetic exam type. Values use `phase2.invalid`, synthetic names, and generated
2x2 RGB images; no production or clinical record is copied.

## Commands

Export the six test variables above using local synthetic values, then run:

```bash
.venv-legacy311/bin/pip install -r requirements/test.txt
.venv-legacy311/bin/pytest tests/characterization/ -v
.venv-legacy311/bin/pytest tests/security_baseline/ -v
.venv-legacy311/bin/pytest tests/ -q
COVERAGE_FILE=/tmp/diagnosys_phase2_coverage .venv-legacy311/bin/pytest tests/ -q --cov=user --cov=company --cov=patient --cov=exam --cov-report=term --cov-report=json:/tmp/diagnosys_phase2_coverage.json
.venv-legacy311/bin/pytest tests/security_baseline/ --runxfail --tb=no -q
```

Do not substitute `DB_*` runtime variables or source the production runtime
environment for these commands.

## Protected-target verification

Before and after all test runs:

| Target | Before | After | Result |
| --- | --- | --- | --- |
| `diagnosysdb` data dump SHA-256 | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | same | zero writes |
| `diagnosysdb` schema dump SHA-256 | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | same | zero writes |
| `db.sqlite3` SHA-256 | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | same | zero writes |
| real media manifest SHA-256 | `3f8a7d13f9c2bee4cd419a6ad15723ccad7345b8c6ecd959302c2d550035ca4f` | same | zero writes |

The main aggregate remained `8 users / 39 patients / 163 exams / 4336
samples / 72 migration records`.
