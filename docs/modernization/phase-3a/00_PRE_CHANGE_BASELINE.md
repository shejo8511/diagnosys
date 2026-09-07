# Phase 3A pre-change baseline

Captured before Phase 3A functional or security code changes.

## Git identity

- Branch: `main`
- HEAD: `c45f19188b3b990dd2fb39a9387204199d6cf261`
- Staged paths: `0`
- Tracked status entries: `56`
- Untracked top-level status entries: `18`
- Diff summary: `56 files changed, 422 insertions, 1426 deletions` plus binary changes

## Existing modified paths

These changes predate Phase 3A and are preserved:

- `.DS_Store`
- tracked `__pycache__` files under company, exam, exam_core, patient, and user
- `company/templates/list_patient.html`
- `db.sqlite3`
- `exam/.DS_Store`, `exam/templates/.DS_Store`
- `exam/consumers.py`
- `exam/templates/reports/reportExam01.html`
- `exam/templates/stream/listExams.html`
- `exam/templates/stream/streamExam.html`
- `exam/views.py`
- `exam_core/settings.py`
- `exam_core/urls.py`
- `patient/urls.py`
- `patient/views.py`
- `requirements.txt`
- `static/favicon.ico`
- `user/templates/home.html`
- 4 tracked media metadata entries, with clinical paths redacted

## Existing deleted paths

- `celery.py`
- `patient/templates/list_patient.html`
- 16 tracked clinical media files, with paths and identifiers redacted

## Existing untracked paths

- `.env.example`
- `.gitignore`
- `docs/`
- `pytest.ini`
- `requirements/`
- `tests/`
- `exam_core/settings_baseline.py`
- `exam_core/settings_migration_probe.py`
- `exam_core/settings_test.py`
- the nine migration files classified `MUST_BE_VERSIONED`

## Protected-target fingerprints

| Target | Pre-change SHA-256 / aggregate |
| --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| real media manifest | `3f8a7d13f9c2bee4cd419a6ad15723ccad7345b8c6ecd959302c2d550035ca4f` |
| main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations |

No secret, password, patient identity, or clinical media path is recorded here.
