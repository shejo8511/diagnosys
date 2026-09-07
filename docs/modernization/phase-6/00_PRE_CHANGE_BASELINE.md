# Phase 6 pre-change baseline

Captured on 2026-08-30 before any Phase 6 architecture, application-source,
test, or requirement change.

## Repository identity

| Field | Value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Porcelain status entries | 94 |
| Modified status entries | 53 |
| Deleted status entries | 19 |
| Untracked status entries | 22 |
| Untracked physical files | 164 |
| Tracked diff paths | 72 |
| Staged paths | 0 |

The worktree is intentionally dirty and predates Phase 6. It includes user
work, completed uncommitted modernization work, generated/cache artifacts,
legacy data, and pre-existing clinical-media deletion state. Phase 6 must use
incremental patches and must not reinterpret those changes as new work.

No `git add`, commit, push, reset, restore, checkout, stash, clean, merge, or
rebase operation was performed.

## Existing provenance boundaries

The Phase 4 and Phase 5 checkpoint manifests remain authoritative:

- 154 audited modernization paths and 9 protected migration paths were
  classified as safe/ready to version in Phase 4;
- Phase 5 added 18 safe paths and no application compatibility path;
- generated/cache artifacts and clinical data remain do-not-version;
- the SQLite artifact and legacy media remain preserve-only.

The 13 mixed-provenance paths requiring manual hunk review are:

1. `.gitignore`
2. `company/templates/list_patient.html`
3. `exam/consumers.py`
4. `exam/templates/reports/reportExam01.html`
5. `exam/templates/stream/listExams.html`
6. `exam/templates/stream/streamExam.html`
7. `exam/views.py`
8. `exam_core/settings.py`
9. `exam_core/urls.py`
10. `patient/urls.py`
11. `patient/views.py`
12. `requirements.txt`
13. `user/templates/home.html`

Phase 6 is authorized to change mixed view/consumer paths only through small,
reviewable adapter-extraction hunks. User-authored behavior must remain.

## Verified Phase 5 platform to reproduce

| Component / gate | Baseline |
| --- | --- |
| Python | 3.13.15 |
| Django | 5.2.17 LTS |
| PostgreSQL | 17.5 |
| Channels / Daphne | 4.3.2 / 4.2.3 |
| Characterization | 52 passed |
| Security baseline | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Full suite | 153 passed |
| Coverage | 78.39% |
| Dependency audit | 0 Critical / 0 High / 0 Medium / 0 Low |

These remain Phase 5 evidence until Gate 1 reproduces them in
`.venv-phase5-verify`.

## Protected migration fingerprints

| Path | SHA-256 | Result |
| --- | --- | --- |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` | MATCH |
| `exam/migrations/0003_typeexam_type_exam_url.py` | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` | MATCH |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` | MATCH |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` | MATCH |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` | MATCH |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` | MATCH |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` | MATCH |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` | MATCH |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` | MATCH |

`PROTECTED_MIGRATIONS = 9/9 PRESENT, 9/9 UNCHANGED`

## Data/file invariants

| Artifact | Phase 6 pre-change result |
| --- | --- |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| real media files | 487 |
| real media fingerprint | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |

PostgreSQL dump fingerprints are revalidated immediately before and after the
architecture stages. Production data/schema, SQLite, and real media are never
test write targets.

## Django identity invariants

The existing Django apps remain `user`, `company`, `patient`, and `exam`; none
declares a custom label. Models, migrations, app labels, table metadata,
templates, and URLs must not move between apps.

`GATE_0_STATUS = PASS`
